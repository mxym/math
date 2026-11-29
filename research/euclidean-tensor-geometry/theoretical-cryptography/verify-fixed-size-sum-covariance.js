#!/usr/bin/env node
"use strict";
function insist(ok,label){if(!ok)throw Error(label);}
const Z=BigInt;
function bin(n,k){
  if(k<0||k>n||n<0)return 0n;
  k=Math.min(k,n-k);let v=1n;
  for(let j=1;j<=k;j++)v=v*Z(n+1-j)/Z(j);
  return v;
}
function* subsets(n,k,i=0,x=[]){
  if(!k){yield x;return;}
  for(let j=i;j<=n-k;j++)yield*subsets(n,k-1,j+1,[...x,j]);
}
function makeGroup(mod){
  const n=mod.reduce((a,b)=>a*b,1),elems=Array.from({length:n},(_,i)=>i);
  const coords=elems.map(v=>mod.map(m=>{const z=v%m;v=Math.floor(v/m);return z;}));
  const add=Array.from({length:n},(_,x)=>Array.from({length:n},(_,y)=>{
    let r=0,f=1;for(let j=0;j<mod.length;j++){r+=f*((coords[x][j]+coords[y][j])%mod[j]);f*=mod[j];}return r;
  }));
  return {n,elems,coords,add};
}
const pow=(x,k,p)=>{let r=1;while(k){if(k%2)r=r*x%p;k=Math.floor(k/2);x=x*x%p;}return r;};
function prime(p){for(let d=2;d*d<=p;d++)if(p%d===0)return false;return p>1;}
let p=1;
while(!(p>12**4&&prime(p)))p+=2520;
let fourth=0,pairs=0,cases=0,contr=0,fft=0,moments=0;
for(const mod of [[6],[7],[8],[9],[2,4],[3,3],[2,2,2],[2,2,3]]){
  const {n,elems,coords,add}=makeGroup(mod);
  const root=mod.map(m=>{
    for(let x=2;x<p;x++){
      const r=pow(x,(p-1)/m,p);
      if(Array.from({length:m-1},(_,i)=>i+1).every(j=>pow(r,j,p)!==1))return r;
    }
    throw Error("root");
  });
  const xi=coords.map(a=>coords.map(b=>a.reduce((v,d,j)=>v*pow(root[j],d*b[j],p)%p,1)));
  const absfft=U=>elems.map(k=>{
    let z=0,q=0;
    for(const x of U){const v=xi[k][x];z=(z+v)%p;q=(q+pow(v,p-2,p))%p;}
    return z*q%p;
  });
  const weightset=[[0,1,2],[0,2,4,5],elems];
  const WW=weightset.map(W=>{
    const I=new Set(W);
    return elems.map(h=>W.filter(x=>I.has(add[x][h])).length);
  });
  const Wfft=weightset.map(absfft);
  for(const w of [2,3,4]){
    const overlapMom1=Array(n).fill(0n),overlapMom2=Array(n).fill(0n);
    const Aall=[...subsets(n,w)];
    for(const A of Aall){
      const I=new Set(A),c=elems.map(h=>A.filter(x=>I.has(add[x][h])).length);
      for(let h=0;h<n;h++){overlapMom1[h]+=Z(c[h]);overlapMom2[h]+=Z(c[h]*(c[h]-1));}
      insist(c.slice(1).reduce((u,v)=>u+v,0)===w*(w-1),"total overlaps");
      const afft=absfft(A);
      for(let j=0;j<WW.length;j++){
        const lhs=n*c.reduce((v,d,h)=>v+d*WW[j][h],0),rhs=Wfft[j].reduce((v,d,k)=>(v+d*afft[k])%p,0);
        insist(lhs%p===rhs,"Fourier weighted identity");fft++;
      }
      if(n===12&&A[0]!==0)continue;
      if(w===4&&n>=8&&A[0]>0)continue;
      for(const t of [2,3]){
        const Blist=[...subsets(n,t)],hist=Array.from({length:n},()=>Array((t+1)**2).fill(0n));
        const tot=weightset.map(()=>[0n,0n,0n]);
        for(const B of Blist){
          const r=Array(n).fill(0);
          for(const a of A)for(const b of B)r[add[a][b]]++;
          insist(r.reduce((a,b)=>a+b,0)===w*t,"count conservation");
          for(let h=0;h<n;h++)hist[h][r[0]*(t+1)+r[h]]++;
          for(let j=0;j<weightset.length;j++){
            const W=weightset[j],f=W.reduce((v,k)=>v+(r[k]%2),0),g=W.reduce((v,k)=>v+(r[k]===0),0);
            tot[j][0]+=Z(f);tot[j][1]+=Z(g);tot[j][2]+=Z(f*g);
          }
          cases++;
        }
        const den=bin(n,t),s0=Array(n).fill(0n);
        for(let h=0;h<n;h++){
          for(let u=0;u<=t;u++)for(let v=0;v<=t;v++){
            let n0=0n;
            for(let j=0;j<=Math.min(u,v);j++){
              n0+=bin(c[h],j)*bin(w-c[h],u-j)*bin(w-c[h],v-j)*bin(n-2*w+c[h],t-u-v+j);
            }
            insist(n0===hist[h][u*(t+1)+v],"exact pair");
            if((u%2)&&v===0)s0[h]+=n0;pairs++;
          }
          insist(hist[h].reduce((u,v)=>u+v,0n)===den,"pair normalizer");
        }
        let Nf=0n;for(let u=1;u<=t;u+=2)Nf+=bin(w,u)*bin(n-w,t-u);
        const Ng=bin(n-w,t);
        for(let j=0;j<WW.length;j++){
          const W=weightset[j],E=Z(W.length),T=tot[j];
          insist(T[0]===E*Nf&&T[1]===E*Ng,"exact first moments");
          const K=WW[j].reduce((u,v,h)=>u+Z(v)*s0[h],0n);
          insist(den*T[2]-T[0]*T[1]===den*K-E*E*Nf*Ng,"weighted covariance");contr++;
        }
      }
    }
    for(let h=1;h<n;h++){
      insist(overlapMom1[h]===Z(n)*bin(n-2,w-2),"first overlap moment");
      let m2=0n;
      for(let x=0;x<n;x++)for(let y=0;y<n;y++)if(y!==x){
        const k=new Set([x,add[x][h],y,add[y][h]]).size;
        m2+=bin(n-k,w-k);
      }
      insist(m2===overlapMom2[h],"second overlap moment");moments++;
    }
  }
}
for(let a=1;a<=5;a++)for(let b=1;b<=5;b++)for(let x=-3;x<=3;x++)for(let y=-3;y<=3;y++){
  const L=a*b*(x+y),B=b*a*a*x*y,lambda=a*b;
  const twiceD=-b*b*a*a*((x+y+x*y)**2-x*x-y*y);
  const twiceF=twiceD-2*L*B/b+2*lambda**2*x*y+2*(lambda**2+a**3*b)*x*y*(x+y);
  insist(twiceF===-(lambda**2)*x*x*y*y,"second coefficient");fourth++;
}
function parity(n,t,r){
  let v=1,u=1;
  for(let j=0;j<Math.min(t,r);j++){
    u*=-2*(t-j)*(r-j)/((j+1)*(n-j));v+=u;
  }
  return v;
}
const rat=(a,b)=>Number((a<<110n)/b)*2**-110;
const asym=[];
for(const n of [1024,4096,16384,65536]){
  const w=Math.sqrt(n),t=w,d=bin(n,w),M=parity(n,t,w);
  let cA=0,cB=0,T=0n,U=0n;
  for(let c=0;c<w;c++){
    const j=w-c,F=Z(n)*bin(w-1,j-1)*bin(n-w-1,j-1);
    insist(F%Z(j)===0n,"cycle-run count integral");
    const a=F/Z(j);cA+=rat(a,d)*parity(n,t,2*w-2*c);T+=a;
  }
  for(let j=0;j<=w/2;j++){
    const a=bin(n/2,j)*bin(n/2-j,w-2*j)*(2n**Z(w-2*j));
    cB+=rat(a,d)*parity(n,t,2*w-4*j);U+=a;
  }
  insist(T===d&&U===d,"overlap hist normalizes");
  asym.push([n,n*(cA-M*M),n*(cB-M*M)]);
}
const goal=4*Math.exp(-4),last=asym.at(-1);
insist(Math.abs(last[1]+goal)<0.0015&&Math.abs(last[2]-goal)<0.002,"opposite limiting covariance signs");
console.log("PASS subset samples and exact pair masses:",cases,pairs);
console.log("PASS conditional covariance, modular Fourier and overlap moments:",contr,fft,moments);
console.log("PASS second-coefficient cancellations:",fourth);
console.log("PASS synthetic scaled parity covariances: "+JSON.stringify(asym));

let birthday=0, triples=0;
function fall(n,k){let s=1n;for(let i=0;i<k;i++)s*=Z(n-i);return s;}
for(let n=3;n<=8;n++)for(let t=1;t<=6;t++){
  const h=Array(Math.floor(t/2)+1).fill(0n);
  let high=0;
  for(let i=0;i<n**t;i++){
    let z=i;const freq=Array(n).fill(0);
    for(let j=0;j<t;j++){freq[z%n]++;z=Math.floor(z/n);}
    if(freq.some(x=>x>=3)){high++;continue;}
    h[freq.filter(x=>x===2).length]++;
  }
  for(let j=0;j<h.length;j++){
    const v=fall(n,t-j)*fall(t,2*j);
    insist(h[j]*fall(j,j)*(2n**Z(j))===v,"occupancy law");birthday++;
  }
  insist(Z(high)*Z(n*n)<=bin(t,3)*Z(n)**Z(t),"triple union bound");triples++;
}
console.log("PASS birthday multiplicities and triple union:",birthday,triples);
