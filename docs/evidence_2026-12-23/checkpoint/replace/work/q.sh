#!/bin/bash
# q.sh ROW < queries (one per line): GitHub repository search, logs each query with result count
W=/tmp/claude-0/s/965460109556/scratchpad/replace; row=$1; n=${2:-8}
while IFS= read -r l; do [ -z "$l" ] && continue
 r=$(gh api -X GET search/repositories -f q="$l" -f sort=stars -f per_page=$n -q '"N=\(.total_count)",(.items[]|[.full_name,.stargazers_count,(.license.spdx_id//"none"),.pushed_at[0:10],(.description//"")[0:85]]|@tsv)' 2>&1)
 printf '%s\t%s\tgithub-repos\t%s\t%s\n' "$(date -u +%FT%TZ)" "$row" "$l" "$(echo "$r"|head -1|cut -c1-60)" >> $W/logs/queries2.tsv
 echo "## $l  $(echo "$r"|head -1|cut -c1-80)"; echo "$r"|tail -n +2; sleep 2.1; done
