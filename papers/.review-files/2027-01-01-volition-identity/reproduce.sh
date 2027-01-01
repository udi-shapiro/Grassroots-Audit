#!/bin/sh
# Run in scratch with files from programs/vglp/cva/compiler at the stated
# revision, the three test inputs, and the GLP runtime described in review.md.
set -eu
export PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
python3 coin_pair.py
for name in friendship encounters pair
do
    {
        echo "load ../programs/vglp/cva/compiler/cvgi.glp"
        echo ":limit 2000000000"
        printf 'cvgi(%s,%s).\n' "$(sed -n 1p "$name.term")" "$(sed -n 2p "$name.term")"
        echo ":quit"
    } | (cd harness/glp_runtime && dart bin/glp_repl.dart) > "$name.out" 2>&1
    grep -q '→ succeeds' "$name.out" || { tail -n 16 "$name.out"; exit 1; }
done
python3 cvgi_compare.py friendship.cvgi friendship.out
python3 test_projection.py
