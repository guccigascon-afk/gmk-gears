import sys,csv
from frictionless import Schema,Resource,Checklist,checks,system
rows=[l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if l.strip() and l[0]!='#']
S=Schema.from_descriptor('targets.schema.yaml'); S.missing_values=['','-']
src=[l.split('\t')[0] for l in open(sys.argv[2]) if l.strip() and l[0]!='#']
R=Resource(data=[[f.name for f in S.fields]]+rows,schema=S)
C=Checklist(checks=[checks.row_constraint(formula="metric!='gr_db' or target<=0"),checks.row_constraint(formula="metric in ('fr_db','tp_v','wav_null_db','wav_fr_db') or in_dbu is not None"),checks.row_constraint(formula="not metric in ('wav_null_db','wav_fr_db') or grade=='capture'"),checks.row_constraint(formula=f"src_id in {src!r}")])
rep=R.validate(C); errs=[e.message for t in rep.tasks for e in t.errors]
if not any(r[2]=='holdout' for r in rows): errs.append('0 holdout rows')
print('valid' if not errs else 'INVALID: '+' | '.join(errs)[:200])
