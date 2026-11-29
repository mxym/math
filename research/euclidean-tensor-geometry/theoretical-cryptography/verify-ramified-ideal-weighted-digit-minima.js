#!/usr/bin/env node
"use strict";
const ck=(p,s)=>{if(!p)throw Error(s);};
const ix=n=>Array.from({length:n},(_,i)=>i),mod=(a,p)=>(a%p+p)%p;
function bin(n,p){
  const B=ix(n).map(i=>ix(n).map(j=>j===0?1:0));
  for(let i=1;i<n;i++)for(let j=1;j<=i;j++)B[i][j]=(B[i-1][j-1]+B[i-1][j])%p;
  return B;
}
function digits(a,p,k){return ix(k).map(i=>Math.floor(a/p**i)%p);}
function moment(v,j,B,p){
  let q=0;for(let b=j;b<v.length;b++)q=(q+v[b]*B[b][j])%p;return q;
}
function Q(a,p){let x=0,y=0;for(const v of a){x+=v;y+=v*v;}return p*y-x*x;}
function cut(v,p){
  let ans=Infinity;for(let s=0;s<p;s++)ans=Math.min(ans,Q(v.map(x=>s+mod(x-s,p)),p));
  return ans;
}
function lifts(v,p){
  let best=Infinity;
  function step(k,A){if(k===v.length){best=Math.min(best,Q(A,p));return;}
    for(const j of [-1,0,1])step(k+1,[...A,v[k]+p*j]);}
  step(0,[]);return best;
}
function base(p){
  const B=bin(p,p),w=ix(p-1).map(i=>[0,...ix(p-1).map(()=>Infinity)]);
  for(let k=1;k<p**(p-1);k++){
    const v=[...digits(k,p,p-1),0];
    let j=0,c=0;while(j<p&&!(c=moment(v,j,B,p)))j++;
    ck(j<p-1,"last slot gauge and triangular moments");
    w[j][c]=Math.min(w[j][c],cut(v,p));
  }
  ck(w.every(f=>f.every(Number.isFinite)),"finite base profiles");
  return w;
}
function histogram(p){
  const B=bin(p,p),L=ix(p).map(()=>ix(p).map(()=>new Map()));
  for(let k=1;k<p**p;k++){
    const v=digits(k,p,p);let j=0,c=0;while(j<p&&!(c=moment(v,j,B,p)))j++;
    ck(j<p,"invertible moment transform");
    const H=Array(p).fill(0);for(const z of v)H[z]++;
    L[j][c].set(H.join(","),H);
  }
  return L.map(r=>r.map(M=>[...M.values()]));
}
const tables={},cache={};
function f(p,w,d){
  tables[p]??=histogram(p);
  const key=[p,d,w].join(":");if(cache[key])return cache[key];
  const z=ix(p).map(c=>c?Math.min(...tables[p][d][c].map(v=>v.reduce((s,a,i)=>s+a*w[i],0))):0);
  return cache[key]=z;
}
const lo=w=>Math.min(...w.slice(1));
function calc(p,h,k,B){
  const m=p**(h-1),j=Math.floor(k/m),r=k%m;
  let w=B[j],fromzero=p*p*(p-1),l=Math.min(fromzero,...B.slice(j+1).map(lo));
  for(const d of digits(r,p,h-1).reverse()){
    for(let e=d+1;e<p;e++)l=Math.min(l,lo(f(p,w,e)));
    w=f(p,w,d);
  }
  const g=lo(w);
  return [m*g,m*Math.min(l,g),w];
}
function brute(p,h){
  const m=p**(h-1),n=(p-1)*m,B=bin(n,p),A=Array(n).fill(Infinity);
  const vals={};
  for(let k=1;k<p**n;k++){
    const v=digits(k,p,n);let d=0;while(!moment(v,d,B,p))d++;
    let c=0;
    for(let a=0;a<m;a++){
      const z=ix(p).map(b=>b===p-1?0:v[a+b*m]),id=z.join(",");
      if(!(id in vals))vals[id]=cut(z,p);
      c+=vals[id];
    }
    A[d]=Math.min(A[d],m*c);
  }
  return A;
}
function p5fast(w,d){
  const a=w[1],b=w[2];
  const A=[[a,b],[2*Math.min(a,b),2*Math.min(a,b)],[2*a+b,a+2*b],[2*(a+b),2*(a+b)],[5*a,5*b]][d];
  return [0,A[0],A[1],A[1],A[0]];
}
function closed5(B,h,k){
  const m=5**(h-1),j=Math.floor(k/m),r=k%m;
  const w=digits(r,5,h-1).reverse().reduce(p5fast,B[j]),g=lo(w);
  const l=(!r?lo(B[j]):r<=m/5?[8,20,40,100][j]:[10,20,50,100][j]);
  return [m*g,m*l,w];
}
function main(){
  let liftsConfirmed=0,exhaustiveResidues=0,geometricDepths=0,quinaryProfiles=0,splitPairs=0;
  const B={};
  for(const p of [2,3,5,7]){
    B[p]=base(p);
    if(p<=5)for(let a=0;a<p**(p-1);a++){
      const v=[...digits(a,p,p-1),0];ck(cut(v,p)===lifts(v,p),"circle cut vs all local translates");liftsConfirmed++;
    }
  }
  ck(B[5].map(x=>[x[1],x[2]].join(",")).join(";")==="4,6;10,10;30,20;50,50","quinary values");
  for(const [p,h] of [[2,1],[2,3],[2,5],[3,1],[3,2],[5,1],[7,1]]){
    const m=p**(h-1),n=(p-1)*m,all=brute(p,h);exhaustiveResidues+=p**n-1;
    for(let k=0;k<n;k++){
      const [g,l]=calc(p,h,k,B[p]);
      ck(g===all[k]&&l===Math.min(p*p*n,...all.slice(k)),"direct ring residue geometry");
      geometricDepths++;
    }
  }
  for(let h=1;h<=5;h++){
    const m=5**(h-1),max=Math.max(1,m/2);let eq=[];
    for(let k=0;k<4*m;k++){
      const A=closed5(B[5],h,k),g=A[0],l=A[1];
      if(h<=4)ck(A[0]===calc(5,h,k,B[5])[0]&&A[1]===calc(5,h,k,B[5])[1]&&A[2].join()===calc(5,h,k,B[5])[2].join(),"closed vs all scalar transforms");
      ck(g<=max*l,"exact maximum bound");if(g===max*l)eq.push(k);quinaryProfiles++;
    }
    ck(m===1?eq.length===4:eq.join(",")===[2*m-1,4*m-1].join(","),"exact maximum equality");
  }
  ck(calc(5,3,7,B[5])[0]===25*24&&calc(5,3,11,B[5])[0]===25*28,"digit order obstruction");
  const obs=[];
  for(const p of [5,7,11,17,31])for(const j of [1,2,3,4])if(2*j<=p){
    const M=new Map(),out=new Set(),B0=bin(p,p);let count=0;
    function z(k,L,P){
      if(L.length===j){
        const key=P.slice(0,j-1).join(","),q=P[j-1];
        if(!M.has(key))M.set(key,new Map());
        for(const [a,X] of M.get(key))if(q!==a){
          ck(X.every(x=>!L.includes(x)),"Newton disjointness");
          const v=ix(p).map(i=>+(L.includes(i))-+(X.includes(i)));
          ck(mod(moment(v,j,B0,p),p)===mod(q-a,p)&&Q(v,p)===2*p*j,"split moment norm");
          out.add(mod(q-a,p));out.add(mod(a-q,p));count++;
        }
        if(!M.get(key).has(q))M.get(key).set(q,L);return;
      }
      for(let i=k;i<p;i++)z(i+1,[...L,i],P.map((a,b)=>(a+B0[i][b+1])%p));
    }
    z(0,[],ix(j).map(()=>0));splitPairs+=count;
    if(p>=17&&j<=3)ck(out.size===p-1,"small-prime uniform-lift fixture");
    if(p===5&&j===2)ck([...out].sort().join(",")==="2,3","quinary leading label gap");
    obs.push([p,j,out.size]);
  }
  const r={liftsConfirmed,exhaustiveResidues,geometricDepths,quinaryProfiles,splitPairs,attainment:obs};
  console.log("PASS weighted ramified norm profiles:",JSON.stringify(r));return r;
}
main();
