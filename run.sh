#!/usr/bin/env bash
set -e

################################################################################
# Helper: ensure uv is installed and sync dependencies
################################################################################
if ! command -v uv &> /dev/null; then
    echo "❌  uv is not installed. Please install it first:"
    echo "    curl -LsSf https://astral.sh/uv/install.sh | sh"
    exit 1
fi

# Use Python 3.13 by default (or override with PYTHON_VERSION env var)
PYTHON_VERSION="${PYTHON_VERSION:-3.13}"

# Sync dependencies if needed
if [ ! -d ".venv" ] || [ "pyproject.toml" -nt ".venv" ]; then
    echo "📦  Syncing dependencies with uv (Python ${PYTHON_VERSION})…"
    uv sync --python "${PYTHON_VERSION}"
fi

################################################################################
# Helper: fetch OPENAI_API_KEY from 1Password if not already set
################################################################################
load_1password_keys() {
  if [[ -z "$OPENAI_API_KEY" ]]; then
    # Sign in if the session isn't active
    if ! op whoami &>/dev/null; then
      echo "🔑  1Password session not found – signing in…"
      eval "$(op signin --account https://my.1password.com)" \
        || { echo "❌  1Password sign-in failed"; exit 1; }
    fi

    echo "🔐  Fetching OPENAI_API_KEY from 1Password item udacity--openai…"
    export OPENAI_API_KEY="$(op item get "udacity--openai" --field "password" --format json --reveal | jq -r ".value")"
  fi
}


################################################################################
# Main dispatcher
################################################################################
cmd="$1"; shift || true
case "$cmd" in
  jn|notebook) load_1password_keys; uv run jupyter notebook "$@";;
  shell)       load_1password_keys; uv run python "$@";;
  test)        uv run pytest "$@";;
  "")          load_1password_keys; uv run python - <<'PY'
import os, textwrap, sys
print(textwrap.dedent(f"""
    Usage:
      ./run.sh <command> [args…]

    Common shortcuts
      jn           Launch Jupyter Notebook
      shell        Python REPL in project venv
      test         Run pytest

    Environment
      Python:      {sys.executable}
      OPENAI key:  {'set' if os.getenv('OPENAI_API_KEY') else 'not set'}
"""))
PY
  ;;
  *)            load_1password_keys; uv run "$cmd" "$@";;
esac