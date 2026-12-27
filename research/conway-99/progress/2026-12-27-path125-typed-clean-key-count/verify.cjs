#!/usr/bin/env node
'use strict';
// Zhang, Yongxian. Exhaust necessary dirty-block cores of a genuine 125 with a negative path.
const assert=require('node:assert/strict');
function pathCensus(a,h,limit=99){
const pc=x=>x.toString(2).replaceAll('0','').length,cm=15;
const masks=Array.from({length:128},(_,i)=>i),tr=masks.filter(x=>pc(x)==3),pairs=masks.filter(x=>pc(x)==2), pp=masks.map(x=>pairs.map((b,i)=>(x&b)==b?i:-1).filter(i=>i>=0)),oN={};
let visit=0,types=0,hist={},can={};
function paths(cm){let trc=tr.filter(q=>pc(cm&q)<=1),rs=[];for(let i=0;i<trc.length;i++)for(let j=0;j<i;j++)if(pc(trc[i]&trc[j])<=1)rs.push([trc[i],trc[j]]);return rs};
const L0=[49,82]; // 1+16+32,2+16+64 share X site16
const c2s=h==1?[0]:masks.filter(x=>pc(x)==4&&x!=cm&&pc(x&cm)<=2);
const slots=3+a-2*h;
for(let c2 of c2s)for(let L1 of c2?paths(c2):[[]]){
 const T=[cm,...L0,...(c2?[c2,...L1]:[])];if(new Set(T).size<T.length)continue;let bad=false;
 for(let i=0;i<T.length;i++)for(let j=0;j<i;j++)if(pc(T[i]&T[j])>2)bad=true;if(bad)continue;
 let ds=Array(21).fill(0),O=0;for(let t of T)for(let p of pp[t])ds[p]++;if(Math.max(...ds)>2)continue;O=ds.filter(x=>x===1).length;
 const H=tr.filter(x=>!T.includes(x)&&T.every(y=>pc(x&y)<=2));
 function rec(at,k,sel,O){if(k){for(let i=at;i<=H.length-k;i++){let x=H[i],L=pp[x];if(L.some(p=>ds[p]>=2))continue;let delta=0;for(let p of L){delta+=ds[p]? -1:1;ds[p]++;}rec(i+1,k-1,sel.concat(x),O+delta);for(let p of L)ds[p]--;}return}
  visit++; if(O>limit)return;
  function mate(V){if(!V.length)return true;return V.slice(1).some((x,i)=>pc(V[0]&x)<=1&&mate(V.slice(1).filter((_,j)=>j!=i)))}if(!mate(sel))return;types++;hist[O]=(hist[O]||0)+1;if(!can[O])can[O]=[...T,...sel];
 }rec(0,2*slots,[],O);
}return [a,h,visit,types,hist,can];}
assert.equal(49,1+16+32);assert.equal(82,2+16+64);
const expect={
 '0,1':[352,262,{8:5,10:68,12:111,14:68,16:10},5],
 '1,1':[8293,8117,{6:225,8:1438,10:2983,12:2555,14:840,16:74,18:2},5],
 '2,1':[17742,17742,{2:46,4:482,6:3328,8:7636,10:5235,12:1015},4],
 '1,2':[293,293,{10:38,12:136,14:101,16:18},8],
 '2,2':[13780,11522,{4:78,6:834,8:3982,10:5412,12:1216},6]
};
for (let [a,h] of [[0,1],[1,1],[2,1],[1,2],[2,2]]){
 const out=pathCensus(a,h),e=expect[[a,h]],Omin=Math.min(...Object.keys(out[4]).map(Number));
 assert.deepEqual(out.slice(2,5),e.slice(0,3));
 assert.equal(a+h+Omin/2,e[3]);console.log('PASS a,h',a,h,'core sets',out[2],out[3],'minimum odd pairs',Omin,'B>=',e[3]);
}