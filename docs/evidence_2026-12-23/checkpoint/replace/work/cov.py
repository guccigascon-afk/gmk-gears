# cov.py: single source of coverage.tsv (rows as tuples). Edit rows, rerun.
import csv
H=['step','row','stores_and_queries','candidates','tried','command_and_result','licence','rounds_without_new','exhausted','verdict']
exec(open('/tmp/claude-0/s/965460109556/scratchpad/replace/work/cov_rows.py').read())
with open('/tmp/claude-0/s/965460109556/scratchpad/replace/coverage.tsv','w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(H)
    for r in R: assert len(r)==len(H),(len(r),r[1]); w.writerow([str(x).replace('\t',' ').replace('\n',' ') for x in r])
print(len(R),'rows;',sum(r[8]=='yes' for r in R),'exhausted')
