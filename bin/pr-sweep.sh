#!/bin/bash
# Lists open PRs not by EShapiro2 in the project repos, with the last comment time and author (Udi 2026-11-29 17:14 standing duty).
# The papers' repositories are here since 2026-12-29: a pull request on a paper is mailed to Papers (CLAUDE.md).
for r in GLP Villagers Children Compiling-GC-into-vGLP Grassroots-Mail Grassroots-Project-Overview \
  IVMAT DigitalRealisation-of-Grassroots-Contracts GCC-Grassroots-Contracts-Calculus vGLP-Compiling-it-to-sGLP-dGLP-and-fGLP \
  GLP-ICLP-2026 CGLP GSG-Grassroots-Social-Graph GFF-Grassroots-Feeds-and-Followers GO-Grassroots-Organisations; do
  gh api "repos/EShapiro2/$r" --jq .id >/dev/null 2>&1 || { echo "ERROR: $r is not attached: add it by add_repo"; continue; }
  gh api "repos/EShapiro2/$r/pulls?state=open&per_page=100" --jq '.[] | select(.user.login!="EShapiro2") | "\(.number)\t\(.user.login)\t\(.created_at)\t\(.updated_at)\t\(.title[0:70])"' 2>/dev/null | while IFS=$'\t' read n u c up t; do
    last=$(gh api "repos/EShapiro2/$r/issues/$n/comments?per_page=100" --jq '[.[]|{a:.user.login,t:.created_at}]|last|"\(.t // "-") \(.a // "-")"' 2>/dev/null)
    echo "$r#$n	$u	opened $c	last-comment $last	$t"
  done
done
