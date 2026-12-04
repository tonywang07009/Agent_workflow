#!/usr/bin/env bash
# Install the kit in a practice project and check a known symbol from Codex.
set -euo pipefail
if [[ $# != 3 ]]; then
    echo 'Usage: bash setup-tools.sh PROJECT SYMBOL PROJECT_RELATIVE_SOURCE_FILE' >&2
    exit 1
fi
kit=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)
cd -- "$1"
project=$(pwd -P)
if [[ "$project" == "$kit" || ! -f "$3" || -z "$2" ]]; then
    echo 'Select a practice project and an existing file that defines the symbol.' >&2
    exit 1
fi
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else "Python 3.11 or later is required.")'
command -v codex >/dev/null || { echo 'Codex CLI is required.' >&2; exit 1; }
if ! command -v symdex >/dev/null; then
    uv tool install 'symdex==0.1.26'
fi
if ! command -v openspec >/dev/null; then
    npm install -g @fission-ai/openspec@1.4.1
fi
if ! command -v rtk >/dev/null; then
    if command -v brew >/dev/null; then
        brew install rtk
    else
        installer=$(mktemp)
        trap 'rm -f -- "$installer"' EXIT
        curl --fail --silent --show-error --location https://raw.githubusercontent.com/rtk-ai/rtk/refs/heads/master/install.sh -o "$installer"
        sh "$installer"
    fi
fi
openspec --version
rtk --version
rtk gain --help >/dev/null
symdex --version
python3 -B "$kit/setup_tools.py" "$project" "$2" "$3"
