import sys,subprocess,re,os
R=sys.argv[1]; src=open(R+'/fixtures/ts500_golden/netlist/TS500.net').read(); L=src.split('\n')
def sub(a,b,n=1): assert a in src,a; return src.replace(a,b,n)
V={'clean':src,
'dup_ref':sub('R2 R 3k9 1=BYPASS 2=DRIVE_IN_SUM','R1 R 3k9 1=BYPASS 2=DRIVE_IN_SUM'),
'dup_pin':sub('R3 R 2k2 1=DRIVE_INV_OUT 2=DRIVE_POT_PLUS','R3 R 2k2 1=DRIVE_INV_OUT 1=DRIVE_POT_PLUS'),
'no_value':sub('R3 R 2k2 1=','R3 R 1='),
'no_net':sub('R3 R 2k2 1=DRIVE_INV_OUT','R3 R 2k2 1='),
'floating':sub('R8 R 5k6 1=PREEMP_FB','R8 R 5k6 1=PREEMP_FBX'),
'bad_value':sub('R5 R 100k','R5 R 1OOk'),
'value_chg':sub('R5 R 100k','R5 R 120k'),
'pin_swap_net':sub('R9 R 10k 1=VU1_A','R9 R 10k 1=VU1_B'),
'part_removed':sub('C5 C 220p 1=PREEMP_FB 2=VU1_A\n',''),
'opamp_supply_open':src.replace('4=V- ','4=- ',1),
'two_outputs_short':sub('R60 R 10k 1=DRIVE_IN_SUM 2=DRIVE_INV_OUT\nU1 OPA2134 OPA2134 1=DRIVE_OUT','R60 R 10k 1=DRIVE_IN_SUM 2=DRIVE_INV_OUT\nU1 OPA2134 OPA2134 1=DRIVE_INV_OUT'),
}
for k,t in V.items(): open(f'nl/{k}.net','w').write(t)
