#!/usr/bin/env node
"use strict";
function main() {
  const ok=(v)=>{if(!v)throw Error("exact check failed");};
  const range=k=>Array.from({length:k},(_,i)=>i);
  const gcdN=(a,b)=>{while(b)[a,b]=[b,a%b];return a;};
  const two=([i,j])=>i+":"+j;
  function plus(...terms) {
    const out=new Map();
    for(const L of terms)for(const u of L){const k=two(u);if(out.has(k))out.delete(k);else out.set(k,u);}
    return [...out.values()];
  }
  const prod=(L,R)=>plus(...L.flatMap(([i,j])=>R.map(([k,l])=>[[i+k,j+l]])));
  // Polynomial terms are represented by their exponents in t,s, with mod-two cancellation.
  const T=[[1,0]],S=[[0,1]],O=[[0,0]],U=prod(T,S),P=plus(O,T),Q=plus(O,S);
  const numerator=plus(prod(U,prod(P,Q)),prod(P,Q),U);
  const factored=prod(plus(U,T,O),plus(U,S,O));
  ok(numerator.map(two).sort().join(",")===factored.map(two).sort().join(","));
  const degree=x=>31-Math.clz32(x);
  function rem(a,b){const d=degree(b);while(a&&degree(a)>=d)a^=b<<(degree(a)-d);return a;}
  function gp(a,b){while(b)[a,b]=[b,rem(a,b)];return a;}
  function field(n) {
    const S=1<<n;
    function mul(P,x,y) {
      let a=0;
      while(y){if(y&1)a^=x;y>>>=1;x<<=1;if(x&S)x^=P;}
      return a;
    }
    function irred(P) {
      let x=2;
      for(let k=1;k<=n;k++){
        x=mul(P,x,x);
        if(2*k<=n&&gp(P,x^2)!==1)return false;
      }
      return x===2;
    }
    let P=S|1;
    while(P<2*S&&!irred(P))P+=2;
    ok(P<2*S);
    const mulF=(x,y)=>mul(P,x,y);
    function pow(x,e){
      let a=1;
      while(e){if(e%2)a=mulF(a,x);e=Math.floor(e/2);x=mulF(x,x);}
      return a;
    }
    return {S,P,mul:mulF,pow};
  }
  function primeDivs(m) {
    const out=[];
    for(let p=2;p*p<=m;p++)if(m%p===0){out.push(p);while(m%p===0)m/=p;}
    if(m>1)out.push(m);return out;
  }
  let ratios=0, exponents=0;
  const positive=[];
  for(let n=2;n<=17;n++){
    const {S,mul,pow}=field(n),N=S-1,D=primeDivs(N);
    let g=1;
    while(!D.every(p=>pow(g,N/p)!==1))g++;
    ok(g<S);
    const E=new Int32Array(N),L=new Int32Array(S);
    E[0]=1;
    for(let i=1;i<N;i++)E[i]=mul(E[i-1],g);
    for(let i=0;i<N;i++)L[E[i]]=i;
    const sub=range(S).map(t=>n%3===0&&pow(t,8)===t);
    for(let k=1;k<n;k++)if(gcdN(k,n)===1){
      const d=(1<<k)+1;
      const pi=t=>t===0?0:E[(L[t]*(N-(d%N)))%N];
      let c=0;
      for(let t=2;t<S;t++) {
        const s=E[(L[t]*(1<<k))%N], u=mul(t,s);
        const pass=(1^pi(t)^pi(t^1))===0;
        ok(pass===((u^t^1)===0||(u^s^1)===0));
        ok(pass===sub[t]);
        if(pass)c++;
        ratios++;
      }
      ok(c===(n%3===0?6:0));
      if(c&&k===1)positive.push([n,N,2*N]);
      exponents++;
    }
  }

  const parity=x=>{let s=0;while(x){s^=1;x&=x-1;}return s;};
  function planes(N){
    const P=[];
    for(let a=1;a<N;a++)for(let b=a+1;b<N;b++)if((a^b)>b)P.push([0,a,b,a^b]);
    return P;
  }
  function orth(F){
    const N=F.length, pi=[0];
    for(let a=1;a<N;a++){
      const D=range(N).map(x=>F[x]^F[x^a]^F[0]^F[a]);
      if(new Set(D).size!==N/2)return null;
      const o=range(N-1).map(b=>b+1).filter(b=>D.every(v=>parity(b&v)===0));
      ok(o.length===1);
      pi.push(o[0]);
    }
    return pi;
  }
  function walsh(F,a,b){
    return range(F.length).reduce((s,x)=>s+1-2*parity((x&a)^(F[x]&b)),0);
  }
  let functions=0, subspaceCandidates=0, eligible=0, spaceCount=0;
  function checkSmall(F){
    const pi=orth(F);
    if(!pi)return;
    const N=F.length, P=planes(N), W=range(N).map(b=>range(N).map(a=>walsh(F,a,b)));
    for(const A of P){
      const valid=(pi[A[1]]^pi[A[2]]^pi[A[3]])===0;
      if(valid)eligible++;
      const image=A.slice(1).map(x=>pi[x]).sort((x,y)=>x-y).join(",");
      for(const H of P){
        let actual=0;
        for(let z=0;z<16;z++){
          let yes=true;
          for(let b=1;b<=3&&yes;b++){
            // First-axis restriction of a covector on the chosen A basis.
            const u=parity(z&((b&1?1:0)|(b&2?4:0)));
            const v=parity(z&((b&1?2:0)|(b&2?8:0)));
            for(let a=0;a<N;a++){
              if(parity(a&A[1])===u&&parity(a&A[2])===v&&W[H[b]][a]!==0){yes=false;break;}
            }
          }
          if(yes)actual++;
          subspaceCandidates++;
        }
        const expected=2*Number(valid&&H.slice(1).join(",")===image);
        ok(actual===expected);
        spaceCount+=actual;
      }
    }
    functions++;
  }
  for(let code=0;code<512;code++) {
    const F=range(8).map(x=>{
      let z=0;
      if((x&3)===3)z^=code&7;
      if((x&5)===5)z^=(code>>3)&7;
      if((x&6)===6)z^=(code>>6)&7;
      return z;
    });
    checkSmall(F);
  }
  // Independent Walsh verification for examples not confined to one affine offset.
  for(const n of [2,3,4]){
    const {S,pow}=field(n);
    for(const k of [1,n-1])for(const c of [0,1,3]) {
      const F=range(S).map(x=>pow(x,(1<<k)+1)^(x&c)^1);
      ok(!!orth(F));checkSmall(F);
    }
  }
  ok(spaceCount===2*eligible);
  return {ratios,exponents,positive,functions,subspaceCandidates,eligible,spaceCount};
}
if(typeof process!=="undefined"&&typeof console!=="undefined")
  console.log("PASS",JSON.stringify(main()));
