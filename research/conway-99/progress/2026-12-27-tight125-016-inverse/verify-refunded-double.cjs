#!/usr/bin/env node
'use strict';
const fs=require('node:fs'),P=require('node:path'),C=require('node:crypto'),assert=require('node:assert/strict');
const dir=process.argv[2]||P.resolve(__dirname,'..'),prior=P.join(dir,'2026-12-27-all-tight125-no-common-key-fano/verify.cjs'),p1d=P.join(dir,'2026-12-27-all-tight125-fano-refund'),p1f=P.join(p1d,'pass1.cjs');
function pinned(f,s){const b=fs.readFileSync(f);assert.equal(C.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex'),s);return b.toString('utf8').replace(/^#![^\n]*\n/,'');}
const p1=pinned(p1f,'ae40d2439b89bb771cdb07279619547768ca72a9'),v2=pinned(P.join(__dirname,'verify-double.cjs'),'e5340f25932cbd0a02ee2f3fb6d9fa7a4e8fb29d');
const scan=new Function('require','__dirname','process',v2.slice(0,v2.indexOf('let total=[0,0,0,0,0]'))+';return scan2;')(require,__dirname,{argv:['node','verify-double',prior]});
function parseK(k){let[ed,x]=k.split('|'),A=Array.from({length:25},()=>Array(25).fill(0)),n=0,c=7;for(let i=0;i<7;i++)for(let j=0;j<i;j++)A[i][j]=A[j][i]=+ed[n++];for(let gr of x.split(':')){let [kind,...ms]=gr.split('.');kind=+kind;let st=c;for(let s of ms){let mask=parseInt(s,16);for(let i=0;i<7;i++)A[c][i]=A[i][c]=mask>>i&1;c++;}if(kind>1){A[st][st+1]=A[st+1][st]=1;if(kind===3)A[st][st+2]=A[st+2][st]=1;}}if(c!==25||n!==21)throw Error('bad');return A;}

function check(rec,price){
 assert.equal(rec.size,18672);let n=0,a=[0,0,0],h={},roots=0,st=[0,0,0,0,0];
 for(const [key,r] of rec){if(r.h!==0||r.b<=2)continue;const q=price(r);if(r.b-q>2)continue;
 n++;a[r.a]++;const t=[r.a,r.b,q];h[t]=(h[t]||0)+1;if(!r.a)continue;assert.equal(r.a,1);assert.equal(r.b,3);assert.equal(q,1);for(let[w,t,stage,rm]of scan(parseK(key))){roots++;stage.forEach((v,j)=>st[j]+=v);assert.equal(rm.length,0);}}
 assert.equal(n,507);assert.deepEqual(a,[499,8,0]);assert.deepEqual(st,[19200,216,31651,422,0]);console.log('PASS regenerated 18672 actual-receiver types; 507 threshold cases:',a.join('/'),'by positive edge count; tested',roots,'eligible directed positive edges; complete K2 stages',st.join(' -> '));}
const z=p1.indexOf("const fixture=JSON.parse(fs.readFileSync(path.join(__dirname,'targets.json')");assert(z>0);
new Function('require','__dirname','__filename','process','check',p1.slice(0,z)+'check(rec,price); }')(require,p1d,p1f,{argv:['node','pass1',dir,'1']},check);
