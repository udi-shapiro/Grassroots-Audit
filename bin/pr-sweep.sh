#!/bin/bash
# Lists open PRs not by EShapiro2 in the project repos, with the last comment time and author (Udi 2026-11-29 17:14 standing duty).
for r in GLP Villagers Children Compiling-GC-into-vGLP Grassroots-Mail Grassroots-Project-Overview; do
  gh api "repos/EShapiro2/$r/pulls?state=open&per_page=100" --jq '.[] | select(.user.login!="EShapiro2") | "\(.number)\t\(.user.login)\t\(.created_at)\t\(.updated_at)\t\(.title[0:70])"' 2>/dev/null | while IFS=$'\t' read n u c up t; do
    last=$(gh api "repos/EShapiro2/$r/issues/$n/comments?per_page=100" --jq '[.[]|{a:.user.login,t:.created_at}]|last|"\(.t // "-") \(.a // "-")"' 2>/dev/null)
    echo "$r#$n	$u	opened $c	last-comment $last	$t"
  done
done
