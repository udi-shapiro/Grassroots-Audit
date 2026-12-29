#!/bin/bash
# sim.sh: one simulation of Secure Friendship (GLP PR 144 contract, PR 145 platform), on the platform
# GLP prints (regular) or on that platform with the local optimisations of opt/ (optimized).  Both
# platforms decide every act the same; the optimized one only avoids recomputing.
#
#   GLP=<GLP checkout> bash sim.sh [--platform regular|optimized] [--faults "<FAULTS>"] \
#       --ring <persons> '<state losses>' '<identity losses>' <hours> <seed> <log>
#   GLP=<GLP checkout> bash sim.sh [--platform regular|optimized] [--faults "<FAULTS>"] \
#       --printed <dir> <agents|census> "<count> <unit>" <seed> <log>
#
#   --ring      prints a ring scenario with genN.sh (persons p01..pN) and runs it as a census
#   --printed   runs a scenario already printed by programs/sglp/transform.sh into <dir>
#   --faults    the faults tap.sh injects, e.g. "p01:state:18000" or "p01:identity:14400:q01"
#               (key:kind:mean seconds[:new key]); none by default
#   --platform  regular (default) or optimized; both with opt/rehello.sh, which lets a machine that
#               restarted empty meet again those who remember it
#
# The GLP checkout needs glp_runtime/bin/glpc built and cascade/Secure-Friendship/ printed
# (bash cascade.sh secure_friendship).  Nothing in the checkout is changed: the optimized platform,
# the printed scenarios and every other file this script makes go into build/ beside it.
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"
GLP="$(cd "${GLP:?set GLP to your GLP checkout}" && pwd)"; export GLP
PLAT=regular; FAULTS=""
while [ $# -gt 0 ]; do
  case "$1" in
    --platform) PLAT=$2; shift 2 ;;
    --faults) FAULTS=$2; shift 2 ;;
    *) break ;;
  esac
done
BASE="$GLP/cascade/Secure-Friendship/platform.glp"
[ -f "$BASE" ] || { echo "sim.sh: no $BASE: run bash cascade.sh secure_friendship in $GLP" >&2; exit 2; }
mkdir -p "$HERE/build"
case "$PLAT" in
  regular)
    P="$HERE/build/platform-regular.glp"
    if [ ! -f "$P" ] || [ "$BASE" -nt "$P" ] || [ -n "$(find "$HERE/opt" -newer "$P" -name "*.sh" -o -newer "$P" -name "*.glp")" ]; then
      bash "$HERE/opt/rehello.sh" "$BASE" "$P.t" && bash "$HERE/opt/ship.sh" "$P.t" "$P" && rm -f "$P.t" || { echo "sim.sh: opt/rehello.sh or ship.sh failed on $BASE" >&2; exit 2; }
    fi ;;
  optimized)
    P="$HERE/build/platform-optimized.glp"
    if [ ! -f "$P" ] || [ "$BASE" -nt "$P" ] || [ -n "$(find "$HERE/opt" -newer "$P" -name "*.sh" -o -newer "$P" -name "*.glp")" ]; then
      bash "$HERE/opt/optimize.sh" "$BASE" "$P.tmp" && bash "$HERE/opt/rehello.sh" "$P.tmp" "$P.t" && bash "$HERE/opt/ship.sh" "$P.t" "$P" && rm -f "$P.tmp" "$P.t" || { echo "sim.sh: opt/optimize.sh failed on $BASE (printed by another version of the compiler?)" >&2; exit 2; }
    fi ;;
  *) echo "sim.sh: --platform regular or optimized" >&2; exit 2 ;;
esac
case "${1:-}" in
  --ring)
    [ $# -eq 7 ] || { echo "sim.sh: --ring <persons> '<state losses>' '<identity losses>' <hours> <seed> <log>" >&2; exit 2; }
    N=$2; CR=$3; LO=$4; H=$5; SEED=$6; LOG=$7
    D="$HERE/build/ring-$N-${CR// /_}-${LO// /_}-$H-$SEED"
    bash "$HERE/genN.sh" "$N" "$CR" "$LO" "$H" "$SEED" > "$D.glp"
    # SF_UNFRIEND=0: no ends of friendship in the persons' steady state (step 14 sends a checkpoint instead)
    [ "${SF_UNFRIEND:-1}" = 0 ] && sed -i "s/sf_steady1(noask, 14,/sf_steady1(noask, 99,/; s/'=<'(var('X?'), 13)/'=<'(var('X?'), 14)/" "$D.glp"
    rm -rf "$D"; mkdir -p "$D"
    sed "s/records_replacement('Peer', 'Peer', 'Peer')\]/records_replacement('Peer', 'Peer', 'Peer'), epoch('Peer', 'Integer'), rec_epoch('Peer', 'Peer', 'Integer')]/" "$GLP/cascade/Secure-Friendship/interface.glp" > "$D.interface.glp"
    grep -q "rec_epoch" "$D.interface.glp" || { echo "sim.sh: the interface's Atom type was not extended" >&2; exit 2; }
    bash "$GLP/programs/sglp/transform.sh" --interface "$D.interface.glp" --source "$D.glp" --out "$D" > "$D.transform.txt" 2>&1 ||
      { echo "sim.sh: transform.sh failed, see $D.transform.txt" >&2; exit 2; }
    PRINTED=$D; AGENTS=census; UNTIL="$H hour" ;;
  --printed)
    [ $# -eq 6 ] || { echo "sim.sh: --printed <dir> <agents|census> \"<count> <unit>\" <seed> <log>" >&2; exit 2; }
    PRINTED=$2; AGENTS=$3; UNTIL=$4; SEED=$5; LOG=$6 ;;
  *) echo "sim.sh: --ring or --printed; see the head of this file" >&2; exit 2 ;;
esac
case "$LOG" in /*) ;; *) LOG="$PWD/$LOG" ;; esac
cd "$GLP"
FAULTS="$FAULTS" NET_TAP="$HERE/tap.sh" bash programs/sglp/cva/run.sh "$P" "$PRINTED" "$AGENTS" "$UNTIL" "$SEED" "$LOG"
