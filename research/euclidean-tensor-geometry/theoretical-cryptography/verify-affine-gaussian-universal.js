#!/usr/bin/env node
"use strict";
// Exact tests of finite readout symmetries and rational Gaussian witnesses.
const a=(x,s)=>{if(!x)throw Error(s)};
const ids=n=>Array.from({length:n},(_,i)=>i);
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
const mod=(a,m)=>((a%m)+m)%m;
const imageSize=(m,u,v)=>m/gcd(m,gcd(u,v));
const val=(u,v,m,x,y)=>mod(u*x+v*y,m);
const lcm=(a,b)=>a/gcd(a,b)*b;
const abs=x=>x<0n?-x:x;
function symmetry(A,B,z,T){
  const [m,u,v]=A,[n,w,t]=B;
  let [L,K]=[imageSize(m,u,v),imageSize(n,w,t)];
  if(L===1||K===1)return true;
  const ax=val(u,v,m,...z), bx=val(w,t,n,...z);
  const pa=(L===2&&ax!==0&&K<=2&&bx===0), pb=(K===2&&bx!==0&&L<=2&&ax===0);
  if(pa||pb){
    const M=lcm(m,n);
    for(let x=0;x<M;x++)for(let y=0;y<M;y++){
      const ia=-x-z[0],ib=-y-z[1],f=[val(u,v,m,x,y),val(w,t,n,x,y)];
      const g=[val(u,v,m,ia,ib),val(w,t,n,ia,ib)];
      a(pa?f[0]!==g[0]&&f[1]===g[1]:f[1]!==g[1]&&f[0]===g[0],"uniform-bit reflection");
      T.reflections++;
    }
  }
  return pa||pb;
}
function witness(A,B,conf,T){
  const [m,u,v]=A,[n,w,t]=B;
  const {kind,k0=0,l0=0,shear=0,p=1,q=1,rad=12}=conf;
  const terms=[];
  for(let i=-rad;i<=rad;i++)for(let j=-rad;j<=rad;j++){
    let x,y;
    if(kind==="shear"){
      if((i-1-j)%2)continue;
      x=(i-1-j)/2;y=j;
    }else{
      if((i-k0)%4||(j-l0)%4)continue;
      x=(i-k0)/4;y=(j-l0)/4;
    }
    const X=x+shear*y,Y=y;
    terms.push([val(u,v,m,X,Y),val(w,t,n,X,Y),p*i*i+q*j*j]);
  }
  const K=Math.max(...terms.map(z=>z[2])), tailPower=Math.min(p,q)*(rad+1)**2-5;
  const tail=1n<<BigInt(Math.max(0,K-tailPower));
  const joint=ids(m).map(()=>ids(n).map(()=>0n)), x=ids(m).map(()=>0n), y=ids(n).map(()=>0n);
  let Z=0n;
  for(const [i,j,r] of terms){
    const d=1n<<BigInt(K-r);joint[i][j]+=d;x[i]+=d;y[j]+=d;Z+=d;
  }
  const e=4n*Z*tail+2n*tail*tail;
  T.witnessTests++;
  return joint.some((row,i)=>row.some((r,j)=>abs(r*Z-x[i]*y[j])>e));
}
function halfCase(A,B,T){
  if(symmetry(A,B,[1,0],T)){T.positive++;return;}
  let [m,u,v]=A,[n,w,t]=B,h=0,kind="diag";
  if(!u&&w){[A,B]=[B,A];[m,u,v]=A;[n,w,t]=B}
  if(u&&!w) {
    const ord=m/gcd(m,u), im=imageSize(m,u,v);
    if(ord>2&&v===0)h=1;
    if(ord===2&&im===2)kind="shear";
  }
  const ref={kind,k0:2,p:1,q:1,shear:h};
  a(witness(A,B,ref,T)||witness(A,B,{...ref,p:2,q:2,rad:20},T),"half-lattice dependence witness");
  if(kind==="shear")T.shear++;
  T.negative++;
}
function orbitEqual(L,U,z,p,q){
  const I=(x,y)=>[-x-z[0],-y-z[1]];
  const val=(M,x,y)=>mod(M[0]+M[1]*x+M[2]*y,p)*q+mod(M[3]+M[4]*x+M[5]*y,q);
  const N=lcm(p,q);
  let count1=0,count2=0,both=0,good=0;
  for(let x=0;x<N;x++)for(let y=0;y<N;y++){
    const [a0,b0,c0,d0]=[val(L,x,y),val(U,x,y),val(L,...I(x,y)),val(U,...I(x,y))];
    const dir=a0===b0&&c0===d0,rev=a0===d0&&c0===b0;
    count1+=dir;count2+=rev;both+=dir&&rev;
    const test=[a0,c0].sort((x,y)=>x-y).join(",")===[b0,d0].sort((x,y)=>x-y).join(",");
    if(test)good++;
    a(test===(dir||rev),"multiset equivalence");
  }
  a(count1+count2-both===good,"affine congruence union cardinality");
  return {equal:good===N*N,glob:count1===N*N||count2===N*N};
}
function chars(T){
  for(let m=2;m<=12;m++)for(let u=0;u<m;u++)for(let v=0;v<m;v++){
    const im=[...new Set(ids(m).flatMap(x=>ids(m).map(y=>val(u,v,m,x,y))))], z=u;
    for(let k=0;k<m;k++){
      const van=m%2===0&&im.every(y=>mod(k*(2*y+z),m)===m/2);
      const order2=im.every(y=>mod(2*k*y,m)===0)&&im.some(y=>mod(k*y,m)!==0);
      const atz=m%2===0&&mod(k*z,m)===m/2;
      a(van===(order2&&atz),"universal character reflection");
      T.characters++;
    }
  }
}
function main(){
  const t={reflections:0,positive:0,negative:0,shear:0,witnessTests:0,equalityCases:0,characters:0};
  for(let m=2;m<=5;m++)for(let n=2;n<=5;n++)for(let u=0;u<m;u++)for(let v=0;v<m;v++)
      for(let w=0;w<n;w++)for(let b=0;b<n;b++)halfCase([m,u,v],[n,w,b],t);
  for(const d of [0,1,3])for(const [m,n] of [[2,2],[2,3],[3,4],[4,5]]){
    a(witness([m,1,0],[n,0,1],{k0:d,shear:1,p:4,q:1,rad:20},t),"nonhalf affine-line witness");
  }
  const f=orbitEqual([0,1,0,0,0,1],[0,3,0,0,1,1],[0,1],4,2);
  a(f.equal&&!f.glob,"genuinely mixed parity-switch equality");
  let seed=21359583;
  const rand=n=>{seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return(seed>>>0)%n;};
  for(const [p,q] of [[2,2],[3,2],[4,2],[3,4],[4,4]])for(let j=0;j<100;j++){
    const make=()=>[rand(p),rand(p),rand(p),rand(q),rand(q),rand(q)];
    const A=make(), z=[rand(3),rand(3)], B=make();
    orbitEqual(A,B,z,p,q);
    const I=[mod(A[0]-A[1]*z[0]-A[2]*z[1],p),mod(-A[1],p),mod(-A[2],p),
             mod(A[3]-A[4]*z[0]-A[5]*z[1],q),mod(-A[4],q),mod(-A[5],q)];
    a(orbitEqual(A,I,z,p,q).equal,"globally reflected affine map");
    t.equalityCases+=2;
  }
  chars(t);
  console.log("PASS affine Gaussian universal classification:",JSON.stringify(t));
  return t;
}
main();
