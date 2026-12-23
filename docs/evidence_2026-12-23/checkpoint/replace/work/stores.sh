#!/bin/bash
# stores.sh ROW < queries : crates.io, npm, PyPI(simple name probe not possible -> skipped), Hugging Face models/datasets/spaces, apt
W=/tmp/claude-0/s/965460109556/scratchpad/replace; row=$1
lg(){ printf '%s\t%s\t%s\t%s\t%s\n' "$(date -u +%FT%TZ)" "$row" "$1" "$2" "N=$3" >> $W/logs/queries2.tsv; }
while IFS= read -r l; do [ -z "$l" ] && continue; e=$(jq -rn --arg x "$l" '$x|@uri'); echo "### $l"
 r=$(curl -sS -m 25 -A 'tool-survey' "https://crates.io/api/v1/crates?q=$e&per_page=6" 2>&1 | jq -r '"\(.meta.total)",(.crates[]|[.name,.recent_downloads,.updated_at[0:10],(.description//""|gsub("\n";" "))[0:80]]|@tsv)' 2>&1); lg crates "$l" "$(echo "$r"|head -1|cut -c1-50)"; echo "crates $r"|head -7
 r=$(npm search --json "$l" 2>/dev/null | jq -r '"\(length)",(.[0:5][]|[.name,.version,(.date//"")[0:10],(.description//"")[0:80]]|@tsv)' 2>&1); lg npm "$l" "$(echo "$r"|head -1|cut -c1-50)"; echo "npm $r"|head -6
 for k in models spaces datasets; do r=$(curl -sS -m 25 "https://huggingface.co/api/$k?search=$e&limit=5" 2>&1 | jq -r '"\(length)",(.[]|.id)' 2>&1); lg hf-$k "$l" "$(echo "$r"|head -1|cut -c1-50)"; echo "hf-$k $(echo $r|cut -c1-300)"; done
 r=$(apt-cache search "$l" 2>/dev/null); lg apt "$l" "$(echo -n "$r"|grep -c .)"; echo "$r"|head -6|sed 's/^/apt /'
done
