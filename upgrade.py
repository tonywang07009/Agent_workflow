"""Upgrade files delivered by the kit. Keep old releases and pending edits outside skill discovery."""
from contextlib import closing
from difflib import unified_diff
from pathlib import Path
import hashlib
import os
import sqlite3
import stat
import subprocess
import tempfile


def release_files(kit):
    for folder in sorted((kit / 'skills').iterdir()):
        if (folder / 'SKILL.md').is_file():
            yield from files_under(folder, Path('skills') / folder.name)
    for name in ('docs', 'management'):
        yield from files_under(kit / name, Path('workflow-kit') / name)


def files_under(source, prefix):
    for file in sorted(source.rglob('*')):
        if file.is_file() and '__pycache__' not in file.parts and file.suffix != '.pyc':
            yield str(prefix / file.relative_to(source)), file


def target_path(root, name):
    path = root / name
    if not path.is_relative_to(root) or path.resolve() != path:
        raise ValueError(f'Unsafe installation path: {path}')
    if path.exists() and not path.is_file():
        raise ValueError(f'Expected a file: {path}')
    return path


def database(root):
    path = target_path(root, 'workflow-kit/upgrade.sqlite3')
    if not path.parent.is_dir():
        raise ValueError('Install the kit before upgrading it.')
    try:
        path.touch(mode=0o600, exist_ok=False)
    except FileExistsError:
        pass
    db = sqlite3.connect(path)
    db.execute('CREATE TABLE IF NOT EXISTS base (path TEXT PRIMARY KEY, release BLOB, accepted TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS pending (path TEXT PRIMARY KEY, local BLOB, release BLOB, candidate BLOB, reason TEXT)')
    return db


def signature(data):
    return hashlib.sha256(data).hexdigest() if data is not None else 'absent'


def remember(db, name, release, local):
    db.execute('INSERT OR REPLACE INTO base VALUES (?, ?, ?)', (name, release, signature(local)))
    db.execute('DELETE FROM pending WHERE path = ?', (name,))


def save_installation(repo, kit):
    with closing(database(repo / '.agents')) as db, db:
        db.execute('PRAGMA user_version = 1')
        for name, source in release_files(kit):
            content = source.read_bytes()
            remember(db, name, content, content)


def write_file(path, data, mode):
    if data is None:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        new = Path(temp.name)
        try:
            temp.write(data)
            temp.close()
            new.chmod(stat.S_IMODE(mode))
            new.replace(path)
        finally:
            new.unlink(missing_ok=True)


def merge(base, local, release):
    if base is None:
        return None, 'No original file for comparison'
    if local is None or release is None:
        return None, 'File removed locally or in the release'
    if base == release:
        return local, 'Only the local file changed'
    if any(b'\0' in content for content in (base, local, release)):
        return None, 'Binary file'
    with tempfile.TemporaryDirectory() as tmp:
        for label, data in [('local', local), ('base', base), ('release', release)]:
            (Path(tmp) / label).write_bytes(data)
        result = subprocess.run(['git', 'merge-file', '-p', 'local', 'base', 'release'],
                                cwd=tmp, capture_output=True)
    if result.returncode == 0:
        return result.stdout, 'Merged local and release edits'
    if 1 <= result.returncode <= 127:
        return None, 'Overlapping edits'
    raise ValueError(f'git merge-file failed: {result.stderr.decode(errors="replace")}')


def show_diff(local, candidate):
    old = (local or b'').decode(errors='replace').splitlines(keepends=True)
    new = (candidate or b'').decode(errors='replace').splitlines(keepends=True)
    for line in unified_diff(old, new, fromfile='current', tofile='proposed'):
        print(line.rstrip('\n'))


def upgrade(repo, kit, ask=input):
    root = repo.resolve() / '.agents'
    sources = dict(release_files(kit))
    with closing(database(root)) as db:
        db.execute('BEGIN IMMEDIATE')
        bases = {name: (data, accepted) for name, data, accepted in db.execute('SELECT * FROM base')}
        complete_base = db.execute('PRAGMA user_version').fetchone()[0] == 1
        pending = {row[0] for row in db.execute('SELECT path FROM pending')}
        # Only old release entries can identify files removed by the publisher.
        for name in sorted(sources.keys() | bases.keys() | pending):
            if Path(name).parts[:1] != ('skills',) and Path(name).parts[:2] not in (
                    ('workflow-kit', 'docs'), ('workflow-kit', 'management')):
                raise ValueError(f'Invalid managed path: {name}')
            dest = target_path(root, name)
            local = dest.read_bytes() if dest.exists() else None
            source = sources.get(name)
            release = source.read_bytes() if source else None
            base, accepted = bases.get(name, (None, None))
            if name in bases and base == release and signature(local) == accepted and name not in pending:
                continue
            if local == release:
                remember(db, name, release, local)
            elif release is not None and local == base and (
                    name in bases or (complete_base and name not in pending)):
                write_file(dest, release, source.stat().st_mode)
                remember(db, name, release, release)
            else:
                # Missing files in an old installation may be intentional local deletions.
                candidate, reason = merge(base, local, release)
                db.execute('INSERT OR REPLACE INTO pending VALUES (?, ?, ?, ?, ?)',
                           (name, local, release, candidate, reason))
        db.execute('PRAGMA user_version = 1')
        db.commit()

        names = [row[0] for row in db.execute('SELECT path FROM pending ORDER BY path')]
        for name in names:
            db.execute('BEGIN IMMEDIATE')
            row = db.execute('SELECT local, release, candidate, reason FROM pending WHERE path = ?', (name,)).fetchone()
            if row is None:
                db.commit()
                continue
            local, release, candidate, reason = row
            print(f'\n{name} — {reason}')
            base_row = db.execute('SELECT release FROM base WHERE path = ?', (name,)).fetchone()
            if base_row and base_row[0] is not None:
                print('Local changes since installation:')
                show_diff(base_row[0], local)
            print('Proposed change to current file:')
            proposed = release if candidate is None else candidate
            show_diff(local, proposed)
            action = 'use release' if candidate is None else 'apply merge'
            if proposed is None:
                action = 'remove file'
            while True:
                try:
                    choice = ask(f'[a] {action}, [k] keep current, [l] later, [q] stop review: ').strip().lower()
                except (EOFError, KeyboardInterrupt):
                    choice = 'q'
                if choice in ('a', 'k', 'l', 'q'):
                    break
            if choice == 'q':
                db.rollback()
                break
            dest = target_path(root, name)
            if (dest.read_bytes() if dest.exists() else None) != local:
                print('File changed during review. Run the upgrade again.')
            elif choice == 'a':
                mode = dest.stat().st_mode if dest.exists() else sources[name].stat().st_mode
                write_file(dest, proposed, mode)
                remember(db, name, release, proposed)
            elif choice == 'k':
                remember(db, name, release, local)
            db.commit()
        return db.execute('SELECT COUNT(*) FROM pending').fetchone()[0]
