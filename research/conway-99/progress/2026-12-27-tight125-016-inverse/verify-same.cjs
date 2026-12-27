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
function same(A){
const E=nmasks(A),forb=I.map((i)=>I.reduce((s,j)=>s+((i!==j&&pc(E[i]&E[j])>=2-(E[i]>>j&1))<<j),0));
const feasible=m=>I.every(i=>!((m>>i&1)&&(m&forb[i]))&&pc(m&E[i])<=2-(m>>i&1));
const on=m=>ls(m).every(i=>!(m&E[i]));
const ds=[];for(let w=0;w<7;w++){if(E[w]&127)continue;let N=E[w],H=nm^N,P=127^(1<<w),t=[0,0,0,0,0],obs=[],NL=I.map(i=>2-(E[w]>>i&1)-pc(E[i]&N));let PS=new Set;for(let h of combos(H,4))for(let n=0;n<3;n++)for(let m of combos(N,n))for(let s of combos(P,2+n)){let v=h|m|s;if(feasible(v))PS.add(v);}
for(let hf of combos(H,5)){let hg=H^hf,hp=(1<<w)|hf,gp=(1<<w)|hg;if(!on(hf)||!on(hg))continue;
for(let pf of combos(P,4)){let pg=P^pf;if(!on(pf)||!on(pg))continue;t[0]++;
const ef=I.filter(i=>!((hp|pf)>>i&1)),eg=I.filter(i=>!((gp|pg)>>i&1)),fht=I.map(i=>pc(E[i]&hp)),ght=I.map(i=>pc(E[i]&gp));
if(!ls(pg).every(i=>ght[i]==4)||!ls(pf).every(i=>fht[i]>=2&&fht[i]<=4))continue;
if(eg.some(i=>ght[i]>2)||!on(eg.reduce((m,i)=>m+((ght[i]==2)<<i),0))||ef.some(i=>fht[i]>2)||!on(ef.reduce((m,i)=>m+((fht[i]==2)<<i),0)))continue;t[1]++;
let out=[];for(let h of combos(hg,4))for(let n=0;n<3;n++)for(let m of combos(N,n))for(let s of combos(pf,n+2)){let x=h|m|s;if(PS.has(x))out.push(x);}
const lp=ls(pf),mp=ls(pg);const base=I.map(i=>pc(E[i]&hp)-pc(E[i]&pf)+4*((hp>>i&1)-(pf>>i&1)));
for(let j=0;j<out.length;j++)for(let k=0;k<j;k++){let p=out[k],q=out[j];if(pc(p&q)>2||ls(p&q).some(i=>ls(p&q).some(j=>i<j&&pc(E[i]&E[j])+2>2-(E[i]>>j&1))))continue;if(lp.some(i=>fht[i]+(p>>i&1)+(q>>i&1)!==4))continue;
let fh=ef.map(i=>fht[i]+(p>>i&1)+(q>>i&1));if(fh.some(h=>h>2)||!on(ef.reduce((m,i,j)=>m+((fh[j]===2)<<i),0)))continue;t[2]++;
let fs=ls(hp).map(i=>lp.reduce((s,j,k)=>s+((E[i]>>j&1)<<k),0)).concat([p,q].map(v=>lp.reduce((s,j,k)=>s+((v>>j&1)<<k),0))),gs=ls(gp).map(i=>mp.reduce((s,j,k)=>s+((E[i]>>j&1)<<k),0)+4*(p>>i&1)+8*(q>>i&1));if(!R.has(fs.sort((a,b)=>a-b).join(','))||!R.has(gs.sort((a,b)=>a-b).join(',')))continue;t[3]++;
if(I.some(i=>i!==w&&(base[i]+(p>>i&1)+(q>>i&1)<0||base[i]+(p>>i&1)+(q>>i&1)>NL[i])))continue;t[4]++;obs.push([w,hf,pf,p,q]);}
}}ds.push([w,t,obs]);}return ds;}
let tot=[0,0,0,0,0],n=0,z=[];for(let id=0;id<371;id++){for(let [w,t,obs] of same(bs[id][4])){n++;for(let i=0;i<5;i++)tot[i]+=t[i];for(let r of obs)z.push([id,...r]);}}assert.equal(n,1275);assert.deepEqual(tot,[3986816,2863,0,0,0]);assert.equal(z.length,0);console.log('PASS: 371 actual tight boards / 1275 roots; same-shore K1',tot.join(' -> '));