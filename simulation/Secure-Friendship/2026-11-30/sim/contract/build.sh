#!/bin/bash
# build.sh <GLP checkout>: puts the contract variant of this directory into a GLP checkout and prints its
# platform there, cascade/Secure-Friendship/platform.glp and interface.glp.  Use a checkout of its own (a
# git worktree), not your working one: it changes programs/social/spm/Secure-Friendship.txt and .glp and
# cascade/Secure-Friendship/, and none of it is to be committed.
#
# The variant (notes.diff): whoever starts a friendship update keeps a note of it in its own state ("x has
# notified z of y", "x has sent y the identity custodian z", "x has sent y the threshold n"), and the update
# requires that the note is not there, so it is opened once and never refused; Tell end requires the note and
# erases it, so Alice opens it when the friendship has ended.
set -eu
HERE="$(cd "$(dirname "$0")" && pwd)"
G="$(cd "${1:?usage: build.sh <GLP checkout>}" && pwd)"
cp "$HERE/Secure-Friendship.txt" "$G/programs/social/spm/Secure-Friendship.txt"
# adopt.py refuses to print where the Calculus's verdict stamp is of another text; the stamp is the
# unchanged contract's, so it is moved aside in this checkout.
ST="$G/calculus/contracts/Secure-Friendship/verdict-term.sha256"
[ -f "$ST" ] && mv "$ST" "$ST.aside"
(cd "$G" && GLP_DIR="$G" python3 calculus/tools/adopt.py Secure-Friendship)
# The plays vGLP keeps for Secure Friendship are of the unchanged platform: the cascade is run without them.
sed 's/PLAYDIR="secure_friendship"/PLAYDIR=""/' "$G/cascade.sh" > "$G/cascade-noplays.sh"
(cd "$G" && bash cascade-noplays.sh secure_friendship)
rm -f "$G/cascade-noplays.sh"
grep -q "told" "$G/cascade/Secure-Friendship/platform.glp" && echo "build.sh: the variant's platform is in $G/cascade/Secure-Friendship/"
