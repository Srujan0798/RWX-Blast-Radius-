#!/bin/bash
# Run the FULL sqlglot pytest suite sequentially (one mutation at a time) in
# isolated per-mutation copies. No parallelism: prior concurrent full suites
# were OOM-killed (exit 137). A `python` shim is prepended to PATH because
# tests/dialects/test_dialect.py::TestDialect::test_lazy_load spawns `python`.
set -u
V29="$(cd "$(dirname "$0")/.." && pwd)"
PINNED=/var/folders/yl/_kmwxk313kv6s44w10h5h4k40000gn/T/opencode/sqlglot
SHIM="$V29/scripts/bin"
mkdir -p "$SHIM"
[ -e "$SHIM/python" ] || ln -s "$(command -v python3)" "$SHIM/python"

export PATH="$SHIM:$PATH"
export PYTHONDONTWRITEBYTECODE=1
ulimit -c 0

run_one() {
    local dir="$1" log="$2"
    mkdir -p "$(dirname "$log")"
    local start end rc
    start=$(date +%s)
    (cd "$dir" && python -m pytest tests/ -q -rfE --tb=short -p no:cacheprovider) > "$log" 2>&1
    rc=$?
    end=$(date +%s)
    echo "$rc $((end-start))" > "${log%.log}.exitcode"
    echo "[suite] $(basename "$log" .log): rc=$rc duration=$((end-start))s"
}

# Baseline sanity run on an unmodified clone of the pinned repo.
BASE="$V29/worktrees/baseline"
if [ ! -d "$BASE" ]; then
    cp -cR "$PINNED" "$BASE" 2>/dev/null || cp -R "$PINNED" "$BASE"
fi
run_one "$BASE" "$V29/evidence/baseline/pytest.log"

# One full suite per mutation, strictly sequential.
for spec in $(python3 -c "import json;print(' '.join(m['id'] for m in json.load(open('$V29/scripts/mutations.json'))))"); do
    run_one "$V29/worktrees/$spec" "$V29/evidence/$spec/pytest.log"
done
echo "ALL SUITES DONE"
