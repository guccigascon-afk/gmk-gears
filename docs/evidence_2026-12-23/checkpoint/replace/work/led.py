import sys; sys.path.insert(0,sys.argv[1]); import evidence_ledger as el, sqlite3, os
db='led/a.sqlite3'; os.path.exists(db) and os.remove(db); c=el.connect(db)
page='The BC550C has a typical hFE of 520 at 2 mA.\n\nThe 12AX7 plate resistance is 62.5 k at 250 V.\n'
el.add_source(c,'S1','ds',page.encode(),url='http://x/ds')
el.add_claim(c,'C1','S1#P001','BC550C','hfe','hFE typ 520','ACTUAL_CLAIM'); c.commit()
st=lambda: [(r['claim_id'],r['status']) for r in el.report(c)]
print('clean',st())
try: el.add_claim(c,'C2','S1#P009','x','y','not on page','ACTUAL_CLAIM'); print('missing anchor accepted')
except Exception as e: print('missing anchor rejected',type(e).__name__)
el.add_claim(c,'C3','S1#P002','BC550C','hfe','hFE typ 999 (words not on the page)','ACTUAL_CLAIM'); print('unsupported statement',st()[-1])
c.execute("update anchors set text='hFE of 999' where anchor_id='S1#P001'"); c.commit(); print('stored text edited in DB ->',st()[0])
el.add_source(c,'S2','ds',page.replace('520','420').encode(),url='http://x/ds'); print('page re-captured, changed ->',st()[0])
