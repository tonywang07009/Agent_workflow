"""Exercise the installed review and prototype routes in a disposable repository."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import install


class CheckpointTests(unittest.TestCase):
    def test_installed_checkpoint(self: "CheckpointTests") -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            install.install(root)
            script = root / ".agents/skills/workflow/scripts/checkpoint.py"
            prototype = [sys.executable, "-B", str(script), "prototype", directory, "design.md"]
            design = root / "design.md"
            design.write_text("## New module prototypes\n- search: `search.ipynb`\n")
            book = root / "search.ipynb"

            for expected in ("create", "reuse"):
                plan = json.loads(subprocess.check_output(prototype))
                self.assertEqual(plan["prototypes"][0]["status"], expected)
                book.write_text('{"cells": []}')

            design.write_text("## New module prototypes\n- search: `../search.ipynb`\n")
            refused = subprocess.run(prototype, capture_output=True)
            self.assertNotEqual(refused.returncode, 0)
            self.assertIn(b"project-relative", refused.stderr)

            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "add", "search.ipynb"], cwd=root, check=True)
            subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=test@example.org",
                            "commit", "--no-gpg-sign", "-qm", "baseline"], cwd=root, check=True)
            book.write_text('{"cells": [{"cell_type": "code", "source": ["x = 1"]}]}')
            (root / "README.md").write_text("# Search")
            review = [sys.executable, "-B", str(script), "review", directory, "HEAD",
                      "--paths", book.name, "--readmes", "README.md"]
            result = json.loads(subprocess.check_output(review))
            self.assertEqual(result["errors"], [])
            self.assertEqual(result["code"], [book.name])
            self.assertEqual(result["readmes"], ["README.md"])
