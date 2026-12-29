#!/bin/bash
# Audit's hourly sweep, steps 1, 2, 4 and 5 (Audit T12, 2026-12-23).  Usage: sweep.sh "<session name>"
# L, the time of the last sweep, and B, the auditors' main last read, are read from the last "Next L=" line of the log.
set -u
NAME=$1; AUD=$(cd "$(dirname "$0")/.." && pwd); MAIL=${MAIL:-/home/user/Grassroots-Mail}; export GLP=${GLP:-/home/user/GLP}
S=$(mktemp -d); R=repos/udi-shapiro/Grassroots-Audit; cd "$AUD"
last=$(grep 'Next L=' docs/handover-2026-11-23.md | tail -1)
L=$(sed -n 's/.*Next L=\([^ ]*\) .*/\1/p' <<<"$last"); B=$(sed -n 's/.* B=\([0-9a-f]*\).*/\1/p' <<<"$last")
[ -n "$L" ] && [ -n "$B" ] || { echo "ERROR: no L or B in the log"; exit 1; }
echo "now $(date -u +%Y-%m-%dT%H:%M:%SZ) L=$L B=$B"
(git -C "$GLP" pull -q --ff-only 2>&1; cd "$MAIL" && bash bin/mail-read Audit "$NAME") > "$S/mail" 2>&1 &
bash bin/pr-sweep.sh > "$S/pr" 2>&1 &
{ for n in 1 2; do gh api "repos/EShapiro2/GLP-Networking-API/issues/$n/comments?per_page=100" --jq ".[]|select(.created_at>\"$L\")|\"$n \(.user.login) \(.created_at)\""; done
  gh api "repos/EShapiro2/GLP-Networking-API/pulls?state=open&per_page=100" --jq '.[]|"open \(.number) \(.user.login) \(.updated_at) \(.title)"'; } > "$S/gna" 2>&1 &
{ echo ---audit prs; gh api "$R/pulls?state=all&sort=updated&direction=desc&per_page=3" --jq '.[]|"\(.number) \(.state) \(.user.login) \(.updated_at) \(.head.sha[0:8]) \(.title)"'
  echo ---audit issues updated; gh api "$R/issues?state=all&since=$L&per_page=100" --jq '.[]|select(.pull_request==null)|"\(.number) \(.state) \(.user.login) \(.created_at) \(.updated_at) \(.title) [\([.labels[].name]|join(","))]"'
  echo ---audit comments not ours; gh api "$R/issues/comments?since=$L&per_page=100" --jq '.[]|select(.user.login!="EShapiro2")|"\(.issue_url|split("/")|last) \(.user.login) \(.created_at)"'
  echo ---audit review comments; gh api "$R/pulls/comments?since=$L&per_page=100" --jq '.[]|"\(.pull_request_url|split("/")|last) \(.user.login) \(.created_at)"'; } > "$S/audit" 2>&1 &
# The issues of GLP and of GNA (Audit T13, 2026-12-29: no sweep read them until then, and 67 of GLP's 93 open ones had no answer).
{ for r in GLP GLP-Networking-API; do Q=repos/EShapiro2/$r
    gh api "$Q/issues?state=all&since=$L&per_page=100" --jq ".[]|select(.pull_request==null)|\"$r \(.number) \(.state) \(.user.login) opened \(.created_at) updated \(.updated_at) comments \(.comments) \(.title)\""
    gh api "$Q/issues/comments?since=$L&per_page=100" --jq ".[]|select(.user.login!=\"EShapiro2\")|\"$r \(.issue_url|split(\"/\")|last) comment \(.id) \(.user.login) \(.created_at)\""; done
  for p in 1 2; do gh api "repos/EShapiro2/GLP/issues?state=open&per_page=100&page=$p"; done | jq -rs 'add|map(select(.pull_request==null and .user.login!="EShapiro2"))|"open \(length), with no comment \(map(select(.comments==0))|length): \(map(select(.comments==0).number|tostring)|sort_by(tonumber)|join(" "))"'
  # The last comment is another's: an open issue may have a comment and no answer of ours (GLP 189, 135, 95 and 83, 2026-12-29).
  for r in EShapiro2/GLP udi-shapiro/Grassroots-Audit; do T=$(mktemp -d)
    for p in 1 2 3 4; do gh api "repos/$r/issues?state=open&per_page=100&page=$p"; done | jq -s 'add|map(select(.pull_request==null)|.number)' > "$T/o"
    p=1; while gh api "repos/$r/issues/comments?sort=created&direction=asc&per_page=100&page=$p" > "$T/c$p" && [ "$(jq length "$T/c$p")" = 100 ]; do p=$((p+1)); done
    jq -rs --slurpfile o "$T/o" --arg r "$r" 'add|map({n:(.issue_url|split("/")|last|tonumber),u:.user.login,d:.created_at})|group_by(.n)|map(max_by(.d))|map(select(.u!="EShapiro2" and (.n as $n|$o[0]|index($n))))|"\($r): open, the last comment not ours: \(map("\(.n) (\(.u) \(.d[0:10]))")|join(", "))"' "$T"/c*; rm -rf "$T"; done; } > "$S/glpi" 2>&1 &
{ bash bin/feedback-sweep.sh; echo "---auditors' main"; git fetch -q --depth 50 origin main && git log --oneline "$B..origin/main"; } > "$S/fb" 2>&1 &
wait
echo "---rule: mail each new review, finding or pull request on the text of a paper to Papers_inbox at once (CLAUDE.md)"; echo ---feedback; cat "$S/fb" "$S/audit"; echo ---GNA; cat "$S/gna"; echo "---open pull requests"; cat "$S/pr"; echo "---issues of GLP and GNA"; cat "$S/glpi"; echo ---mail; cat "$S/mail"
# Coordination T25, 2026-12-29 14:13 UTC: if Coordination is in this list, nudge its thread.
echo "---unread inboxes"; (cd "$MAIL" && bash bin/mail-unread)
rm -rf "$S"
