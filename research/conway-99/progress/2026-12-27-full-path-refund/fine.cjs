#!/usr/bin/env node
const DATA=JSON.parse(require('node:zlib').gunzipSync(Buffer.from(require('node:fs').readFileSync(require('node:path').join(__dirname,'roster.b64'),'utf8'),'base64')));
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
const doSource=new Function('targets','sid','board','priorSources',body),paid=new Set([353,355,356,358,360,362,363,365]),ids=DATA.id,T=new Set(DATA.U);
const locals=sRefund.slice(aa,b)+sRefund.slice(sRefund.indexOf('function station('),sRefund.indexOf('function yout('))+sRefund.slice(sRefund.indexOf('function combSession('),d);
const [getComp,payScore,zeroRows]=new Function(locals+';return [combSession,payScore,zeroRows]')();
if(!wt.isMainThread)wt.parentPort.on('message',i=>wt.parentPort.postMessage([i,doSource(T,i,base[i],paid)]));
else restMain().catch(e=>{console.error(e);process.exitCode=1});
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
function parseK(k){let [ed,x]=k.split('|'),A=Array.from({length:25},()=>Array(25).fill(0));let n=0,c=7;for(let i=0;i<7;i++)for(let j=0;j<i;j++)A[i][j]=A[j][i]=+ed[n++];for(let gr of x.split(':')){let [kind,...ms]=gr.split('.');kind=+kind;let st=c;for(let s of ms){let mask=parseInt(s,16);for(let i=0;i<7;i++)A[c][i]=A[i][c]=mask>>i&1;c++;}if(kind>1){A[st][st+1]=A[st+1][st]=1;if(kind===3)A[st][st+2]=A[st+2][st]=1;}}if(c!==25||n!==21)throw Error('broken');let pay={};for(let i=0;i<7;i++)for(let j=0;j<i;j++){if(A[i][j])continue;let cn=[];for(let m=7;m<25;m++)if(A[i][m]&&A[j][m])cn.push(m);if(cn.length!==2||!cn.some(m=>!A[m].slice(7).includes(1)))continue;let k=0;for(const m of cn)for(let t=7;t<25;t++)if(A[m][t]&&(A[t][i]||A[t][j]))k++;pay[(1<<i)|(1<<j)]=k;}return {A,pay};}function oneC(A){let nbr=i=>A[i].slice(7).reduce((s,x)=>s+x,0),edges=[];for(let u=7;u<25;u++)for(let v=7;v<u;v++)if(A[u][v]&&nbr(u)===1&&nbr(v)===1){let ps=Array.from({length:7},(_,i)=>i),cap=ps.filter(p=>A[p][u]&&A[p][v]),blind=ps.filter(p=>!A[p][u]&&!A[p][v]);if(cap.length===1&&blind.length===2&&!A[blind[0]][blind[1]])edges.push([u,v,cap[0],...blind]);}return edges;}function finish(em,getComp,zeroRows,autos,canon,fromPat,trim,receipts){
 const assert=require('node:assert/strict'),pc=x=>x.toString(2).replaceAll('0','').length;
 const book=DATA,proof=new Map,full=new Set,named=new Map(),nKey=new Set(book.K),nQuota=new Set(book.N),nU=new Set(book.U),sold=new Set;
 function enroll(rr,anchors,base,kind){for(let [i,r]of rr.entries()){let k=anchors[r[0]-base];assert(em.has(k));let cl=em.get(k);for(let j=0;j<32;j++)for(let t=0;t<32;t++){assert((r[7][j]>>>t&1)===(r[7][t]>>>j&1));if(j<25&&t<25)assert.equal((r[7][j]>>>t&1),cl.board[j][t]);}const au=CA.get(k)||autos(cl.board);CA.set(k,au);let s=canon(r,au);assert(!proof.has(s));proof.set(s,[kind,i]);receipts.check(kind,i,r,cl.board,zeroRows);}}
 const CA=new Map;enroll(book.path,book.anchors,2000,'path');enroll(book.net,book.extra,3000,'net');let cnt=0,total=0,used=new Set,usedNet=new Set,netClauses=0;
 assert.deepEqual([...em.keys()].sort(),book.U);for(let[k,cl]of em){const co=getComp(cl.board),au=CA.get(k)||autos(cl.board);CA.set(k,au);if(nKey.has(k)){let ans=trim(k,cl,cl.b-5,co);if(ans.cores.length){cnt++;let j=book.anchors.indexOf(k);assert(j>=0);for(const sel of ans.cores){assert.equal(sel.length,1);let s=canon(fromPat(2000+j,cl.board,ans.gs[sel[0]].g),au);assert.equal(proof.get(s)?.[0],'path');used.add(s);total++;}}}
 if(nQuota.has(k)){const {A,pay}=parseK(k),c=oneC(A).length,ki=Object.keys(pay).map(Number),gg=[],pm=[],states=[...cl.st.values()];for(let [st,q]of states.entries())for(const z of q.patterns.values()){gg.push([st,q.dm,z]);pm.push(q.w.reduce((s,v)=>s|1<<ki.indexOf(v),0));}
 let n=gg.length,memo=new Map;function together(i,j){if(gg[i][1]===gg[j][1])return false;let key=i*n+j;if(!memo.has(key))memo.set(key,co(gg[i][2],gg[j][2]));return memo.get(key);}
 function walk(j,m,sel){if(pc(m)>cl.b-5)return;let net=ki.reduce((s,v,t)=>s+((m>>t)&1?0:2-pay[v]),0);
 if(net+c<6){let sid=book.extra.indexOf(k);assert(sid>=0);assert(sel.some(i=>{let ss=canon(fromPat(3000+sid,cl.board,gg[i][2]),au);if(proof.get(ss)?.[0]==='net'){usedNet.add(ss);return true;}return false;}));netClauses++;return;}
 for(let i=j;i<n;i++)if(pm[i]&~m&&sel.every(t=>together(i,t)))walk(i+1,m|pm[i],sel.concat(i));}walk(0,0,[]);
 }}
 assert.equal(cnt,9);assert.equal(total,487);assert.equal(used.size,160);assert.equal(usedNet.size,7);
 console.log('PASS all 487 worst deletions in 160 exact-isomorphism orbits; all remaining clean net failures covered,',netClauses,'clauses, 7 price orbits.');
}
async function restMain(){const dat={},n=Number(process.argv[3]||1);assert(Number.isInteger(n)&&n>=1&&n<=32);
 if(n===1)for(const i of ids){dat[i]=doSource(T,i,base[i],paid);console.log('fine source',i);}
 else{let hi=0;await Promise.all(Array.from({length:Math.min(n,ids.length)},()=>new Promise((resolve,reject)=>{let w=new wt.Worker(__filename,{workerData:base,argv:process.argv.slice(2)});w.on('error',reject);function next(){if(hi>=ids.length){w.terminate().then(resolve,reject);return;}w.postMessage(ids[hi++]);}w.on('message',([i,v])=>{dat[i]=v;console.log('fine source',i);next();});next();})));}
 const em=emMerge(ids,dat);finish(em,getComp,zeroRows,autom25,canon32,fromPat,trim,require('./receipts.cjs'));
}