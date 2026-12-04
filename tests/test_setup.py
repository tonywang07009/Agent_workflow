"""The setup must preserve project settings and check the exact MCP result."""
import asyncio
import os
from pathlib import Path
import tempfile
import sys
import unittest
from unittest.mock import patch

if sys.version_info >= (3, 11):
    import tomllib
    from setup_tools import SERVER, check_agent, configure


@unittest.skipUnless(os.name == 'posix' and sys.version_info >= (3, 11), 'POSIX setup needs Python 3.11')
class ProjectSetupTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.state = self.repo / '.symdex'
        self.config = self.repo / '.codex/config.toml'

    def test_keep_existing_config_and_refuse_conflict(self):
        self.config.parent.mkdir()
        previous = b'# Existing project settings\r\n[features]\r\nx = true\r\n'
        self.config.write_bytes(previous)
        configure(self.repo, '/path with spaces/symdex', self.state)
        first = self.config.read_bytes()
        self.assertTrue(first.startswith(previous))
        settings = tomllib.loads(first.decode())['mcp_servers'][SERVER]
        self.assertEqual(settings['args'], ['--state-dir', str(self.state), 'serve'])
        configure(self.repo, '/path with spaces/symdex', self.state)
        self.assertEqual(self.config.read_bytes(), first)
        with self.assertRaisesRegex(ValueError, 'Conflicting'):
            configure(self.repo, '/other/symdex', self.state)
        self.assertEqual(self.config.read_bytes(), first)

    def test_wrong_file_cannot_pass_agent_check(self):
        executable = self.repo / 'codex'
        executable.write_text("""#!/usr/bin/env python3
import json, sys
for line in sys.stdin:
    req = json.loads(line)
    if 'id' not in req:
        continue
    if req['method'] == 'thread/start':
        result = {'thread': {'id': 'test'}}
    elif req['method'] == 'mcpServer/tool/call':
        result = {'structuredContent': {'symbols': [{'name': 'resume', 'file': 'other.py'}]}}
    else:
        result = {}
    print(json.dumps({'id': req['id'], 'result': result}), flush=True)
""")
        executable.chmod(0o755)
        with patch.dict(os.environ, PATH=str(self.repo) + os.pathsep + os.environ['PATH']):
            with self.assertRaisesRegex(ValueError, 'did not find'):
                asyncio.run(check_agent(self.repo, 'resume', self.repo / 'expected.py'))
