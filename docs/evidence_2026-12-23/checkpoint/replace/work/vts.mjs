import fs from 'node:fs';const [d,csv]=process.argv.slice(2);
const {fitToTargets,getModel}=await import(d+'/lib/tube.js');
const rows=fs.readFileSync(csv,'utf8').split(/\r?\n/).filter(l=>/^[-\d]/.test(l)).map(l=>l.split(',').map(Number));
for(const [n,wt] of [['VTS_W',1],['VTS',0]]){
const pts=rows.map(r=>({Eg:r[0],Ep:r[1],ip:r[2],w:wt?1/Math.max(r[2],1e-5):1}));
let p={...getModel('koren').defaults.triode,MU:100,VCT:0};
for(let k=0;k<10;k++)p=fitToTargets('koren','triode',p,pts,{iterations:300,keys:['MU','EX','KG1','KP','KVB']});
console.log(`.MODEL ${n} TRIODE (MU=${p.MU} EX=${p.EX} KG1=${p.KG1} KP=${p.KP} KVB=${p.KVB})`);}
