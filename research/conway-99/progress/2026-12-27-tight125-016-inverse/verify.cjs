#!/usr/bin/env node
'use strict';
// Uses one pinned earlier physical support census. No optimizer or external packages.
const fs=require('node:fs'), crypto=require('node:crypto'), Path=require('node:path'), assert=require('node:assert/strict');
const prior=process.argv[2]||Path.join(__dirname,'../2026-12-27-all-tight125-no-common-key-fano/verify.cjs');
const bytes=fs.readFileSync(prior), sha=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');assert.equal(sha,'36d9fc1fe4f2713bf93c458bb91b203c7ccee127');
const code=bytes.toString('utf8'),k=code.indexOf('function Ds(board)');assert(k>0);
const bs=new Function('require','console','process',code.slice(0,k)+';return base')(require,{log:()=>{}},{argv:[]});assert.equal(bs.length,371);
const pc=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return(((x+(x>>>4))&0xf0f0f0f)*0x1010101)>>>24},I=Array.from({length:25},(_,i)=>i),nm=(1<<25)-128,ls=m=>I.filter(i=>m>>i&1),nmasks=(A)=>A.map(r=>r.reduce((s,v,i)=>s+(v<<i),0));
function combos(m,k){let out=[];function s(m,k,t){if(!k){out.push(t);return;}for(;m;m&=m-1)s(m&(m-1),k-1,t|(m&-m));}s(m,k,0);return out;}
const perms=xs=>xs.length?xs.flatMap((x,i)=>perms(xs.filter((_,j)=>j!=i)).map(p=>[x,...p])):[[]];
const C=[53,77,83,106,154,166,169,212],pr=perms([0,1,2,3]),R=new Set;
for(let a of [C,Array.from({length:8},(_,j)=>C.reduce((s,m,i)=>s+(m>>j&1)*(1<<i),0))])for(let w=0;w<8;w++){let s=Array.from({length:8},(_,i)=>i).filter(i=>!(a[w]>>i&1));for(let pp of pr)R.add(a.map(x=>pp.reduce((v,t,i)=>v+((x>>s[t]&1)<<i),0)).sort((a,b)=>a-b).join(','));}
function scan(A){let edges=nmasks(A),forb=edges.map((e,i)=>I.reduce((s,j)=>s+((j!=i&&pc(e&edges[j])>=2-(e>>j&1))<<j),0));
function ok(m){for(let i of I)if(((m>>i&1)&&((forb[i]&m)||pc(edges[i]&m)>1))||(!(m>>i&1)&&pc(edges[i]&m)>2))return false;return true}
function cb(n,o){if(pc(n&o)>2)return false;let q=n&o;for(let a of ls(q))for(let b of ls(q))if(a<b&&pc(edges[a]&edges[b])+2>2-(edges[a]>>b&1))return false;return true}
let re=[];
for(let w=0;w<7;w++){if(edges[w]&127)continue;let N6=edges[w],H=nm^N6,ots=127^(1<<w),ys=[];if(pc(H)!==12)throw new Error('bad wing');let cuts=[0,0,0,0,0],pay=0;
let outP=[];for(let h of combos(H,4))for(let n of [0,1])for(let sn of combos(N6,n))for(let po of combos(ots,2+n)){let m=h|sn|po;if(ok(m))outP.push(m);}
const tc=(ha,pf,pg,ps)=>{let ans=[],fl=ls(pf),hl=[w,...ls(ha)];for(let p of ps){if((p&ha)||(p&pg))continue;let rows=hl.map(i=>fl.reduce((s,j,k)=>s+((edges[i]>>j&1)<<k),0)),extra=fl.reduce((s,j,k)=>s+((p>>j&1)<<k),0);ans.push([p,rows,extra]);}return ans;};
let bi=s=>ls(s).every(i=>!(edges[i]&s));let NN=I.map(i=>2-(edges[w]>>i&1)-pc(edges[i]&N6));for(let ha of combos(H,6)){let hb=H^ha;if(ha>hb||!bi(ha)||!bi(hb))continue;for(let pf of combos(ots,3)){let pg=ots^pf;if(!bi(pf)||!bi(pg))continue;cuts[0]++;let fp=1<<w|ha,ff=tc(ha,pf,pg,outP),gg=tc(hb,pg,pf,outP);if(!ff.length||!gg.length)continue;cuts[1]++;
let base=I.map(i=>pc(edges[i]&fp)-pc(edges[i]&pf)+4*((fp>>i&1)-(pf>>i&1)));
for(let [p,rr,a] of ff)for(let [q,ss,b] of gg){if(p===q||!cb(p,q))continue;let fa=[w,...ls(ha)].map((i,k)=>rr[k]+8*(q>>i&1)).concat(a),ga=[w,...ls(hb)].map((i,k)=>ss[k]+8*(p>>i&1)).concat(b);if(!R.has(fa.sort((a,b)=>a-b).join(','))||!R.has(ga.sort((a,b)=>a-b).join(',')))continue;cuts[2]++;let u=I.map((i)=>base[i]+(p>>i&1)-(q>>i&1));if(I.some(i=>i!==w&&(u[i]<0||u[i]>NN[i])))continue;cuts[3]++;let bad=[];
for(let [hf,nf,positive] of [[ha,pf,p],[hb,pg,q]]){let pos=(1<<w)|hf,ext=I.filter(i=>!((pos|nf)>>i&1)),height=i=>pc(edges[i]&pos)+(positive>>i&1);if(ext.some(i=>height(i)>2))bad.push('height>2');let hi=ext.filter(i=>height(i)===2);for(let i of hi)for(let j of hi)if(i<j&&A[i][j])bad.push([i,j]);}
ys.push([w,ha,pf,p,q,bad]);if(bad.length)continue;cuts[4]++;pay++;}
}}
re.push([w,pay,cuts,ys]);}return re;}
let totals=[0,0,0,0,0],roots=0,left=[];
for(let id=0;id<bs.length;id++)for(let [w,pay,c,boards] of scan(bs[id][4])){roots++;for(let i=0;i<5;i++)totals[i]+=c[i];for(let [w,ha,pf,p,q,bad] of boards)left.push([id,w,ha,pf,p,q,bad]);}
assert.equal(roots,1275);assert.deepEqual(totals,[4011840,265558,144,8,0]);assert.deepEqual(left.map(z=>z[0]),[364,364,366,366,370,370,370,370]);assert(left.every(z=>z[6].some(Array.isArray)));
console.log('PASS: 371 tight boards /',roots,'isolated positive roots;',totals.join(' -> '));console.log('final eight',JSON.stringify(left));
