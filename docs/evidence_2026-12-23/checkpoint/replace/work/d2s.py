import sys,math; sys.path.insert(0,sys.argv[1]+'/src')
import types
from datasheet2spice.fitting import fit_diode_basic
class P:
    d={'ratings':{'vrrm_v':100},'static':{'forward_voltage':{'if_a':0.01,'vf_v':float(sys.argv[2])}}}
    def get_path(self,*k,default=None):
        o=self.d
        for x in k:
            if x not in o: return default
            o=o[x]
        return o
r=fit_diode_basic(P()).parameters; print(f".MODEL D2S D (IS={r['IS']:.6g} N={r['N']} RS={r['RS']:.6g})")
