const fs=require('fs');const [d,csv]=process.argv.slice(2);
for(const f of ['sim-engine.js','koren-fit.js'])(0,eval)(fs.readFileSync(d+'/'+f,'utf8'));
const pts=fs.readFileSync(csv,'utf8').split(/\r?\n/).filter(l=>/^[-\d]/.test(l)).map(l=>l.split(',').map(Number)).map(r=>({vg:r[0],va:r[1],iaMa:r[2]*1000}));
const r=globalThis.KorenFit.fit(pts,{mu:100,kg:1060,kp:600,kvb:300,x:1.4},'triode');const p=r.params;
console.log(`.MODEL KOTHF TRIODE (MU=${p.mu} EX=${p.x} KG1=${p.kg} KP=${p.kp} KVB=${p.kvb})`);
