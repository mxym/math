#!/usr/bin/env node
'use strict';
// Usage: node verify-net.cjs PATH-TO-371-REFUND-DIR PATH-TO-PROGRESS 4
// Or inject net.cjs's module directly at the base pass1's assertion on owners.size.
// No cached search data or extra numerical solver is used.
const path=require('node:path'), fs=require('node:fs'),{createRequire}=require('node:module');
const workers=require('node:worker_threads'), A=process.env.NET125_BASE||(process.argv[2]&&path.resolve(process.argv[2]));
if(!A)throw Error('give the verified full-371 refund folder as argument 1');
const P=process.env.NET125_PROGRESS||(process.argv[3]&&path.resolve(process.argv[3]))||path.resolve(A,'..'),N=Number(process.env.NET125_WORKERS||process.argv[4]||1);
process.env.NET125_BASE=A;process.env.NET125_PROGRESS=P;process.env.NET125_WORKERS=String(N);
const R=createRequire(path.join(A,'pass1.cjs')),J=require('./net.cjs');
const raw=f=>fs.readFileSync(path.join(A,f),'utf8').replace(/^#![^\n]*\n/,'');
const rep=(s,a,b)=>{if(s.split(a).length!==2)throw Error('missing or duplicate source splice '+a);return s.replace(a,b);};
function rarePass(base){let s=raw('pass2.cjs');let a=s.indexOf('const base=wt.isMainThread?'),b=s.indexOf('function splice(',a);
 s=s.slice(0,a)+'const base=baseData;\n'+s.slice(b);
 s=rep(s,"ids=[353,355,356,358,360,362,363,365,354,357,359,361,364,366,367,368,369,370],T=new Set(JSON.parse(fs.readFileSync(path.join(__dirname,'targets.json'),'utf8')))","ids=[355,366],T=new Set([rare])");
 let k=s.indexOf('if(!wt.isMainThread)'),k1=s.indexOf('function autom25(',k);s=s.slice(0,k)+s.slice(k1);s=s.slice(0,s.indexOf('async function main()'));
 s+=`const ds={};for(const i of ids)ds[i]=doSource(T,i,base[i],paid);
 const merged=emMerge(ids,ds);assert.equal(merged.size,1);const cl=merged.get(rare);assert.equal(cl.b,6);assert.equal(cl.pays,2);assert.equal(cl.aa,0);assert.equal(cl.hh,0);
 const cores=trim(rare,cl,3,getComp(cl.board));assert.equal(cores.n,30);assert.equal(cores.cores.length,0);console.log('PASS last one-bank model: thirty full Fano diagrams permit no four deletions.');`;
 new Function('require','__dirname','__filename','process','baseData','rare',s)(R,A,__filename,process,base,J.rare);
}
let src=raw('pass1.cjs');src=rep(src,'assert.equal(owners.size,sel.length);','assert.equal(owners.size,sel.length); J.coarse(rec); rarePass(base);');
process.argv=[process.argv[0],__filename,P,String(N)];
new Function('require','__dirname','__filename','process','J','rarePass',src)(R,A,__filename,process,J,rarePass);
