#!/usr/bin/env bash
# Licence ladder, pase 66. Anchored on the GRANT PHRASE, not the name (65-L4),
# with the CASE rung in front of the path glob (65-L3), and a WAIVER rung (nom. 4).
# Usage: licladder.sh owner/repo
R="$1"; OUT="$2"; mkdir -p "$OUT"
BRANCHES="main master develop"
# case-varied path list: upper, lower, mixed, plus known ASF carrier
PATHS="LICENSE LICENSE.md LICENSE.txt license license.md license.txt COPYING COPYING.md Licence LICENCE APACHE_LICENSETEXT.md LICENSE-MIT"
found=""; fb=""; fp=""
for b in $BRANCHES; do
  for p in $PATHS; do
    code=$(curl -sS -o "$OUT/body.tmp" -w '%{http_code}' "https://raw.githubusercontent.com/$R/$b/$p" 2>/dev/null)
    if [ "$code" = "200" ]; then found="yes"; fb="$b"; fp="$p"; break 2; fi
  done
done
if [ -z "$found" ]; then echo "$R|NOFILE|-|-|-|-|-|-"; return 2>/dev/null || exit 0; fi
F="$OUT/$(echo "$R" | tr '/' '_').license"
mv "$OUT/body.tmp" "$F"
bytes=$(wc -c < "$F" | tr -d ' ')
sha=$(sha256sum "$F" | cut -c1-12)
name_any=$(grep -c 'MIT' "$F" 2>/dev/null | head -1 | tr -d "\n")
name_word=$(grep -cw 'MIT' "$F" 2>/dev/null | head -1 | tr -d "\n")
# THE GRANT PHRASE: the operative words, not the label
# FAMILY-AWARE grant detection. Each family needs its OWN rung; a missing rung
# makes grant=0, which is INDISTINGUISHABLE from "no licence". So we name the
# family, and report UNKNOWN-FAMILY rather than a bare 0 (defect found p66).
fam="UNKNOWN-FAMILY"
# FIRST-MATCH-WINS, most-specific first. Order is a CORRECTNESS property, because
# licence texts NAME OTHER LICENCES: MPL-2.0 cites GPL/LGPL/AGPL in its secondary-
# licence section, so a last-match-wins ladder declares MPL to be GPL. Measured p66.
if   grep -qiE "mozilla public license" "$F"; then fam="MPL-2"
elif grep -qiE "permission is hereby granted, free of charge" "$F"; then fam="MIT-ISH"
elif grep -qiE "licensed under the apache license|licenses? this file to you under|apache license, version 2" "$F"; then fam="APACHE-2"
elif grep -qiE "redistribution and use in source and binary forms" "$F"; then fam="BSD-ISH"
elif grep -qiE "cc0 1.0|dedicates? .* public domain|waives? all" "$F"; then fam="WAIVER"
elif grep -qiE "gnu affero general public license" "$F"; then fam="AGPL"
elif grep -qiE "gnu general public license" "$F"; then fam="GPL-ISH"
fi
if [ "$fam" = "UNKNOWN-FAMILY" ]; then grant=0; else grant=1; fi
waive=$(grep -ciE 'waive|public domain|CC0' "$F" 2>/dev/null | head -1 | tr -d "\n")
printf '%s|%s|%s|%s B|%s|any=%s|word=%s|grant=%s|fam=%s\n' "$R" "$fp" "$fb" "$bytes" "$sha" "$name_any" "$name_word" "$grant" "$fam"
