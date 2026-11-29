#!/usr/bin/env node
"use strict";
function insist(ok,s) { if(!ok) throw Error(s); }
const Z=BigInt, sum=a=>a.reduce((a,b)=>a+b,0n);
const frac=(a,b=1n)=>[Z(a),Z(b)];
const add=([a,b],[c,d])=>[a*d+b*c,b*d];
const scale=([a,b],[c,d])=>[a*c,b*d];
const ge=([a,b],[c,d])=>a*d>=b*c;
const eq=(a,b)=>ge(a,b)&&ge(b,a);
const rep=a=>a.map(x=>x-a.at(-1));
function num(a){return Z(a.length)*sum(a.map(x=>x*x))-sum(a)**2n;}
function norm(a){return frac(num(a),a.length);}
let modes=0,threshold=0,nonempty=0;
for(const n of [3,5,7,9,11]) {
  const u=Math.ceil(Math.sqrt(n-1));
  for(let k=0;k<3**n;k++){
    const a=[];let t=k;
    for(let j=0;j<n;j++){a.push(t%3-1);t=Math.floor(t/3);}
    const counts=[0,0,0];for(const x of a) counts[x+1]++;
    const s=n-Math.max(...counts),v=n*a.reduce((x,y)=>x+y*y,0)-a.reduce((x,y)=>x+y,0)**2;
    let vp=0;for(let i=0;i<n;i++)for(let j=0;j<i;j++)vp+=(a[i]-a[j])**2;
    insist(v===vp,"pair variance");
    if(s===0){insist(v===0,"constant");continue;}
    insist(v>=n-1,"short shell");nonempty++;
    if(s<=n/2) insist(v>=s*(n-s),"support bound");
    else {insist(4*v>=n**2,"modal bound");modes++;}
    if(n>=5&&s>=u){insist(v>=u*(n-u),"lift threshold");threshold++;}
  }
}
let psd=0;
for(let m=1n;m<=40n;m++)for(let i=0n;i<=20n;i++){
  const a=400n+m*i*i,b=-20n*m*i,c=400n*m,h=1n+2n*m;// sigma=i/20
  const test=(x,y,z)=>x>=0n&&z>=0n&&x*z>=y*y;
  insist(a*c-b*b===160000n*m&&a+c<=400n*h,"trace/det");
  insist(test(400n*h-a,-b,400n*h-c),"matrix upper");
  insist(test(h*a-400n*m,h*b,h*c-400n*m),"matrix lower");psd++;
}
function layout(n,r){
  let g=Math.floor(Math.sqrt(n));g-=(g+1)%r;
  if(g<=r-1)return;
  const h=(g-r+1)/r,a=(n-(r-1)*g)/r,q=Math.floor(a/h),u=a%h,m=Array(r-1).fill(g);
  const groups=[Array.from({length:r},(_,j)=>j)];
  for(let k=0;k<h;k++) {
    const I=[];
    for(let j=0;j<r;j++){I.push(1+m.length);m.push(q+(k<u?1:0));}
    groups.push(I);
  }
  insist(m.length===g&&m.reduce((a,b)=>a+b,0)===n,"block sizes");
  insist(groups.flat().every((v,j)=>v===j),"factor partition");
  return {m,groups,g};
}
function split(a,m){
  let j=0;
  const U=m.map(s=>{const out=rep(a.slice(j,j+s));j+=s;return out;});
  j=0;
  return [rep(m.map(s=>a[(j+=s)-1])),...U];
}
const join=([b,...u])=>u.flatMap((a,j)=>a.map(x=>x+b[j]));
const serial=x=>x.map(a=>a.join(",")).join(";");
const qval=x=>x.map(norm).reduce(add,frac(0));
function rotation(x,gs){
  const y=[];for(const I of gs){
    y[I[0]]=x[I.at(-1)].map(x=>-x);
    for(let j=1;j<I.length;j++)y[I[j]]=x[I[j-1]];
  }
  return y;
}
let seed=1729;function draw(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return Z(seed%13)-6n;}
let groups=0,trans=0,steps=0,uniform=0;
for(const r of [2,3,4,5,6,8,12,16,32,64])for(let j=1;j<=2048;j++){
  const n=1+r*j, p=layout(n,r);if(!p)continue;
  const m=p.m,ss=[p.g,...m]; groups++;
  insist(p.groups.every(g=>g.every(i=>ss[i]===ss[g[0]])),"isomorphic blocks");
  if(r<=Math.sqrt(n)/4){insist(m.every(x=>x>3*Math.sqrt(n)/4&&x<=2*Math.sqrt(n)+1),"uniform bound");uniform++;}
  if(n>777||j%13!==1)continue;
  const a=Array.from({length:n},draw),x=split(a,m);
  insist(serial([join(x)])===serial([rep(a)]),"split inverse");
  let b=0n,ssq=frac(0),nu=frac(0),i=0;
  for(const width of m){const s=a.slice(i,i+=width),t=sum(s);b+=t;ssq=add(ssq,frac(t*t,width));nu=add(nu,norm(s));}
  insist(eq(add(nu,add(ssq,frac(-b*b,n))),norm(a)),"within/between variance");
  const q=qval(x),l=Math.min(...m),h=Math.max(...m);
  insist(ge(norm(a),scale(frac(l,1+2*l),q))&&ge(scale(frac(1+2*h),q),norm(a)),"exact forms");
  trans++;
  if((r&(r-1))!==0)continue; // signed-cycle algebra for dyadic action
  let y=x;
  for(let k=0;k<r;k++){
    y=rotation(y,p.groups);insist(eq(qval(y),q),"cycle invariant");
    insist(serial(split(join(y),m))===serial(y),"integral isomorphism");steps++;
  }
  insist(serial(y)===serial(x.map(a=>a.map(t=>-t))),"r-th power");
}
let a2=0,cnt=0;
for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++){
  const E=a*a+b*b,D=E+(a+b)**2;
  insist((D===0||D===2||D>=6)&&E<=D&&D<=3*E,"A2 shelves and ratio");
  if(D===2)a2++;cnt++;
}
insist(a2===6,"A2 count");
console.log("PASS integer variance/modal/support:",nonempty,modes,threshold);
console.log("PASS rational 2x2 form bounds:",psd);
console.log("PASS partitions/uniform/metric identities/dyadic action:",groups,uniform,trans,steps);
console.log("PASS A2 first shell and ratio:",a2,cnt);

