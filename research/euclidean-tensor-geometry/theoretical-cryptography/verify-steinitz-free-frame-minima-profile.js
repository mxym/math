#!/usr/bin/env node
"use strict";
const ck=(p,s)=>{if(!p)throw Error(s);};
const ix=n=>Array.from({length:n},(_,i)=>i);
const abs=a=>a<0n?-a:a;
const gcd=(a,b)=>{a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;};
function v(a,b=0,d=1){
 a=BigInt(a);b=BigInt(b);d=BigInt(d);const g=gcd(gcd(a,b),d)*(d<0n?-1n:1n);
 return [a/g,b/g,d/g];
}
const Z=v(0),ONE=v(1),T=v(0,1);
const add=(x,y)=>v(x[0]*y[2]+y[0]*x[2],x[1]*y[2]+y[1]*x[2],x[2]*y[2]);
const mul=(x,y)=>v(x[0]*y[0]-6n*x[1]*y[1],x[0]*y[1]+x[1]*y[0]+x[1]*y[1],x[2]*y[2]);
const neg=x=>[-x[0],-x[1],x[2]],sub=(x,y)=>add(x,neg(y));
const eq=(x,y)=>x.every((z,i)=>z===y[i]);
const B=[[ONE,T],[v(2),T],[v(4),v(-2,1)]];
const pair={
  "11":[[v(2),T],[v(-1,1,2),v(-1)]],
  "21":[[v(4),T],[v(-2,1),v(-2)]],
  "12":[[T,v(4)],[v(-2),v(-2,1)]],
  "22":[[v(4),v(-2,1)],[T,v(-2)]]
};
function integral(x,j){
 const [a,b,d]=x;ck(a%d===0n&&b%d===0n,"integral at coefficient ideal");
 const A=a/d,D=b/d,k=1n<<BigInt(j),r=j===2?2n:0n;
 ck((A+D*r)%k===0n,"belongs to the named ideal");
 return [(A+D*r)/k,D];
}
function det(A){
 const a=A.map(x=>x.slice());let d=1n,s=1n;
 for(let i=0;i+1<a.length;i++){
  const j=a.findIndex((v,k)=>k>=i&&v[i]!==0n);if(j<0)return 0n;
  if(j!==i){[a[i],a[j]]=[a[j],a[i]];s=-s;}
  const p=a[i][i];
  for(let x=i+1;x<a.length;x++)for(let y=i+1;y<a.length;y++){
   const q=a[x][y]*p-a[x][i]*a[i][y];ck(q%d===0n,"Bareiss integrality");a[x][y]=q/d;
  }
  d=p;
 }
 return s*a[a.length-1][a.length-1];
}
function validatePairs(){
 const xi=v(-2,1);
 for(const [s,P] of Object.entries(pair)){
  const a=Number(s[0]),b=Number(s[1]),c=(a+b)%3;
  const t=sub(mul(P[0][0],P[1][1]),mul(P[0][1],P[1][0]));
  ck(eq(t,s==="11"?ONE:s==="12"?neg(xi):xi),"local ideal determinant");
  const columns=[];
  for(let j=0;j<2;j++)for(const z of B[j?c:0])
     columns.push([ ...integral(mul(P[j][0],z),a),...integral(mul(P[j][1],z),b)]);
  ck(abs(det(columns))===1n,"local integral ideal-line isomorphism");
 }
}
let seed=0xafd1b90e;
function rng(n){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%n;}
const unit=(r,i)=>ix(r).map(x=>x===i?ONE:Z);
const scale=(x,c)=>x.map(y=>mul(y,c));
const sum=(x,y)=>x.map((a,i)=>add(a,y[i]));
const last=x=>1+x.findLastIndex(y=>!eq(y,Z));
function basisWords(){
 let prefixes=0,max=0,splitTwice=0,left=0;
 for(let t=0;t<340;t++){
  const r=1+rng(8),S=ix(r).map(x=>rng(3)),free=[];let q=0,y=null;
  for(let j=0;j<r;j++){
   const z=unit(r,j),i=S[j],old=free.length;
   if(!q){
    if(!i)free.push(z);else{q=i;y=z;}
   }else if(!i)free.push(z);
   else{
    const [A,C]=pair[""+q+i],Y=y;
    free.push(sum(scale(Y,A[0]),scale(z,A[1])));
    y=sum(scale(Y,C[0]),scale(z,C[1]));q=(q+i)%3;
    if(!q){free.push(y);y=null;}
   }
   const size=j+1,cap=size-+(q!==0);
   ck(free.length===cap,"exact prefix capacity");
   ck(free.slice(old).every(x=>last(x)===size),"coefficient support uses correct birth level");
   const cols=free.flatMap(x=>B[0].map(a=>scale(x,a)));
   if(y)for(const a of B[q])cols.push(scale(y,a));
   const mat=cols.map(x=>x.slice(0,size).flatMap((z,i)=>integral(z,S[i])));
   ck(abs(det(mat))===1n,"prefix lattice isomorphism for the carried frame");
   prefixes++;max=Math.max(max,mat.length);if(free.length===old+2)splitTwice++;if(y)left++;
  }
 }
 return {prefixes,max,splitTwice,left};
}
function allPatterns(){
 let n=0,birth=0,ties=0;
 for(const p of [2,3,5])for(let r=1;r<=7-(p===5?1:0);r++){
  for(let z=0;z<p**r;z++){
   const S=ix(r).map(i=>Math.floor(z/p**i)%p),a=[];let old=0,c=0;
   for(let j=0;j<r;j++){
    c=(c+S[j])%p;const cap=j+1-+(c!==0);ck(old<=cap&&cap<=old+2,"rank one change in capacity");
    for(let i=old;i<cap;i++)a.push(j+1);
    old=cap;
   }
   for(let i=0;i<a.length;i++)ck(i+1<=a[i]&&a[i]<=i+2,"maximum one-level delay");
   const levels=ix(r).map(i=>Math.floor((i+1)/2));
   for(const x of new Set(levels)){
    const j=levels.findLastIndex(y=>x===y),s=S.slice(0,j+1).reduce((a,b)=>a+b,0)%p;
    ck(a.filter(v=>levels[v-1]<=x).length===j+1-+(s!==0),"tied levels use final saturated prefix");ties++;
   }
   n++;birth+=a.length;
  }
 }
 return {n,birth,ties};
}
function residualChecks(){
 let finite=0,skew=0;
 for(let z=0;z<920;z++){
  const a=BigInt(rng(18)-9),b=BigInt(1+rng(9)),c=BigInt(rng(100)-50),D=100n;
  const ap=BigInt(rng(17)-8),bp=BigInt(rng(17)-8),det=a*bp-b*ap;if(!det)continue;
  const shift=12n,K=c+D*shift,a0=a*D+b*K,ap0=ap*D+bp*K;
  ck(abs(a0)>=b*D,"cancellation avoided uniformly");
  const u=10n**BigInt(rng(30)),v=10n**BigInt(rng(30)),W=[a0*u,b*D*v],Y=[ap0*u,bp*D*v];
  ck(Y[0]*a0-ap0*W[0]===0n&&Y[1]*a0-ap0*W[1]===D*D*det*v,"two-dimensional residual identity");
  const R=(Y[0]*W[1]-Y[1]*W[0])**2n,N=W[0]**2n+W[1]**2n;
  ck(R*b*b<=det*det*v*v*D*D*N,"rank-independent projected carry bound");
  if(abs(u-v)>1000000000n)skew++;finite++;
 }
 // Without shifting this choice would keep the large old orthogonal component.
 const U=10n**60n,V=1n,baselineNumerator=(U*V)**2n,baselineNorm=V*V,shiftedNorm=9n*U*U+V*V;
 ck(baselineNumerator===U*U*baselineNorm&&9n*baselineNumerator<V*V*shiftedNorm,"large cancellation fixture"); 
 return {finite,skew};
}
function main(){
 validatePairs();
 const r={profiles:allPatterns(),arithmetic:basisWords(),projection:residualChecks()};
 console.log("PASS refined Steinitz frame verification:",JSON.stringify(r));return r;
}
main();
