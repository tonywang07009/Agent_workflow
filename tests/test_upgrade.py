"""Run the release upgrade through its user decisions and saved state."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import tempfile
import unittest

from upgrade import save_installation, upgrade


class UpgradeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.kit = Path(tmp.name) / 'kit'
        self.repo = Path(tmp.name) / 'project'
        self.skill = Path('skills/example/SKILL.md')
        self.original = b'Ask one question.\n\n## Sources\n\nRead the specification.\n'
        self.release = self.kit / self.skill
        self.current = self.repo / '.agents' / self.skill
        for path in (self.release, self.current):
            path.parent.mkdir(parents=True)
            path.write_bytes(self.original)
        (self.repo / '.agents/workflow-kit').mkdir()
        self.out = StringIO()
        redirect = redirect_stdout(self.out)
        redirect.__enter__()
        self.addCleanup(redirect.__exit__, None, None, None)

    def run_upgrade(self, ask):
        return upgrade(self.repo, self.kit, ask)

    def test_stage_before_review_resume_and_preserve_both_edits(self):
        save_installation(self.repo, self.kit)
        local = self.original + b'Use the lab glossary.\n'
        self.current.write_bytes(local)
        self.release.write_bytes(self.original.replace(b'one question', b'one open question'))
        added = self.release.parent / 'workflow.md'
        added.write_text('stages')

        def stop(prompt):
            self.assertEqual(self.current.read_bytes(), local)
            self.assertEqual((self.current.parent / added.name).read_text(), 'stages')
            raise EOFError

        self.assertEqual(self.run_upgrade(stop), 1)
        self.assertEqual(self.run_upgrade(lambda _: 'a'), 0)
        self.assertIn(b'one open question', self.current.read_bytes())
        self.assertIn(b'lab glossary', self.current.read_bytes())
        self.assertEqual(self.run_upgrade(lambda _: self.fail('Repeated review')), 0)

    def test_conflict_and_missing_base(self):
        self.current.write_text('Ask twice.')
        self.release.write_text('Ask once.')
        self.assertEqual(self.run_upgrade(lambda _: 'k'), 0)
        self.assertIn('No original file', self.out.getvalue())
        self.assertEqual(self.current.read_text(), 'Ask twice.')
        self.release.write_text('Reuse settled answers.')
        self.assertEqual(self.run_upgrade(lambda _: 'l'), 1)
        self.assertIn('Overlapping edits', self.out.getvalue())
        self.assertEqual(self.current.read_text(), 'Ask twice.')
        self.assertEqual(self.run_upgrade(lambda _: 'a'), 0)
        self.assertEqual(self.current.read_text(), 'Reuse settled answers.')

    def test_clean_upgrade_and_local_delete(self):
        save_installation(self.repo, self.kit)
        self.release.write_bytes(b'New instructions.')
        self.assertEqual(self.run_upgrade(lambda _: self.fail('Unexpected review')), 0)
        self.assertEqual(self.current.read_bytes(), self.release.read_bytes())
        self.current.unlink()
        self.assertEqual(self.run_upgrade(lambda _: 'k'), 0)
        self.assertFalse(self.current.exists())
        self.assertEqual(self.run_upgrade(lambda _: self.fail('Repeated review')), 0)

    def test_edit_during_review_and_symlink_target(self):
        save_installation(self.repo, self.kit)
        self.current.write_bytes(b'Local edit')

        def concurrent_edit(prompt):
            self.current.write_bytes(b'Later edit')
            return 'a'

        self.assertEqual(self.run_upgrade(concurrent_edit), 1)
        self.assertEqual(self.current.read_bytes(), b'Later edit')
        self.current.unlink()
        self.current.symlink_to(self.release)
        with self.assertRaisesRegex(ValueError, 'Unsafe installation path'):
            self.run_upgrade(lambda _: 'a')
        self.assertEqual(self.release.read_bytes(), self.original)
