# xf.py: PyOpenMagnetics: EI lamination audio transformer with a custom silicon-steel material: L, leakage, capacitance vs hand formulas
import PyOpenMagnetics as M,json,copy,math,sys,time
m=copy.deepcopy(M.find_core_material_by_name('Supermalloy 4mil')); m['name']='custom GO steel 0.35mm'; m['family']='custom'; m['permeability']['initial']['value']=float(sys.argv[1]); m['laminationThickness']['nominal']=3.5e-4
m['saturation']=[dict(magneticField=800.,magneticFluxDensity=1.8,temperature=25.)]; m['coerciveForce']=[dict(magneticField=30.,magneticFluxDensity=0.,temperature=25.)]
sh=M.find_core_shape_by_name('EI 12.7/4.7/1.4/12.7/1.99/6.35/1.7'); d=sh['dimensions']; print({k:v.get('nominal') or (v.get('minimum'),v.get('maximum')) for k,v in d.items()},sh['family'])
def dim(x): return dict(nominal=x)
f=1e-3; S=dict(magneticCircuit='open',type='custom',family='ei',name='EI-41 style',dimensions={**{k:dim(1e-3) for k in d}, 'A':dim(41e-3),'B':dim(27.2e-3),'C':dim(16e-3),'D':dim(20.3e-3),'E':dim(27.7e-3),'F':dim(13.6e-3),'K':dim(6.8e-3)})
if 'G' in d: S['dimensions'].pop('G',None)
core=M.calculate_core_data(dict(name='c',functionalDescription=dict(type='pieceAndPlate',material=m,shape=S,gapping=[dict(type='residual',length=5e-6)]*3,numberStacks=1)),False)
if 'errorMessage' in core or isinstance(core,str): print(str(core)[:400]); sys.exit()
e=core['processedDescription']['effectiveParameters']; print('window',core['processedDescription']['windingWindows']); print('Ae mm2 %.1f le mm %.1f'%(e['effectiveArea']*1e6,e['effectiveLength']*1e3))
w=[x for x in M.get_wire_names() if x.startswith('Round 0.1 ') or x=='Round 0.1 - Grade 1']; print('wire',w[:3]); N=(int(sys.argv[2]),int(sys.argv[2]))
bob=M.create_simple_bobbin(core,1e-3) if hasattr(M,'create_simple_bobbin') else M.create_basic_bobbin(core,1e-3)
coil=dict(bobbin=bob,functionalDescription=[dict(name=n,numberTurns=N[i],numberParallels=1,isolationSide=['primary','secondary'][i],wire=w[0]) for i,n in enumerate(('Primary','Secondary'))])
t=time.time()
for pat,rep in (([0,1],1),([0,1],2)):
    c=M.wind(copy.deepcopy(coil),rep,[.5,.5],pat,[]); 
    if not isinstance(c,dict) or 'turnsDescription' not in c or not c['turnsDescription']: print('wind',str(c)[:300]); continue
    mag=dict(core=core,coil=c); L=len(c['layersDescription']); print('  layers',[(l['name'],l['partialWindings'][0]['winding'],round(l['coordinates'][0]*1e3,2),round(l['dimensions'][0]*1e3,2),round(l['dimensions'][1]*1e3,2)) for l in c['layersDescription']]); lk=M.calculate_leakage_inductance(mag,1000.,0)
    print('pattern x%d: layers %d, turns placed %d, leakage'%(rep,L,len(c['turnsDescription'])),json.dumps(lk)[:300] if 'leakageInductancePerWinding' not in lk else lk['leakageInductancePerWinding'])
    op=dict(conditions=dict(ambientTemperature=25),excitationsPerWinding=[dict(frequency=1000.,current=dict(waveform=dict(data=[-1e-3,1e-3,-1e-3],time=[0,5e-4,1e-3])),voltage=dict(waveform=dict(data=[-1,1,-1],time=[0,5e-4,1e-3])))]*2)
    try: print('  L mag H',M.calculate_inductance_from_number_turns_and_gapping(core,c,op,dict(reluctance='ZHANG')))
    except Exception as x: print('  L',str(x)[:200])
    if '-c' in sys.argv:
        try: s=M.calculate_stray_capacitance(c,op,{}); print('  C keys',list(s)[:8]); print('  ',json.dumps(s.get('maxwellCapacitanceMatrix') or s)[:700])
        except Exception as x: print('  C',str(x)[:200])
print('time %.1f s'%(time.time()-t))
