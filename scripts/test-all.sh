#!/usr/bin/env bash
set -u

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

SKIP_INSTALL=0
RUN_BACKEND=1
RUN_AI=1
RUN_FRONTEND=1

for arg in "$@"; do
  case "$arg" in
    --skip-install) SKIP_INSTALL=1 ;;
    --skip-backend) RUN_BACKEND=0 ;;
    --skip-ai) RUN_AI=0 ;;
    --skip-frontend) RUN_FRONTEND=0 ;;
    -h|--help)
      cat <<'USAGE'
Usage: scripts/test-all.sh [options]

Options:
  --skip-install   Skip pip/npm install steps and only run tests
  --skip-backend   Skip backend test section
  --skip-ai        Skip AI service test section
  --skip-frontend  Skip frontend test section
  -h, --help       Show this help message
USAGE
      exit 0
      ;;
    *)
      echo "Unknown option: $arg"
      exit 2
      ;;
  esac
done

PASS_COUNT=0
FAIL_COUNT=0
SKIP_COUNT=0

pass() {
  local msg="$1"
  echo "[PASS] $msg"
  PASS_COUNT=$((PASS_COUNT + 1))
}

fail() {
  local msg="$1"
  echo "[FAIL] $msg"
  FAIL_COUNT=$((FAIL_COUNT + 1))
}

skip() {
  local msg="$1"
  echo "[SKIP] $msg"
  SKIP_COUNT=$((SKIP_COUNT + 1))
}

section() {
  local title="$1"
  echo
  echo "============================================================"
  echo "$title"
  echo "============================================================"
}

run_backend() {
  section "Backend Tests"
  (
    set -e
    cd "$ROOT_DIR/backend"
    if [[ ! -d ".venv" ]]; then
      python -m venv .venv
    fi
    source .venv/bin/activate
    if [[ "$SKIP_INSTALL" -eq 0 ]]; then
      pip install -r requirements.txt
    fi
    pytest -q
  )
}

run_ai() {
  section "AI Service Tests"
  (
    set -e
    cd "$ROOT_DIR/services/ai-gemini"
    if [[ ! -d ".venv" ]]; then
      python -m venv .venv
    fi
    source .venv/bin/activate
    if [[ "$SKIP_INSTALL" -eq 0 ]]; then
      pip install -r requirements.txt
    fi
    pytest -q
  )
}

run_frontend() {
  section "Frontend Tests"
  (
    set -e
    cd "$ROOT_DIR/frontend"
    if [[ "$SKIP_INSTALL" -eq 0 ]]; then
      npm install
    fi
    npm run test
  )
}

if [[ "$RUN_BACKEND" -eq 1 ]]; then
  if run_backend; then pass "Backend tests"; else fail "Backend tests"; fi
else
  skip "Backend tests"
fi

if [[ "$RUN_AI" -eq 1 ]]; then
  if run_ai; then pass "AI service tests"; else fail "AI service tests"; fi
else
  skip "AI service tests"
fi

if [[ "$RUN_FRONTEND" -eq 1 ]]; then
  if run_frontend; then pass "Frontend tests"; else fail "Frontend tests"; fi
else
  skip "Frontend tests"
fi

section "Summary"
echo "Passed: $PASS_COUNT"
echo "Failed: $FAIL_COUNT"
echo "Skipped: $SKIP_COUNT"

if [[ "$FAIL_COUNT" -gt 0 ]]; then
  echo "Overall result: FAIL"
  exit 1
fi

echo "Overall result: PASS"
exit 0