let primeCases=0,gaussEntries=0,gramEntries=0;
for(const p of [3,5,7,11,13,17,19,23,29,31]){
  const d=p-1;
  const G=(i,j)=>i===j?p-1:-1;
  const x=Array.from({length:d},(_,i)=>i===d-1?Array(d).fill(-1):Array.from({length:d},(_,j)=>+(j===i+1)));
  for(let j=0;j<d;j++)for(let k=0;k<d;k++){
    let u=0;
    for(let a=0;a<d;a++)for(let b=0;b<d;b++)u+=x[j][a]*G(a,b)*x[k][b];
    insist(u===G(j,k),"prime-degree trace metric isometry");gramEntries++;
  }
  const chi=Array(p).fill(-1);chi[0]=0;for(let j=1;j<p;j++)chi[(j*j)%p]=1;
  const h=Array(p).fill(0);
  for(let j=0;j<p;j++)for(let k=0;k<p;k++)h[(j+k)%p]+=chi[j]*chi[k];
  const b=(p%4===1?1:-1)*p;
  for(let j=0;j<d;j++){insist(h[j]-h[d]===(j===0?b:0),"quadratic element in prime cyclotomic ring");gaussEntries++;}
  primeCases++;
}
console.log("PASS prime conductor Gram and quadratic examples:",primeCases,gramEntries,gaussEntries);
