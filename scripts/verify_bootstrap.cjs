const fs=require('fs')
const json=p=>JSON.parse(fs.readFileSync(p,'utf8')),file=__dirname+'/../results/audit/'
const rows=json(file+'groups.json').rows
const scores=fs.readFileSync(file+'../scores.jsonl','utf8').trim().split('\n').map(JSON.parse)
const index=new Map(scores.map(r=>[[r.model,r.task,r.variant].join(),r]))
let task=new Map(),tool=new Map(),caps={},rank={}
for(let x of rows){
 const {model:m,task:k,variant:v='tool',source:s='U',cluster:c=k}=x
 const entry=index.get([m,k,v].join())
 const arr=v==='tool'?tool:task
 if(!arr.has(k))arr.set(k,{s,c,diff:0})
 const e=arr.get(k)
 const val=entry.neon.score
 e[m]=(e[m]||0)+val/(s==='U'?1:2)
 if(v!=='tool')e.diff+=(v==='gündelik'?-1:1)*val/13
 for(const j of ['neon','terra']){
 const track=j+(s==='U'?'Tool':'Text')
 caps[track]??={};caps[track][m]??={raw:0,score:0,cut:0}
 let out=caps[track][m],z=entry[j]
 for(const h of ['raw','score'])out[h]+=z[h]/(s==='U'?30:200)
 out.cut+=+(z.score<z.raw)
 }
}
for(const [k,v] of Object.entries(caps)){
 let ord=f=>Object.keys(v).sort((a,b)=>v[b][f]-v[a][f])
 rank[k]={affected:Object.values(v).reduce((a,b)=>a+b.cut,0),raw:ord('raw'),final:ord('score')}
}
const avg=a=>a.reduce((x,y)=>x+y,0)/a.length
const groups=items=>Object.values(Object.groupBy([...items.values()],x=>x.s)).map(z=>Object.values(Object.groupBy(z,x=>x.c)))
let state=20261221
function boot(items,f){
 const strata=groups(items).map(s=>s.map(q=>[q.map(f).reduce((a,b)=>a+b,0),q.length]))
 let estimates=[]
 for(let trial=0;trial<20000;trial++){
 let v=0
 for(let stratum of strata){
 let total=0,count=0
 for(let j=0;j<stratum.length;j++){
 state=(Math.imul(1664525,state)+1013904223)>>>0
 const [a,n]=stratum[Math.floor(state*stratum.length/4294967296)]
 total+=a;count+=n
 }
 v+=total/count
 }
 estimates.push(v/strata.length)
 }
 estimates.sort((x,y)=>x-y)
 return [avg([...items.values()].map(f)),estimates[500],estimates[19499]]
}
const gaps=[['DeepSeek','Luna'],['TRGemma','Qwen'],['TRGemma','Talimat'],['TRGemma','Bilge'],['Talimat','Bilge'],['Luna','Haiku'],['Qwen','TRGemma'],['TRGemma','Talimat']].map(([a,b],i)=>[a,b,...boot(i>=5?tool:task,x=>x[a]-x[b])])
const diff=boot(task,x=>x.diff)
const balanced=Object.fromEntries(Object.keys(caps.neonText).map(m=>[m,avg(groups(task).map(s=>avg(s.map(g=>avg(g.map(x=>x[m]))))))]))
const expected=json(file+'bootstrap.json')
for (const [k,value] of Object.entries({gaps,diff,balanced,rank}))require('node:assert/strict').deepEqual(value,expected[k])
console.log('Bootstrap OK',gaps,diff)
