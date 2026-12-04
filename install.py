"""Install the classroom skills without replacing existing skills."""
from pathlib import Path
import shutil
import sys

from upgrade import save_installation, upgrade


def install(repo):
    repo = Path(repo).expanduser().resolve()
    if not repo.is_dir():
        raise ValueError('Target repository must already exist')
    kit = Path(__file__).resolve().parent
    source = kit / 'skills'
    folders = sorted(p for p in source.iterdir() if (p / 'SKILL.md').is_file())
    target = repo / '.agents' / 'skills'
    resources = repo / '.agents' / 'workflow-kit'
    if not target.resolve().is_relative_to(repo) or not resources.resolve().is_relative_to(repo):
        raise ValueError('Installation paths must stay inside the target repository')
    conflicts = [p.name for p in folders if (target / p.name).exists() or (target / p.name).is_symlink()]
    if resources.exists() or resources.is_symlink():
        conflicts.append('.agents/workflow-kit')
    if conflicts:
        raise ValueError('No files changed; existing skills: ' + ', '.join(conflicts))
    target.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for folder in folders:
            dest = target / folder.name
            dest.mkdir()  # Exclusive create also rejects a concurrent installer.
            created.append(dest)
            shutil.copytree(folder, dest, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        resources.mkdir()
        created.append(resources)
        for name in ('docs', 'management'):
            shutil.copytree(kit / name, resources / name)
        save_installation(repo, kit)
    except Exception:
        for dest in reversed(created):
            if not dest.resolve().is_relative_to(repo):
                raise ValueError('Rollback path escaped target repository')
            shutil.rmtree(dest)
        raise
    return len(folders)


if __name__ == '__main__':
    import argparse
    import sqlite3
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repository', type=Path)
    parser.add_argument('--upgrade', action='store_true', help='Review updates to an installed kit')
    args = parser.parse_args()
    try:
        if args.upgrade:
            remaining = upgrade(args.repository.expanduser(), Path(__file__).resolve().parent)
            print(f'Pending files: {remaining}')
            sys.exit(2 if remaining else 0)
        count = install(args.repository)
        print(f'Installed {count} skills; no existing skills replaced.')
    except (ValueError, OSError, sqlite3.Error) as exc:
        sys.exit(str(exc))
