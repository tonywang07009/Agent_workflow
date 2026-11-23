"""Optionally summarize two exact project-local Git commands before tool use."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

RTK_SUMMARIES = {"git status --short", "git diff --stat"}


def rtk_hook(root: Path, payload: dict[str, object]) -> dict[str, object]:
    caller_cwd = Path(payload.get("cwd") or root)
    arguments = payload.get("tool_input")
    if not isinstance(arguments, dict):
        return {}

    command = arguments.get("command")
    cwd = (caller_cwd / (arguments.get("workdir") or ".")).resolve()
    if not isinstance(command, str) or command not in RTK_SUMMARIES:
        return {}

    if not cwd.is_relative_to(root) or arguments.get("sandbox_permissions") == "require_escalated":
        return {}

    if not shutil.which("rtk"):
        return {}

    try:
        probe = subprocess.run(
            ["rtk", "--version"], cwd=cwd, stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL, timeout=2, check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return {}

    if probe.returncode:
        return {}

    return {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "allow",
            "updatedInput": {**arguments, "command": f"rtk {command}"},
        }
    }


if __name__ == "__main__":
    # Installed in <project>/.agents/skills/workflow/scripts/.
    project = Path(__file__).resolve().parents[4]
    print(json.dumps(rtk_hook(project, json.load(sys.stdin))))
