#!/usr/bin/env node
'use strict';
// Zhang, Yongxian. Exhaust necessary dirty-block cores of a genuine 125 with a negative path.
const assert=require('node:assert/strict');
function pathCensus(a,h,limit=99){
const pc=x=>x.toString(2).replaceAll('0','').length,cm=15;
const masks=Array.from({length:128},(_,i)=>i),tr=masks.filter(x=>pc(x)==3),pairs=masks.filter(x=>pc(x)==2), pp=masks.map(x=>pairs.map((b,i)=>(x&b)==b?i:-1).filter(i=>i>=0)),oN={};
let visit=0,types=0,hist={},can={},deb=[999,999,999],neq=[0,0,0],boards=0,hd={};

 const PC=x=>{let v=0;while(x){x&=x-1;v++}return v}
 let nx=0,feas=0,LB=99,stock={},FZ={}; const cut=({ '0,1':7,'1,1':7,'2,1':6,'1,2':9,'2,2':8})[[a,h]];
 let ALLP=[];function pmatch(at,M,used){if(M.length==a){ALLP.push(M);return}for(let j=at;j<21;j++)if(!(pairs[j]&used))pmatch(j+1,M.concat(j),used|pairs[j])}pmatch(0,[],0);
 const ps=pairs.map(b=>masks.filter(i=>i<7&&(b>>i&1)));function cg(deg,scores,allowed,Bmax,visit){
  let chosen=[];function rec(i,pen){
   if(pen>cut)return;
   while(i<7&&!deg[i])i++;if(i==7){visit(chosen,pen);return}
   if(deg[i]<0)return;
   const opts=[];for(let j=0;j<21;j++)if(allowed[j]&&ps[j][0]==i&&deg[ps[j][1]]>0)opts.push(j);
   if(opts.length<deg[i])return;
   function ch(k,left,p){if(p>cut||opts.length-k<left)return;
    if(!left){let temp=deg[i];deg[i]=0;rec(i+1,p);deg[i]=temp;return}
    for(let k1=k;k1<=opts.length-left;k1++){let j=opts[k1],v=ps[j][1];if(!deg[v])continue;deg[v]--;chosen.push(j);ch(k1+1,left-1,p+2-scores[j]);chosen.pop();deg[v]++}
   }ch(0,deg[i],pen);
  }rec(0,0);
 }
 function walk(dblock,et,wt,O,ds,Pbase){
   const B0=a+h+O/2, c1=wt.filter(x=>x>=1).length,c2=wt.filter(x=>x>=2).length;
   function mincost(b){return 2*b-Math.min(b,c1)-Math.min(b,c2)}
   if(mincost(B0)>cut)return;
   let order=Array(7).fill(0),t=Array(7).fill(0);
   for(let i=0;i<7;i++){
    let q=dblock.filter(x=>PC(x)==4&&(x>>i&1)).length,od=pairs.filter((b,j)=>(b>>i&1)&&ds[j]==1).length;
    if((od+q)%2)throw 'degree parity';order[i]=(od+q)/2;t[i]=dblock.filter(z=>z>>i&1).length;
   }
   const bmask=(j)=>1<<j;for(let pe of ALLP){if(pe.some(j=>ds[j]>1))continue;
     const poss=wt.map((v,j)=>pe.includes(j)?0:v).sort((u,v)=>v-u);
     function kmin(b){return 2*b-poss.slice(0,b).reduce((s,k)=>s+k,0)}
     if(kmin(B0)>cut)continue;
     let pos=Array(7).fill(0),deg=order.slice(),d0=ds.map((d,j)=>d==0&&!pe.includes(j)?j:-1).filter(j=>j>=0),allowed=ds.map((d,j)=>d<=1&&!pe.includes(j));
     for(let j of pe){let [i,k]=ps[j];deg[i]++;deg[k]++;pos[i]++;pos[k]++}
     const left=pos.map((d,i)=>6+d-t[i]);if(left.some(x=>x<0))continue;
     function chooseZ(z,at){let b=B0+z.length;if(kmin(b)>cut)return;
        let witness=false;
        cg(deg,wt,allowed,b,(B,cost)=>{
         nx++;let ns=dblock.slice();for(let j=0;j<21;j++){
          if(pe.includes(j)){if(!ds[j])ns.push(pairs[j]);continue}
          if(ds[j]==0&&!z.includes(j))ns.push(pairs[j]);if(B.includes(j))ns.push(pairs[j]);
         }
         if(ns.length!=18)throw 'bad neg count';let A=Array(25).fill(0);function eg(i,j){A[i]|=1<<j;A[j]|=1<<i}
         for(let j of pe)eg(...ps[j]);for(let k=0;k<18;k++)for(let i=0;i<7;i++)if(ns[k]>>i&1)eg(i,7+k);
         for(let[i,j]of et)eg(i+7,j+7);
         let ok=true;for(let i=0;i<25&&ok;i++)for(let j=0;j<i&&ok;j++)if(PC(A[i]&A[j])>2-((A[i]>>j)&1))ok=false;
         if(!ok)return;feas++;LB=Math.min(LB,cost);stock[cost]=(stock[cost]||0)+1;let ak=[cost,b,B.map(j=>wt[j]).sort().join('')].join('/');FZ[ak]=(FZ[ak]||0)+1;
        })
        if(kmin(b+1)>cut)return;for(let i=at;i<d0.length;i++){let j=d0[i],[p,q]=ps[j];allowed[j]=false;deg[p]++;deg[q]++;z.push(j);chooseZ(z,i+1);z.pop();deg[p]--;deg[q]--;allowed[j]=true}
     }chooseZ([],0)
   }
 }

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
 let dsall=[...T,...sel],baseEdges=(h==1?[[0,1],[0,2]]:[[0,1],[0,2],[3,4],[3,5]]),Bmin=a+h+O/2;
 function price(edges){
   boards++;let wt=Array(21).fill(0);
   for(let [i,j]of edges){let z=dsall[i]&dsall[j];if(!z)continue;if(pc(z)!=1)throw 'bad active edge';for(let b of [i,j])for(let k of pp[dsall[b]])if(ds[k]==1&&(pairs[k]&z))wt[k]++}
   if(Math.max(...wt)>2)throw 'too large';
   walk(dsall,edges,wt,O,ds,Bmin);let c1=wt.filter(v=>v==1).length,c2=wt.filter(v=>v==2).length;c1+=c2;const p=(B)=>Math.min(B,c1)+Math.min(B,c2);
   let b0=Bmin,vals=[b0-p(b0),2*b0-p(b0),3*b0-2*p(b0)]; // slope1 bound valid if all c2 already allocated, as c2<=h<=Bmin
   for(let i=0;i<3;i++){if(vals[i]<deb[i]){deb[i]=vals[i];neq[i]=0}if(vals[i]==deb[i])neq[i]++}
   let k0=vals.join(',');hd[k0]=(hd[k0]||0)+1;
 }
 function pair(V,eds){if(!V.length){price(eds);return}for(let i=1;i<V.length;i++)if(pc(dsall[V[0]]&dsall[V[i]])<=1)pair(V.slice(1).filter(x=>x!=V[i]),eds.concat([[V[0],V[i]]]))}
 pair(sel.map((_,i)=>T.length+i),baseEdges);
 }rec(0,2*slots,[],O);
}return [a,h,visit,types,hist,can,deb,neq,boards,hd,{cut,nx,feas,LB,stock,FZ}];}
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
 assert.deepEqual(out.slice(2,5),e.slice(0,3));const expected={'0,1':[1319,1319,6],'1,1':[19860,16472,5],'2,1':[688,364,5],'1,2':[664,552,8],'2,2':[72,32,6]}[[a,h]];
 assert.deepEqual([out[10].nx,out[10].feas,out[10].LB],expected);
 console.log('path',a,h,'25-site candidates, survivors, least net 2B-rho:',expected);
 assert.equal(a+h+Omin/2,e[3]);console.log('PASS a,h',a,h,'core sets',out[2],out[3],'minimum odd pairs',Omin,'B>=',e[3]);
}