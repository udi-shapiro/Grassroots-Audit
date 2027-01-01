#!/bin/bash
set -eu
# Run from a workspace with out/{abstract,digital}, GLP checkout C, Lean L and app H.
tmp=$(mktemp -d)
echo "Scratch directory $tmp"
cp -r out "$tmp/"
mkdir "$tmp/calculus"
cp -r C/calculus/{abstract,digital} "$tmp/calculus/"
for sphere in abstract digital; do
  n=Auction
  if [ "$sphere" = digital ]; then n=Digital-Auction; fi
  for f in "$tmp/out/$sphere/"{gr,rev}/"$n.txt" "$tmp/calculus/$sphere/$n/"{contract,logic-pragmas}.txt;do
    sed -i '2s/ and \(Digital \)\?Place\.$/./' "$f"
  done
  (
    cd "$tmp/out/$sphere"
    python3 tools/gcsas.py "${n//-/ }" >log
    tail -3 log
    python3 tools/syntax.py "$n"
  )
  cmp "out/$sphere/sasx/$n.txt" "$tmp/out/$sphere/sasx/$n.txt"
done
python3 H/programs/vglp/cva/compiler/cvgi.py "$tmp/out/digital" "Digital Auction" --terms >"$tmp/new.term"
test -s "$tmp/new.term"
echo "Auction emitted"
python3 L/scripts/compare/assumptions.py "$tmp/calculus" "$tmp/out" >"$tmp/compared"
tail -4 "$tmp/compared"
