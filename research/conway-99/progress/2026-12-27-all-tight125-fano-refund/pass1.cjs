#!/usr/bin/env node
'use strict';
// Regenerate the 371 tight boards and measure actual labeled receiver-key inventories.
// Pinned prior enumerators supply the old-board census, original Schur tests and canonicalization.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const root=process.argv[2]||path.resolve(__dirname,'..');
const get=(f,w)=>{const b=fs.readFileSync(path.join(root,f));const h=crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');assert.equal(h,w);return b.toString('utf8')};
const s371=get('2026-12-27-all-tight125-no-common-key-fano/verify.cjs','36d9fc1fe4f2713bf93c458bb91b203c7ccee127'),sOld=get('2026-12-27-tight125-paying-fano-receiver/verify.cjs','af69a2de4055b4ce65e8856a0ac84d78f8e136eb');
const wt=require('node:worker_threads');
const base=wt.isMainThread?new Function('require','console','process',s371.slice(0,s371.indexOf('function Ds(board)'))+';return base')(require,{log:()=>{}},{argv:[]}):wt.workerData;
assert.equal(base.length,371);
function splice(s,a,b,c){assert.equal(s.split(a).length,2,a);return s.replace(a,b)}
const a=sOld.indexOf('function makeSchur(A)'),b=sOld.indexOf('function Ds(board)'),c=sOld.indexOf('function fpats('),d=sOld.indexOf('const IM=new Map;');
assert(a>0&&a<b&&b<c&&c<d);
let hd=sOld.slice(b,c);
hd=splice(hd,'if(t==2&&(e<1||e>2)||t==3&&(e<3||e>6))continue;','if(t==2&&(e<1||e>2))continue;');
hd=splice(hd,'if(M0.some(j=>pc(pn[j]&am)>1))continue;','if(M0.some(j=>pc(pn[j]&am)>1||pc(nn[j]&dm)>1)||Ao.some(i=>Ao.some(j=>A[i][j])))continue;');
hd=splice(hd,'let cs=K.filter(i=>deg[i]==0)','let cs=K.filter(i=>deg[i]==0&&!Ao.some(j=>A[i][j]))');
hd=splice(hd,'if(t==2&&3*e+cs.length>7)continue;','');
hd=splice(hd,'||t==3&&3*e+c0+K.reduce((s,i)=>s+(deg[i]==0),0)-c0>20','');
// Any failed optional old-board inverse is omitted, never used as a contradiction.
const body=';let IM=new Map,ZC;try{ZC=station(board[4],makeSchur(board[4]));}catch(e){ZC={accept:()=>true};}const h=Ds(board);FanoTiles(board,h);return [...IM].map(([k,v])=>[k,v.aa,v.hh,v.bb,v.pays,[...v.re.values()].map(r=>[r.d,r.a,[...r.w]])]);';
const branch=String.raw`if(root>=0){
 const Cmask=Array.from({length:18},(_,i)=>7+i).reduce((s,j)=>s+(A[root][j]?bit(j):0n),0n);
 const pop=v=>v.toString(2).replaceAll('0','').length;
 const ys=[];for(let i=0;i<32;i++)ys.push(i==root?1:(Cmask&bit(i))?-1:i<25?0:(ne[i]&bit(root))?0:pop(ne[i]&Cmask)-1);
 const I=BigInt(a)|fd,J=BigInt(d<<7)|fa,l=list(I).map(i=>ys[i]),r=list(J).map(i=>ys[i]);
 const q=l.reduce((x,y)=>x+y,0)-r.reduce((x,y)=>x+y,0),inI=Boolean(bit(root)&I),inJ=Boolean(bit(root)&J);
 if(inI){if(t!=3||q!=7||inJ||pop(ne[root]&J&Cmask)!=3||l.filter(x=>x==1).length!=2||r.filter(x=>x==-1).length!=5||l.includes(-1)||r.includes(1))throw Error('unexpected mirror trade');}
 else {if(inJ||q||pop(ne[root]&I)!=1||pop(ne[root]&J)!=1||pop(Cmask&I)||pop(Cmask&J)!=1)throw Error('unexpected separate root');}
 const k=[t,q];sig[k]=(sig[k]||0)+1;}
 inverse(A,ne,P,N,aa,hh,b,pays,fd,fa,Q.filter`;
const hook=x=>splice(x,'inverse(A,ne,P,N,aa,hh,b,pays,fd,fa,Q.filter',branch);
const generic=new Function('board','root','sig',sOld.slice(a,b)+hd+hook(sOld.slice(c,d))+body),old=new Function('board',sOld.slice(a,d)+body);

const OLD=new Set([353,355,356,358,360,362,363,365]);
const rootMap=new Map,signatures={};const R3=new Set;for(const [i,b]of base.entries()){const A=b[4];let n=0;for(let p=0;p<7;p++){let r=0;for(let v=7;v<25;v++)for(let w=v+1;w<25;w++)r+=A[p][v]*A[p][w]*A[v][w];if(r==3){n++;rootMap.set(i,p);}}assert(n<=1);if(n)R3.add(i);}
assert.deepEqual([...R3],[28,29,30,75,76,77,162,163,164,165,166,186,187,188,189,273,274,275,276]);

const mode='all',threads=Number(process.argv[3]||1);
const sel=base.map((_,i)=>i).filter(i=>mode==='all'||mode==='r3'&&R3.has(i)||mode==='r3+pay'&&(R3.has(i)||OLD.has(i))||mode==='positive'&&i<353||mode==='one'&&i===threads);
function work(i){let sig={};return [i,(OLD.has(i)?old:generic)(base[i],rootMap.get(i)??-1,sig),sig];}
if(!wt.isMainThread){wt.parentPort.on('message',i=>{wt.parentPort.postMessage(work(i));});}
else main().catch(e=>{console.error(e);process.exitCode=1;});
async function main(){
 const rec=new Map, owners=new Map;
 function take([i,sets,sg]){
   for(let[k,n]of Object.entries(sg))signatures[k]=(signatures[k]||0)+n;
   for(const [key,a,h,b,p,rows] of sets){let v=rec.get(key);if(!v){v={a,h,b,p,entries:new Map,own:new Set,old:false,fresh:false};rec.set(key,v)}assert.equal(b,v.b);assert.equal(a,v.a);assert.equal(h,v.h);v.own.add(i);if(OLD.has(i))v.old=true;else v.fresh=true;for(const [d,x,w] of rows){let id=d*128+x;if(!v.entries.has(id))v.entries.set(id,{d,x,w:new Set});for(const s of w)v.entries.get(id).w.add(s);}}
   owners.set(i,sets.length);console.log('source',i,'receiver types',sets.length);}
 if(threads<=1||mode==='one'){for(let i of sel)take(work(i));}
 else {assert(Number.isSafeInteger(threads)&&threads>=2&&threads<=32);let queue=sel.slice().sort((a,b)=>Number(a<353)-Number(b<353)||a-b),pos=0;const running=[];
  for(let j=0;j<Math.min(threads,queue.length);j++)running.push(new Promise((resolve,reject)=>{const w=new wt.Worker(__filename,{workerData:base,argv:process.argv.slice(2)});w.on('error',reject);const next=()=>{if(pos>=queue.length){w.terminate().then(resolve,reject);return;}w.postMessage(queue[pos++]);};w.on('message',data=>{try{take(data);next();}catch(e){w.terminate();reject(e);}});next();}));await Promise.all(running);}
 assert.equal(owners.size,sel.length);
 function pc(x){return x.toString(2).replaceAll('0','').length}
 function price(r){const R=[...r.entries.values()];let best=0;
  function go(i,S,B){if(i===R.length){best=Math.max(best,B.size);return}go(i+1,S,B);if(S.every(y=>pc(y.d&R[i].d)<=2&&pc(y.x&R[i].x)<=2))for(let w of R[i].w)go(i+1,S.concat(R[i]),new Set([...B,...w.split('.').map(Number)]))}
  go(0,[],new Set);return best;
 }

 const fixture=JSON.parse(fs.readFileSync(path.join(__dirname,'targets.json'),'utf8'));const seen=new Set,own=new Set,raw=[];let oldCount=0,freshCount=0,both=0;
 const typed=(a,h)=>h==0?2:h==1?(a==2?4:5):h==2?(a==1?8:6):(()=>{throw Error('bad h')})();
 for(const[k,v] of rec){
  if(v.old)oldCount++;if(v.fresh)freshCount++;if(v.old&&v.fresh)both++;
  if(v.b==2){raw.push(k);continue;}
  const q=price(v);
  if((v.fresh&&v.b-q<2)||(v.h>0&&v.b-q<typed(v.a,v.h))){seen.add(k);for(let s of v.own)own.add(s);}
 }
 assert.equal(sel.length,371);assert.equal(rec.size,18672);assert.equal(oldCount,9594);assert.equal(freshCount,11426);assert.equal(both,2348);assert.equal(raw.length,1);
 assert.deepEqual([...seen].sort(),[...fixture].sort());assert.deepEqual([...own].sort((a,b)=>a-b),Array.from({length:18},(_,i)=>353+i));
 console.log('PASS first sweep: 371 sources; 18672 receiver classes; 54 cases for exact 32-site replay. Already published all-tight theorem removes b=2; old-only h=0 uses original 8-source refund.');
}