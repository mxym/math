#!/usr/bin/env node
'use strict';
const ok=(v,s)=>{if(!v)throw Error(s);};
const canon=x=>x.find(t=>t!==0)<0?x.map(v=>-v):x;
const key=x=>x.join(',');
function box(n,b,fn){const x=Array(n).fill(0);function go(i){if(i===n){fn(x);return;}for(let j=-b;j<=b;j++){x[i]=j;go(i+1);}}go(0);}
const x0=[[1,0,0,0],[0,1,0,0],[-1,-1,0,0],[0,0,1,0],[0,0,0,1]],
      x1=[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1],[-1,-1,-1,-1]];
const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
const q0=([a,b,c,d])=>4*(a*a-a*b+b*b+c*c+d*d);
const q1=x=>5*x.reduce((s,v)=>s+v*v,0)-x.reduce((s,v)=>s+v,0)**2;
for(const [name,S,q,L,k] of [['A2+Z2',x0,q0,1,3],['A4dual',x1,q1,2,5]]){
  const found=new Set();let vectors=0;
  box(4,L,x=>{const y=q(x);if(y!==0){ok(y>=4,'unit minimum');if(y===4){found.add(key(canon(x)));vectors++;}}});
  ok(vectors===10&&eq([...found].sort(),S.map(canon).map(key).sort()),'all shortest directions '+name);
  box(5,3,a=>{
    const zero=S[0].map((_,j)=>S.reduce((s,v,i)=>s+a[i]*v[j],0)).every(t=>t===0);
    const rel=a.every((v,i)=>v===(i<k?a[0]:0));
    ok(zero===rel,'integral null-space sample '+name);
  });
  console.log('PASS shell and primitive relation length:',name,vectors,k);
}
function C(n,k){if(k<0||k>n)return 0n;let s=1n;for(let j=1;j<=k;j++)s=s*BigInt(n-j+1)/BigInt(j);return s;}
const MAX=9;
function binProd(x,y){
 const z=Array(MAX+1).fill(0n);
 for(let i=0;i<=MAX;i++)for(let j=0;i+j<=MAX;j++)z[i+j]+=C(i+j,i)*x[i]*y[j];
 return z;
}
const I=a=>Array.from({length:MAX+1},(_,i)=>i>=a&&(i-a)%2===0?C(i,(i-a)/2):0n);
function besselk(k,m){
 const z=Array(MAX+1).fill(0n);
 for(let n=0;n*k<=MAX;n++){
   let r=[1n,...Array(MAX).fill(0n)];
   for(let j=0;j<m;j++)r=binProd(r,I(j<k?n:0));
   for(let j=0;j<=MAX;j++)z[j]+=(n?2n:1n)*r[j];
 }
 return z;
}
const all=[];
for(const k of [3,4,5]){
 let M=new Map([['0,0,0,0,0',1n]]),s=[];
 for(let n=0;n<=MAX;n++){
    let u=0n;
    for(let a=-n;a<=n;a++){const x=Array.from({length:5},(_,i)=>i<k?a:0);u+=M.get(key(x))??0n;}
    s.push(u);
    if(n===MAX)break;
    const A=new Map();
    for(const [word,v] of M){const x=word.split(',').map(Number);for(let j=0;j<5;j++)for(const b of [-1,1]){
       x[j]+=b;const z=key(x);A.set(z,(A.get(z)??0n)+v);x[j]-=b;
    }}
    M=A;
 }
 ok(s.every((v,i)=>v===besselk(k,5)[i]),'Fourier count vs Bessel coefficient');
 all.push(s);
 console.log('PASS relation length, integer Fourier moments to order 9:',k,s.map(String).join(' '));
}
ok(all[0][3]===12n&&all[2][3]===0n,'shortest relation changes the third coefficient');
ok(all[0][0]===1n&&all[1][2]===10n&&all[2][2]===10n,'shared zeroth and second counts');
console.log('PASS exact integer checks');
