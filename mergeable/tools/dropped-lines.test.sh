#!/bin/bash
# dropped-lines.py: a resolution that drops a line main added is `gone` (exit 1); keeping both is clean (exit 0).
set -u
T=$(cd "$(dirname "$0")" && pwd)/dropped-lines.py
D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
g() { git -C "$D" -c user.name=t -c user.email=t@t "$@" >/dev/null 2>&1; }
g init -q -b main
printf 'match kind {\n    "browser" => browser(),\n    other => unknown(other),\n}\n' > "$D/view.rs"
g add . && g commit -qm base
g checkout -qb branch
printf 'match kind {\n    "browser" => browser(),\n    "empty" => picker(),\n    other => unknown(other),\n}\n' > "$D/view.rs"
g commit -qam branch
g checkout -q main
printf 'match kind {\n    "browser" => browser(),\n    "terminal" => terminal_body(),\n    other => unknown(other),\n}\n' > "$D/view.rs"
g commit -qam main
fail=0
g merge branch
printf 'match kind {\n    "browser" => browser(),\n    "empty" => picker(),\n    other => unknown(other),\n}\n' > "$D/view.rs"
out=$(python3 "$T" -C "$D"); rc=$?
if [ $rc = 1 ] && grep -q 'gone .*"terminal" => terminal_body()' <<<"$out"; then echo 'ok    branch side taken: terminal arm reported gone'; else echo "FAIL  branch side taken: rc=$rc $out"; fail=1; fi
printf 'match kind {\n    "browser" => browser(),\n    "terminal" => terminal_body(),\n    "empty" => picker(),\n    other => unknown(other),\n}\n' > "$D/view.rs"
out=$(python3 "$T" -C "$D"); rc=$?
if [ $rc = 0 ] && [ -z "$out" ]; then echo 'ok    both sides kept: clean'; else echo "FAIL  both sides kept: rc=$rc $out"; fail=1; fi
g add . && g commit -qm merged
out=$(python3 "$T" -C "$D" HEAD); rc=$?
if [ $rc = 0 ]; then echo 'ok    committed merge by sha: clean'; else echo "FAIL  committed merge: rc=$rc $out"; fail=1; fi
exit $fail
