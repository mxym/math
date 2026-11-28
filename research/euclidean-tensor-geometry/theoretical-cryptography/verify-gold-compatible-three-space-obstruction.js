#!/usr/bin/env node
"use strict";

const ck=(p,s)=>{if(!p)throw Error(s);};
const encode=(i,j)=>i*256+j;
const a=(...ps)=>{
  const out=new Set();
  for(const p of ps)for(const e of p)out.has(e)?out.delete(e):out.add(e);
  return out;
};
const m=(...ps)=>ps.reduce((p,q)=>{
  const out=new Set();
  for(const e of p)for(const f of q){const z=e+f;out.has(z)?out.delete(z):out.add(z);}
  return out;
},new Set([0]));
const sq=p=>m(p,p);
const same=(p,q)=>p.size===q.size&&[...p].every(e=>q.has(e));
function g(a,b){for(;b;)[a,b]=[b,a%b];return a;}
const degree=p=>31-Math.clz32(p);
function rem(a,b){while(a&&degree(a)>=degree(b))a^=b<<(degree(a)-degree(b));return a;}
function pg(a,b){for(;b;)[a,b]=[b,rem(a,b)];return a;}
function primes(a){const x=[];for(let p=2;p*p<=a;p++)if(a%p===0){x.push(p);while(a%p===0)a/=p;}if(a>1)x.push(a);return x;}
function gf(n){
  const N=1<<n,L=N-1,tests=primes(n).map(p=>n/p);
  let mod;
  function mul(a,b){
    let s=0;
    while(b){if(b&1)s^=a;b>>>=1;a<<=1;if(a&N)a^=mod;}
    return s;
  }
  function pow(a,b){
    let s=1;for(;b;b>>>=1,a=mul(a,a))if(b&1)s=mul(s,a);return s;
  }
  for(mod=N+1;mod<2*N;mod+=2){
    let x=2,bad=false;
    for(let i=1;i<=n;i++){x=mul(x,x);if(tests.includes(i)&&pg(x^2,mod)!==1){bad=true;break;}}
    if(!bad&&x===2)break;
  }
  ck(mod<2*N,"irreducible exists");
  const fac=primes(L);
  let gen=2;while(fac.some(p=>pow(gen,L/p)===1))gen++;
  const E=new Int32Array(L),Log=new Int32Array(N);E[0]=1;Log.fill(-1);Log[1]=0;
  for(let j=1;j<L;j++){E[j]=mul(E[j-1],gen);ck(Log[E[j]]<0,"log table collision");Log[E[j]]=j;}
  const inv=x=>E[(L-Log[x])%L];
  const tr=x=>{let s=x;for(let j=1;j<n;j++){x=mul(x,x);s^=x;}ck(s===0||s===1,"trace field");return s;};
  return {N,L,E,Log,mul,inv,tr};
}
function main(){
  const one=new Set([0]),c=new Set([encode(1,0)]),d=new Set([encode(0,1)]);
  const s=a(c,one),aa=m(c,s),b=a(aa,one),S=a(c,m(s,d));
  const N=a(m(aa,c),m(sq(c),d),m(b,s,sq(d)),m(b,d,d,d));
  const G=a(m(b,sq(sq(d))),m(sq(b),sq(d)),m(aa,b,d),sq(aa));
  const P=a(sq(N),m(aa,S,N),sq(m(aa,S)),m(sq(aa),c,sq(d)));
  const Q=m(a(m(b,sq(d)),sq(c)),G);
  ck(same(P,Q),"formal Artin-Schreier identity");
  const out={identityTerms:P.size,lines:0,noncommon:0,traceCertificates:0,alternating:0};
  for(let n=3;n<=17;n+=2){
    const K=gf(n),{N,L,E,Log,mul,inv,tr}=K;
    function sumInverse(c,d){
      return 1^inv(c)^inv(d)^inv(1^c)^inv(1^d)^inv(c^d)^inv(1^c^d);
    }
    for(let k=1;k<n;k++)if(g(k,n)===1){
      const a=L-(1<<k)-1;
      const pi=t=>E[(a*Log[t])%L];
      for(let t=2;t<N;t++){
        const c=pi(t),d=pi(t^1);
        ck(c&&d&&c!==1&&d!==1&&c!==d,"distinct Gold images");
        if((c^d)!==1){
          ck(sumInverse(c,d)!==0,"nonline image cannot span zero reciprocal sum");out.noncommon++;
        }
        out.lines++;
      }
    }
    if(n<=9)for(let c=2;c<N;c++)for(let d=2;d<N;d++)if(d!==c&&d!==(c^1)&&sumInverse(c,d)===0){
      const S=c^mul(c^1,d);
      if(S){
        const r=mul(c,mul(mul(d,inv(S)),mul(d,inv(S))));
        ck(tr(r)===1,"trace certificate on a reciprocal-zero 3-space");
        out.traceCertificates++;
      }
    }
  }
  for(let mat=0;mat<1<<9;mat++){
    let good=true;
    for(let x=0;x<8;x++){
      let r=0;
      for(let i=0;i<3;i++)for(let j=0;j<3;j++)r^=((x>>i)&1)*((x>>j)&1)*((mat>>(3*i+j))&1);
      if(r){good=false;break;}
    }
    if(good)out.alternating++;
  }
  ck(out.alternating===8,"Walsh-lift dimension");
  console.log("PASS Gold rank-three Artin-Schreier checks:",JSON.stringify(out));
  return out;
}
main();
