#!/usr/bin/env node
"use strict";
// Exact marked + isolate replay for e=5, two P3 on each shore, D=10, H=28.
const assert=require("node:assert/strict");
let bases;
const audit={};
(function(report,save){

const comps=[[0,1,2],[3,4,5],[6,7]], own=[6,1,1,48,8,8,128,64], deg=[6,5,5,6,5,5,5,5], wa=[2,1,1,2,1,1,1,1], bs=[4,1,1,4,1,1,2,2], pcs=Array.from({length:256},(_,i)=>i.toString(2).replaceAll("0","").length), wc=Array.from({length:256},(_,i)=>wa.reduce((s,v,j)=>s+v*((i>>j)&1),0));
const ee=[[0,1],[0,2]];
function bl(k,l){
 const cells=k==3?ee:[[0,1]], cells2=l==3?ee:[[0,1]];
 const out=[];
 for(let b=0;b<(1<<(k*l));++b){
  const r=Array.from({length:k},(_,i)=>(b>>(i*l))&((1<<l)-1));
  const cell=[];for(const [a,c] of cells)for(const [x,y] of cells2)cell.push(pcs[r[a]&((1<<x)|(1<<y))]+pcs[r[c]&((1<<x)|(1<<y))]);
  if(Math.max(...cell)>2||cell.filter(x=>x==1).length>2)continue;
  const cols=Array.from({length:l},(_,j)=>r.reduce((s,m,i)=>s+(((m>>j)&1)<<i),0));
  let good=true;
  for(let i=0;i<k&&good;++i)for(let j=i+1;j<k;++j) {
    const ar=k==2||i==0, common=k==3&&i>0?1:0;if(pcs[r[i]&r[j]]+common>2-Number(ar))good=false;
  }
  for(let i=0;i<l&&good;++i)for(let j=i+1;j<l;++j) {
    const ar=l==2||i==0,common=l==3&&i>0?1:0;if(pcs[cols[i]&cols[j]]+common>2-Number(ar))good=false;
  }
  for(let i=0;i<k&&good;++i)for(let j=0;j<l;++j) {
   const A=(i==0?((1<<k)-2):1), B=(j==0?((1<<l)-2):1);
   if(pcs[A&cols[j]]+pcs[B&r[i]]>2-((r[i]>>j)&1))good=false;
  }
  if(good)out.push({r,cols,ac:cell.filter(x=>x>0).length,de:cell.filter(x=>x==1).length});
 }
 return out;
}
const bs0=[[bl(3,3),bl(3,3),bl(3,2)],[bl(3,3),bl(3,3),bl(3,2)],[bl(2,3),bl(2,3),bl(2,2)]];
function swap(i){return i<2?1-i:i;}
function canonAlloc(H){
 let m="";
 for(const a of [false,true])for(const b of [false,true])for(const t of[false,true]){
  let s="";for(let i=0;i<3;++i)for(let j=0;j<3;++j){
   const I=a?swap(i):i,J=b?swap(j):j;s+=String(H[t?3*J+I:3*I+J]);
  }
  if(m===""||s<m)m=s;
 }
 return m;
}
let total=0,S=[];
for(let x=0;x<9;++x)for(let y=x;y<9;++y){
 let alloc=Array(9).fill(0);alloc[x]++;alloc[y]++;
 if(alloc.join("")!==canonAlloc(alloc))continue;
 let cleanP=comps.slice(0,2).map((_,i)=>!alloc.slice(3*i,3*i+3).some(Boolean)),
 cleanN=comps.slice(0,2).map((_,j)=>![alloc[j],alloc[j+3],alloc[j+6]].some(Boolean));
 if(cleanP.every(Boolean)||cleanN.every(Boolean))continue;
 let B=[];
 for(let i=0;i<3;++i)for(let j=0;j<3;++j){
  let O=bs0[i][j].filter(o=>o.de===alloc[3*i+j]);
  if(i<2&&cleanP[i])O=O.filter(z=>j<2?z.ac===3:([3,0,0].every((e,q)=>z.r[q]===e)||z.r[0]===0&&((z.r[1]===3&&z.r[2]===0)||(z.r[1]===0&&z.r[2]===3))));
  if(j<2&&cleanN[j])O=O.filter(z=>i<2?z.ac===3:([3,0,0].every((e,q)=>z.cols[q]===e)||z.cols[0]===0&&((z.cols[1]===3&&z.cols[2]===0)||(z.cols[1]===0&&z.cols[2]===3))));
  if(i<2&&j===2&&cleanP[1-i])O=O.filter(z=>!z.r.includes(3));
  if(j<2&&i===2&&cleanN[1-j])O=O.filter(z=>!z.cols.includes(3));
  if(i===2&&j===2)O=O.filter(z=>!(cleanP.some(Boolean)&&z.r.includes(3))&&!(cleanN.some(Boolean)&&z.cols.includes(3)));
  B.push({i,j,O});
 }
 if(B.some(z=>!z.O.length))continue;
 B.sort((a,b)=>a.O.length-b.O.length);
 let sm=Array(10).fill(0),sn=Array(10).fill(0);for(let k=8;k>=0;--k){sm[k]=sm[k+1]+Math.max(...B[k].O.map(o=>o.ac));sn[k]=sn[k+1]+Math.min(...B[k].O.map(o=>o.ac));}
 let P=Array(8).fill(0),N=Array(8).fill(0),assignedP=Array(3).fill(0),assignedN=Array(3).fill(0);
 let count=Array(11).fill(0), hit=0;
 function solve(d,ac){
   count[d]++;
   if(d===9){
    const u=P.map((m,i)=>bs[i]+wc[m]-5),v=N.map((m,i)=>bs[i]+wc[m]-5),w=[...u,...v.map(t=>-t)];
    let neg=w.indexOf(-2),pos=w.indexOf(2);
    if(w.filter(x=>x===2).length>1||w.filter(x=>x===-2).length>1||w.reduce((z,x)=>z+x*x,0)>28)return;
    function adj(i,j){if(i<8)return j<8?(own[i]>>j)&1:(P[i]>>(j-8))&1;return j>=8?(own[i-8]>>(j-8))&1:(N[i-8]>>j)&1;}
    if(neg>=0&&pos>=0&&!adj(neg,pos))return;
    for(const i of [neg,pos]) if(i>=0) for(let j=0;j<16;++j)if(adj(i,j)&&w[i]*w[j]>0)return;
    hit++;S.push([alloc.join(""),[...P],u,v]);
    return;
   }
   const {i,j,O}=B[d],l=comps[i],r=comps[j];
   for(const o of O){
     const q=ac+o.ac;
     if(q+sm[d+1]<15||q+sn[d+1]>15)continue;
     for(let h=0;h<l.length;h++)P[l[h]]|=o.r[h]<<r[0];
     for(let h=0;h<r.length;h++)N[r[h]]|=o.cols[h]<<l[0];
     assignedP[i]++;assignedN[j]++;
     let ok=true;
     for(const x of l){
      const t=wc[P[x]], p=pcs[P[x]],c=bs[x]+t-5;
      if(p>deg[x]||c>2||(assignedP[i]===3&&c< -2)){ok=false;break;}
      for(let y=0;y<8;++y)if(y!==x&&pcs[P[x]&P[y]]+pcs[own[x]&own[y]]>2-((own[x]>>y)&1)){ok=false;break;}
      if(!ok)break;
     }
     for(const y of r)if(ok){
      const t=wc[N[y]],p=pcs[N[y]],c=bs[y]+t-5;
      if(p>deg[y]||c>2||(assignedN[j]===3&&c< -2)){ok=false;break;}
      for(let x=0;x<8;++x)if(x!==y&&pcs[N[x]&N[y]]+pcs[own[x]&own[y]]>2-((own[x]>>y)&1)){ok=false;break;}
     }
     for(let x=0;x<8&&ok;++x)for(let y=0;y<8;++y)if((l.includes(x)||r.includes(y))&&pcs[own[x]&N[y]]+pcs[P[x]&own[y]]>2-((P[x]>>y)&1)){ok=false;break;}
     if(ok)solve(d+1,q);
     for(let h=0;h<l.length;h++)P[l[h]]^=o.r[h]<<r[0];
     for(let h=0;h<r.length;h++)N[r[h]]^=o.cols[h]<<l[0];
     assignedP[i]--;assignedN[j]--;
   }
 }
 solve(0,0);total+=hit;report([alloc.join(""),count,hit]);
}
save(S);report({total});

})(function(line){console.log(JSON.stringify(line));if(Array.isArray(line))audit[line[0]]=line[2];},data=>{bases=data;});
assert.deepStrictEqual(audit,{"010100000":13056,"000110000":0,"000020000":0,"000010100":0,"000010010":0,"000010001":0,"000001010":0});
(function(){

const data=bases, upairs=[[0,1,2],[3,4,5],[6,7]], own=[6,1,1,48,8,8,128,64], d=[6,5,5,6,5,5,5,5], pc=Array.from({length:256},(_,i)=>i.toString(2).replaceAll("0","").length);
const que=new Map();for (const [alloc,P,u,v] of data) que.set(P.join(","),[alloc,P,u,v]);
const PS=[];
for(const ord of [[0,1],[1,0]])for(let a=0;a<2;++a)for(let b=0;b<2;++b)for(let c=0;c<2;++c){
 const par=(i,j)=>[3*i,3*i+1+j,3*i+2-j];PS.push([...par(ord[0],a),...par(ord[1],b),6+c,7-c]);
}
const pm=PS.map(r=>Array.from({length:256},(_,i)=>r.reduce((s,j,k)=>s+(((i>>j)&1)<<k),0)));
const reps=[];
function transpose(P){return Array.from({length:8},(_,j)=>P.reduce((s,x,i)=>s+(((x>>j)&1)<<i),0))}
while(que.size){
 const e=que.values().next().value;reps.push(e);const p=e[1];
 for(const M of[p,transpose(p)])for(const rowperm of PS)for(const colperm of pm)que.delete(rowperm.map(i=>colperm[M[i]]).join(","));
}
const pairs=[];for(let i=0;i<8;++i)for(let j=i+1;j<8;++j)pairs.push([i,j]);
function side(P,limit=100){
 const N=transpose(P),need=P.map((x,i)=>d[i]-pc[x]);
 const cp=pairs.map(([i,j])=>2-((own[i]>>j)&1)-pc[own[i]&own[j]]-pc[P[i]&P[j]]);
 const C=[];
 for(let b=0;b<256;++b){
  if(pc[b]>4)continue;
  const I=[];for(let i=0;i<8;++i)if((b>>i)&1)I.push(i);
  if(I.some(i=>need[i]===0))continue;
  if(own.some((x,i)=>pc[x&b]>2-((b>>i)&1)))continue;
  if(N.some(x=>pc[x&b]>2))continue;
  const PP=[];let ok=true;
  for(let i=0;i<pairs.length;++i){const[x,y]=pairs[i];if(((b>>x)&1)&&((b>>y)&1)){if(cp[i]<=0){ok=false;break;}PP.push(i);}}
  if(ok)C.push([b,I,PP]);
 }
 const R=[];
 function go(num,lo,req,remain,used){
  if(R.length>=limit)return;
  if(num===0){if(req.every(x=>x===0))R.push(used);return;}
  for(let k=lo;k<C.length;k++){
   const[b,I,PP]=C[k];
   if(I.some(i=>req[i]===0)||PP.some(i=>remain[i]===0)||used.some(x=>pc[x&b]>2))continue;
   const p=req.map((x,i)=>x-((b>>i)&1));
   if(p.some(x=>x>num-1)||p.reduce((a,b)=>a+b,0)>4*(num-1))continue;
   for(const j of PP)remain[j]--;
   go(num-1,k,p,remain,[...used,b]);
   for(const j of PP)remain[j]++;
  }
 }
 go(6,0,need,[...cp],[]);
 return [C.length,R];
}
const left=[];let empty=[0,0,0];
for(const rep of reps){
 const [alloc,P,u,v]=rep;
 const [m,a]=side(P),[n,b]=side(transpose(P));
 if(!a.length||!b.length)empty[!a.length&&!b.length?2:!a.length?0:1]++;else left.push([...rep,a,b]);
}
console.log({before:data.length,reps:reps.length,left:left.length,empty});
assert.strictEqual(data.length,13056);assert.strictEqual(reps.length,57);assert.deepStrictEqual(empty,[0,0,57]);assert.strictEqual(left.length,0);console.log("H28 PASS: seven defect orbits; 13056 -> 57 -> 0");

})();
