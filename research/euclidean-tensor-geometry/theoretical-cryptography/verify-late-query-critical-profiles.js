#!/usr/bin/env node
"use strict";
const Z=BigInt;
function insist(ok,s){if(!ok)throw Error(s);}
function bin(n,k){
  if(n<0||k<0||k>n)return 0n;
  let r=1n;for(let i=1;i<=k;i++)r=r*Z(n-i+1)/Z(i);return r;
}
function fall(n,k){let r=1n;for(let i=0;i<k;i++)r*=Z(n-i);return r;}
const sum=x=>x.reduce((a,b)=>a+b,0n);
const range=n=>Array.from({length:n},(_,i)=>i);
function kraw(n,K,k,j){
  let s=0n;
  for(let a=0;a<=j;a++)s+=bin(k,a)*bin(n-k,j-a)*(-Z(K-1))**Z(j-a);
  return s;
}
function heat(n,K,s,k,l){
  let out=0n;
  for(let u=0;u<=s;u++){
    const j=l-k+u;
    if(j<0||j>s)continue;
    out+=bin(k,u)*bin(n-k,s-u)*bin(s,j)*Z(K-1)**Z(j);
  }
  return out;
}
function raw(n,K,s,k,l){
  let out=0n;
  for(let i=0;i<=k;i++)for(let j=0;j<=k-i;j++){
    const a=l-k+i,h=i+j+a;
    if(a<0||h>s)continue;
    out+=bin(k,i)*bin(k-i,j)*Z(K-2)**Z(j)*bin(n-k,a)*Z(K-1)**Z(a)*bin(n-h,s-h);
  }
  return out;
}
let eq=0,bal=0,orth=0,eigen=0,expo=0;
for(let K=2;K<=6;K++)for(let n=1;n<=12;n++){
  const I=range(n+1),mu=I.map(k=>bin(n,k)*Z(K-1)**Z(k));
  const pol=I.map(j=>I.map(k=>kraw(n,K,k,j)));
  for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){
    const e=sum(I.map(k=>mu[k]*pol[i][k]*pol[j][k]));
    insist(e===(i===j?Z(K)**Z(n)*bin(n,j)*Z(K-1)**Z(j):0n),"exact normalized Krawtchouk Gram");orth++;
  }
  for(let s=0;s<=n;s++){
    const den=bin(n,s)*Z(K)**Z(s),M=I.map(k=>I.map(l=>heat(n,K,s,k,l)));
    for(let k=0;k<=n;k++){
      insist(sum(M[k])===den,"Markov rows");
      for(let l=0;l<=n;l++){
        insist(M[k][l]===raw(n,K,s,k,l),"heat bath versus exact query count");eq++;
        insist(mu[k]*M[k][l]===mu[l]*M[l][k],"detailed balance");bal++;
      }
      for(let j=0;j<=n;j++){
        const a=sum(I.map(l=>M[k][l]*pol[j][l]));
        const b=den*pol[j][k]*fall(n-s,j);
        insist(a*fall(n,j)===b,"heat-bath eigenvalue");eigen++;
      }
      for(const [a,b] of [[1n,3n],[1n,2n],[2n,3n],[3n,4n],[1n,1n]]){
        for(let q=k;q*K<=n*(K-1);q++){
          // t=a/b. Left numerator for E[t^(k'-k)] uses a common b^n.
          const c=sum(I.map(l=>M[k][l]*a**Z(l)*b**Z(n-l)));
          const lhsD=den*b**Z(n-k)*a**Z(k);
          const rhsN=(b+Z(K-1)*a)*(Z(n-q)*a+Z(q)*b),rhsD=b*Z(K*n)*a;
          insist(c*rhsD**Z(s)<=lhsD*rhsN**Z(s),"finite exponential trial bound");expo++;
        }
      }
    }
  }
}
let kernel=0;
for(const [r,d] of [[0n,1n],[1n,8n],[1n,2n],[3n,4n],[7n,8n]])
 for(let u=1n;u<=10n;u++)for(let a=0n;a<=8n;a++)for(let b=0n;b<=8n;b++){
  const x=u*u+a,y=u*u+b;
  const left=(d*d+r*r)*(x*x+y*y)-4n*d*r*x*y;
  const rem=(d*d+r*r)*(a*a+b*b)-4n*d*r*a*b;
  const right=2n*(d-r)**2n*u**4n+2n*(d-r)**2n*u*u*(a+b)+rem;
  insist(left===right&&rem>=0n,"Gaussian kernel rescaling");kernel++;
 }
console.log("PASS exact heat-bath counts, balance, Krawtchouk orthogonality, spectrum:",eq,bal,orth,eigen);
console.log("PASS finite exponential trials and kernel rescalings:",expo,kernel);
