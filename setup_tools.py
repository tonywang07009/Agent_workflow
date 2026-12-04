"""Register project-local SymDex and test it through the Codex app server."""
import asyncio
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tomllib

from install import install
from upgrade import target_path, write_file


SERVER = 'symdex-workflow-kit'
INDEX = 'workflow-project'


def configure(repo, executable, state):
    import fcntl  # The Bash setup runs on POSIX systems.

    config = target_path(repo, '.codex/config.toml')
    config.parent.mkdir(exist_ok=True)
    # Serialize setup runs while replacing the project config atomically.
    directory = os.open(config.parent, os.O_RDONLY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX)
        register_server(config, executable, state)
    finally:
        os.close(directory)


def register_server(config, executable, state):
    original = config.read_bytes().decode('utf-8') if config.exists() else ''
    args = ['--state-dir', str(state), 'serve']
    settings = {'command': executable, 'args': args}
    current = tomllib.loads(original).get('mcp_servers', {}).get(SERVER)
    if current is not None:
        if current.get('command') != executable or current.get('args') != args or current.get('enabled') is False:
            raise ValueError(f'Conflicting server settings in {config}: {SERVER}')
        return
    section = f'\n[mcp_servers.{SERVER}]\n'
    section += ''.join(f'{key} = {json.dumps(value, ensure_ascii=False)}\n' for key, value in settings.items())
    updated = original + section
    tomllib.loads(updated)
    write_file(config, updated.encode(), config.stat().st_mode if config.exists() else 0o600)


async def check_agent(repo, symbol, expected_file):
    proc = await asyncio.create_subprocess_exec(
        'codex', 'app-server', cwd=repo, stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE, limit=16 * 1024 * 1024)

    async def request(number, method, params):
        msg = {'id': number, 'method': method, 'params': params}
        proc.stdin.write(json.dumps(msg).encode() + b'\n')
        await proc.stdin.drain()
        while line := await proc.stdout.readline():
            response = json.loads(line)
            if 'method' in response and 'id' in response:
                raise ValueError(f'Codex requires an interactive response to {response["method"]}')
            if response.get('id') == number and 'method' not in response:
                if 'error' in response:
                    raise ValueError(f'{method}: {response["error"]}')
                return response['result']
        raise ValueError(f'Codex stopped during {method}.')

    try:
        async with asyncio.timeout(90):
            await request(1, 'initialize', {
                'clientInfo': {'name': 'workflow-kit', 'version': '1'},
                'capabilities': {'experimentalApi': True}})
            proc.stdin.write(b'{"method":"initialized"}\n')
            thread = await request(2, 'thread/start', {'cwd': str(repo), 'ephemeral': True})
            result = await request(3, 'mcpServer/tool/call', {
                'threadId': thread['thread']['id'], 'server': SERVER, 'tool': 'search_symbols',
                'arguments': {'query': symbol, 'repo': INDEX}})
            data = result.get('structuredContent')
            if data is None and result.get('content'):
                data = json.loads(result['content'][0]['text'])
            if result.get('isError') or not isinstance(data, dict):
                raise ValueError('SymDex MCP did not return a symbol list.')
            for item in data.get('symbols', []):
                if item['name'] == symbol and (repo / item['file']).resolve() == expected_file:
                    return
            raise ValueError(f'SymDex MCP did not find {symbol} in {expected_file}.')
    finally:
        proc.stdin.close()
        try:
            await asyncio.wait_for(proc.wait(), timeout=3)
        except TimeoutError:
            proc.kill()
            await proc.wait()


def setup(repo, symbol, filename):
    repo = repo.resolve(strict=True)
    source = (repo / filename).resolve(strict=True)
    if not source.is_file() or not source.is_relative_to(repo):
        raise ValueError('The expected source must be a file in the target project.')
    state = repo / '.symdex'
    if state.resolve() != state:
        raise ValueError(f'Index path contains a symbolic link: {state}')
    executable = shutil.which('symdex')
    if executable is None:
        raise ValueError('The symdex executable must be on PATH.')
    subprocess.run([executable, '--state-dir', str(state), 'index', str(repo),
                    '--repo', INDEX, '--no-embed'], cwd=repo, check=True)
    configure(repo, executable, state)
    asyncio.run(check_agent(repo, symbol, source))
    resources = repo / '.agents/workflow-kit'
    if not resources.is_dir():
        install(repo)
    else:
        required = [resources / 'docs/tools.md', resources / 'management/AGENTS.md']
        for entry in (Path(__file__).parent / 'skills').glob('*/SKILL.md'):
            required.append(repo / '.agents/skills' / entry.parent.name / entry.name)
        missing = [str(path) for path in required if not path.is_file()]
        if missing:
            raise ValueError('Incomplete installed kit. Run install.py --upgrade. Missing: ' + ', '.join(missing))
    print(f'PASS: Codex MCP found {symbol} in {source.relative_to(repo)}.')


if __name__ == '__main__':
    try:
        setup(Path(sys.argv[1]), sys.argv[2], sys.argv[3])
    except (OSError, ValueError, subprocess.CalledProcessError, TimeoutError) as exc:
        sys.exit(f'Setup incomplete: {exc}. Check project trust, Codex MCP support, and tool paths.')
