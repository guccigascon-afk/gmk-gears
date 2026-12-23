W=/tmp/claude-0/s/965460109556/scratchpad/replace
while IFS='|' read r qs; do echo "#### $r"; echo "$qs" | tr ';' '\n' | $W/work/q.sh $r 5 | cut -c1-120; done < $W/work/q4.txt > $W/logs/q4_out.txt 2>&1
