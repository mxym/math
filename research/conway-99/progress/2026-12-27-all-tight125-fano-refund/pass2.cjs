#!/usr/bin/env node
'use strict';
// Regenerate the 371 tight boards and measure actual labeled receiver-key inventories.
// Pinned prior enumerators supply the old-board census, original Schur tests and canonicalization.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const root=process.argv[2]||path.resolve(__dirname,'..');
const get=(f,w)=>{const b=fs.readFileSync(path.join(root,f));const h=crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');assert.equal(h,w);return b.toString('utf8')};
const s371=get('2026-12-27-all-tight125-no-common-key-fano/verify.cjs','36d9fc1fe4f2713bf93c458bb91b203c7ccee127'),sOld=get('2026-12-27-tight125-paying-fano-receiver/verify.cjs','af69a2de4055b4ce65e8856a0ac84d78f8e136eb');

const wt=require('node:worker_threads'),sRefund=get('2026-12-27-paying-tight125-fano-receiver-refund/verify.cjs','24ccd4f06ee3981ea6090185e6ec71c59285c4e8');
const base=wt.isMainThread?new Function('require','console','process',s371.slice(0,s371.indexOf('function Ds(board)'))+';return base')(require,{log:()=>{}},{argv:[]}):wt.workerData;
function splice(s,a,b){assert.equal(s.split(a).length,2,a);return s.replace(a,b)}
const aa=sRefund.indexOf('function makeSchur(A)'),b=sRefund.indexOf('function Ds(board)'),c=sRefund.indexOf('function fpats('),d=sRefund.indexOf('function closeTwelve(data');
const sOld2=sOld;let hd=sOld.slice(sOld.indexOf('function Ds(board)'),sOld.indexOf('function fpats('));
hd=splice(hd,'if(t==2&&(e<1||e>2)||t==3&&(e<3||e>6))continue;','if(t==2&&(e<1||e>2))continue;');
hd=splice(hd,'if(M0.some(j=>pc(pn[j]&am)>1))continue;','if(M0.some(j=>pc(pn[j]&am)>1||pc(nn[j]&dm)>1)||Ao.some(i=>Ao.some(j=>A[i][j])))continue;');
hd=splice(hd,'let cs=K.filter(i=>deg[i]==0)','let cs=K.filter(i=>deg[i]==0&&!Ao.some(j=>A[i][j]))');
hd=splice(hd,'if(t==2&&3*e+cs.length>7)continue;','');
hd=splice(hd,'||t==3&&3*e+c0+K.reduce((s,i)=>s+(deg[i]==0),0)-c0>20','');

const body=sRefund.slice(aa,b)+sRefund.slice(b,c).replace('function Ds(','function oldDs(')+hd+splice(sRefund.slice(c,d),'if(b<2+hh)return null;if(PHASE===1&&b==3&&ok[0]&&ok[1])','if(b<2+hh||b==2||b==3&&ok[0]&&ok[1]&&priorSources.has(iSrc))return null;if(b==3&&ok[0]&&ok[1])')+";const PHASE=2,EM=new Map,IM=new Map,dark=new Map,TARGET=targets;let iSrc=sid,ZC;\ntry{ZC=station(board[4],makeSchur(board[4]));}catch(e){ZC={accept:()=>true};}\nFanoTiles(board,priorSources.has(iSrc)?oldDs(board):Ds(board));\nreturn [[...EM].map(([k,x])=>[k,x.b,x.pays,x.hh,x.aa,x.payAt,x.board,[...x.st].map(([l,st])=>[l,st.dm,st.a,st.w,[...st.patterns]])]),[...dark.values()]];";
const doSource=new Function('targets','sid','board','priorSources',body),paid=new Set([353,355,356,358,360,362,363,365]),ids=[353,355,356,358,360,362,363,365,354,357,359,361,364,366,367,368,369,370],T=new Set(JSON.parse(fs.readFileSync(path.join(__dirname,'targets.json'),'utf8')));
const locals=sRefund.slice(aa,b)+sRefund.slice(sRefund.indexOf('function station('),sRefund.indexOf('function yout('))+sRefund.slice(sRefund.indexOf('function combSession('),d);
const [getComp,payScore,zeroRows]=new Function(locals+';return [combSession,payScore,zeroRows]')();
if(!wt.isMainThread)wt.parentPort.on('message',i=>wt.parentPort.postMessage([i,doSource(T,i,base[i],paid)]));
else main().catch(e=>{console.error(e);process.exitCode=1});
function autom25(A){
 const N=Array.from({length:18},(_,i)=>i+7),nb=A.map(r=>r.reduce((s,x,j)=>s+x*2**j,0)),idx={};for(let v of N)(idx[nb[v]&127]??=[]).push(v);
 const perm=[],tri=[],P=[0,1,2,3,4,5,6];
 const negDegree=v=>A[v].slice(7).reduce((a,b)=>a+b,0);
 function go(p,left){if(left.length){for(let v of left)go(p.concat(v),left.filter(j=>j!=v));return;}
  if(P.some(i=>P.some(j=>A[i][j]!==A[p[i]][p[j]])))return;const choices=N.map(i=>{const k=P.reduce((s,j)=>s+(A[i][j]<<p[j]),0);return (idx[k]||[]).filter(l=>negDegree(l)===negDegree(i));});if(choices.some(y=>!y.length))return;
  function neg(i,w,used){if(i===18){perm.push(p.concat(w));return;}for(let v of choices[i])if(!((used>>v)&1)&&w.every((u,j)=>A[i+7][j+7]===A[v][u]))neg(i+1,w.concat(v),used|1<<v);}neg(0,[],0);
 }go([],P);if(!perm.length)throw Error('no identity');return perm;
}
function canon32(row,autos){
 const [sid,t,d,a,w,c,b,nb]=row;const pc=x=>x.toString(2).replaceAll('0','').length,low=(1<<25)-1;let best=null;
 function remap(m,p){let v=0;for(let j=0;j<25;j++)if(m>>>j&1)v|=1<<p[j];return v;}
 for(const p of autos){const ao=remap(a,p),do_=remap(d<<7,p),wo=remap(w,p),header=ao+','+do_+','+wo+';';
  let masks=nb.slice(25).map(v=>remap(v&low,p));
  let pos=Array.from({length:7},(_,i)=>i).sort((x,y)=>Number(x>=7-t)-Number(y>=7-t)||masks[x]-masks[y]||x-y),block=[];
  for(let x of pos){if(!block.length||masks[block.at(-1)[0]]!==masks[x]||((block.at(-1)[0]>=7-t)!==(x>=7-t)))block.push([]);block.at(-1).push(x);}
  const common=header+pos.map(i=>masks[i]).join('.')+';';
  function walk(i,seq){if(i===block.length){const ep=seq.map(z=>seq.reduce((s,v,k)=>s+(((nb[25+z]>>>(25+v))&1)<<k),0));
   const key=common+ep.join('.');if(best===null||key<best)best=key;return;}function fill(pre,vs){if(!vs.length)return walk(i+1,seq.concat(pre));for(let v of vs)fill(pre.concat(v),vs.filter(x=>x!=v));}fill([],block[i]);}walk(0,[]);
 }return sid+';'+best;
}
function trim(k,c,bound,comp,skip=new Set()){
let sts=[...c.st.values()].filter(m=>!(c.b==3&&m.w.length>1)),gs=[];
for(let s=0;s<sts.length;s++){let p=sts[s];for(let [g,ar] of p.patterns){let tag=p.dm+'|'+p.a+'|'+p.w.join('.')+';'+g;if(skip.has(tag))continue;gs.push({s,g:ar,dm:p.dm,w:p.w,tag});}}
let n=gs.length,adj=Array.from({length:n},()=>new Int8Array(n).fill(-1)),ks=Object.keys(c.payAt).map(Number),W=gs.map(u=>u.w.reduce((s,q)=>s+(1<<ks.indexOf(q)),0)),pc=x=>x.toString(2).replaceAll('0','').length;
function ok(i,j){if(gs[i].dm===gs[j].dm)return false;if(adj[i][j]<0)adj[i][j]=adj[j][i]=+comp(gs[i].g,gs[j].g);return !!adj[i][j];}let cores=[],seen=new Set,checked=0,best=0;
function go(at,sel,m){best=Math.max(best,pc(m));if(pc(m)>bound){cores.push(sel.slice());for(let i of sel)seen.add(i);return;}
 for(let i=at;i<n;i++){if(!(W[i]&~m))continue;if(sel.every(j=>ok(i,j)))go(i+1,sel.concat(i),m|W[i]);}}go(0,[],0);
return {n,gs,cores,seen:[...seen],best};
}
function fromPat(src,A,u){let n=A.map((r,i)=>r.reduce((s,v,j)=>s+v*2**j,0)+u.ms.reduce((s,m,j)=>s+((m>>i&1)*2**(25+j)),0));for(let i=0;i<7;i++)n.push(u.ms[i]+u.E[i]*2**25);return [src,u.t,u.d>>>7,u.a,u.z,0,0,n];}
function emMerge(ids,data){let em=new Map;for(let i of ids){let rec=data[i];for(let[k,b,pays,hh,aa,payAt,board,ss]of rec[0]){let q=em.get(k);if(!q){q={b,pays,hh,aa,payAt,board,st:new Map};em.set(k,q);}if(JSON.stringify(q.board)!==JSON.stringify(board))throw Error('unmatched board');
 for(let [l,dm,a,w,ps]of ss){let u=q.st.get(l);if(!u){u={dm,a,w,patterns:new Map};q.st.set(l,u);}for(let [n,x]of ps)u.patterns.set(n,x);}}} return em;}
async function main(){let data={};const n=Number(process.argv[3]||1);assert(n>=1&&n<=32&&Number.isInteger(n));
 if(n===1)for(const id of ids){data[id]=doSource(T,id,base[id],paid);console.log('fine source',id);}
 else {let j=0;await Promise.all(Array.from({length:Math.min(n,ids.length)},()=>new Promise((resolve,reject)=>{let w=new wt.Worker(__filename,{workerData:base,argv:process.argv.slice(2)});w.on('error',reject);function next(){if(j>=ids.length){w.terminate().then(resolve,reject);return;}w.postMessage(ids[j++]);}w.on('message',([i,a])=>{data[i]=a;console.log('fine source',i);next()});next();})));}
 const reps=JSON.parse(fs.readFileSync(path.join(__dirname,'representatives.json'),'utf8')),receipts=require('./receipts.cjs'),em=emMerge(ids,data),darkMap=new Map,check25=(entry,A)=>{assert(entry[7].every((x,i)=>Number.isInteger(x)&&x>=0&&x<2**32&&!((x>>>i)&1)));for(let i=0;i<32;i++)for(let j=0;j<32;j++){assert.equal(entry[7][i]>>>j&1,entry[7][j]>>>i&1);if(i<25&&j<25)assert.equal(entry[7][i]>>>j&1,A[i][j]);}};
 let autos=new Map,Ax=i=>{if(!autos.has(i))autos.set(i,autom25(base[i][4]));return autos.get(i);},named=0;
 for(let i of ids)for(const e of data[i][1]){named++;darkMap.set(canon32(e,Ax(i)),1);}assert.equal(named,911);assert.equal(darkMap.size,412);
 let done=new Set;for(const [i,r] of reps.dark.entries()){check25(r,base[r[0]][4]);const code=canon32(r,Ax(r[0]));assert(darkMap.has(code)&&!done.has(code));done.add(code);receipts.check('dark',i,r,base[r[0]][4],zeroRows);}assert.equal(done.size,412);
 assert.equal(em.size,54);const ci=new Map(reps.anchors.map((k,i)=>[k,i]));let coreCount=0,over=[],priced=new Map,obligations=new Set;
 const rr=receipts.nineIDs();for(const i of rr){const r=reps.nine[i],index=r[0]-1000,cl=em.get(reps.anchors[index]);check25(r,cl.board);let au=autos.get(r[0])||autom25(cl.board);autos.set(r[0],au);const code=canon32(r,au);assert(!priced.has(code));priced.set(code,i);receipts.check('nine',i,r,cl.board,zeroRows);}
 let other=0;for(const [k,cl] of em){if(cl.b===3)for(const [v,s] of cl.st)if(s.w.length>1)cl.st.delete(v);
 const ans=payScore(cl),q=ans[2]+cl.b-2,theta=cl.hh===0?2:cl.hh===1?(cl.aa===1?5:4):cl.aa===1?8:6;
 if(cl.b-q>=theta){other++;continue;}assert.equal(cl.aa,0);assert.equal(cl.hh,0);assert(ci.has(k));over.push(k);
 const i=ci.get(k),auto=autos.get(1000+i)||autom25(cl.board),z=trim(k,cl,cl.b-2,getComp(cl.board)),local=new Set;
 for(const u of z.cores){assert.equal(u.length,2);let codes=u.map(j=>canon32(fromPat(1000+i,cl.board,z.gs[j].g),auto));assert(codes.some(c=>priced.has(c)));local.add(codes.sort().join('|'));}coreCount+=z.cores.length;for(const s of local)obligations.add(s);}
 assert.equal(over.length,9);assert.equal(other,45);assert.equal(coreCount,499);assert.equal(obligations.size,485);console.log('PASS all 54: 45 inventory-covered and all 499 clauses (485 up to isomorphism) have a certified impossible endpoint. 42 endpoint certificates. All 911 double-key boards removed in 412 physical orbits.');
}