#!/usr/bin/env node
"use strict";

const ck=(p,s)=>{if(!p)throw Error(s);};
const idx=n=>Array.from({length:n},(_,i)=>i),sum=a=>a.reduce((s,x)=>s+x,0n);
const uniq=a=>[...new Set(a)].sort((x,y)=>x-y);
function f4(a,b){let c=0;for(;b;b>>=1,a<<=1,(a&4)&&(a^=7))if(b&1)c^=a;return c;}
function local(p,e){
  const P=2**p,Q=P**e,add=(a,b)=>a^b,base=(a,j)=>(a>>(p*j))&(P-1);
  function mul(a,b){
    let c=0;for(let i=0;i<e;i++)for(let j=0;i+j<e;j++){
      const x=base(a,i),y=base(b,j),z=p===1?x*y:f4(x,y);
      c^=z<<(p*(i+j));
    }return c;
  }
  function val(a){if(!a)return e;let i=0;while(!base(a,i))i++;return i;}
  return {p,e,Q,add,mul,val,quot:(a,b)=>a>>(p*b),smaller:s=>local(p,s)};
}
function mixed(e){
  const Q=1<<e,add=(a,b)=>(a+b)%Q,mul=(a,b)=>(a*b)%Q;
  const val=a=>a?31-Math.clz32(a&-a):e;
  return {p:1,e,Q,add,mul,val,quot:(a,b)=>a>>b,smaller:s=>mixed(s)};
}
function* subgroups(R){
  const all=[[0]],seen=new Set(["0"]);
  for(let i=0;i<all.length;i++){
    const H=all[i];yield H;
    for(let x=1;x<R.Q;x++)if(!H.includes(x)){
      const W=new Set(H);let y=x;
      while(!W.has(y)){for(const z of H)W.add(R.add(z,y));y=R.add(y,x);}
      const a=uniq([...W]),key=a.join(",");
      if(!seen.has(key)){seen.add(key);all.push(a);}
    }
  }
}
function subring(W,A){
  const u=W.find(x=>A.val(x)===0);ck(u!==undefined,"normalized unit");
  const inv=idx(A.Q).find(x=>A.mul(u,x)===1);ck(inv!==undefined,"unit inverse");
  const S=W.map(x=>A.mul(inv,x)),set=new Set(S);
  if(!S.every(x=>S.every(y=>set.has(A.mul(x,y)))))return false;
  const ideals=S.map(x=>new Set(S.map(y=>A.mul(x,y))));
  return ideals.every(P=>ideals.every(Q=>[...P].every(x=>Q.has(x))||[...Q].every(x=>P.has(x))));
}
function quotient(V,R){
  const Qs=V.filter(Boolean);if(!Qs.length)return null;
  const a=Math.min(...Qs.map(x=>R.val(x)));if(2*a>=R.e)return null;
  const A=R.smaller(R.e-2*a);
  return {A,W:uniq(V.map(x=>R.quot(x,a)%A.Q)),a};
}
function direct(V,R){
  let D=0n,ordered=0;
  const lut=V.map(b=>V.map(x=>R.mul(b,x)));
  const bags=lut.map(row=>{const h=Array(R.Q).fill(0);for(const y of row)h[y]++;return h;});
  const supp=bags.map(h=>h.flatMap((v,x)=>v?[x]:[]));
  const neg=idx(R.Q).map(x=>idx(R.Q).find(y=>R.add(x,y)===0));
  for(let b=0;b<V.length;b++)for(let c=0;c<V.length;c++){
    let f=0,g=0;
    for(let j=0;j<V.length;j++)if(lut[b][j]===0&&lut[c][j]===0)f++;
    for(const x of supp[b])g+=bags[b][x]*bags[c][neg[x]];
    ck(V.length*f>=g,"pointwise Haar inequality");D+=BigInt(V.length*f-g);ordered++;
  }
  return {D,ordered};
}
function* compositions(n,k,h=[]){
  if(k===1){yield [...h,BigInt(n)];return;}
  for(let z=0;z<=n;z++)yield* compositions(n-z,k-1,[...h,BigInt(z)]);
}
const atoms=w=>w.flatMap((v,i)=>v?[i]:[]);
function conv(a,b,R){
  const c=Array(R.Q).fill(0n),A=atoms(a),B=atoms(b);
  for(const x of A)for(const y of B)c[R.add(x,y)]+=a[x]*b[y];
  return c;
}
function scale(a,b,R){
  const c=Array(R.Q).fill(0n);for(const x of atoms(a))c[R.mul(x,b)]+=a[x];return c;
}
function arbitraryTest(w,R,max){
  const den=sum(w),A=atoms(w),s=A.map(x=>scale(w,x,R)),initial=idx(R.Q).map(i=>i===0?1n:0n);
  for(let k=1;k<=max;k++){
    const K=2*(R.e+1),res=Array(K+1).fill(0n),Dk=den**BigInt(k-1);
    function rec(i,weight,cond,law){
      if(i===k){
        const a=sum(cond)*Dk,b=law[0];let u=a,v=b;
        for(let r=1;r<=K;r++,u*=a,v*=b)res[r]+=weight*(u-v);
        return;
      }
      for(let j=0;j<A.length;j++){
        const b=A[j],cond1=cond.map((v,x)=>R.mul(b,x)===0?v:0n);
        rec(i+1,weight*w[b],cond1,conv(law,s[j],R));
      }
    }
    rec(0,1n,w,initial);
    if(res.some(x=>x!==0n))return false;
  }
  return true;
}
function visible(w,R){
  const t=quotient(atoms(w),R);if(!t)return true;
  const {A,W,a}=t,u=Array(A.Q).fill(0n);
  for(const x of atoms(w))u[R.quot(x,a)%A.Q]+=w[x];
  const S=new Set(W);
  return S.has(0)&&W.every(x=>u[x]===u[0]&&W.every(y=>S.has(A.add(x,y))))&&subring(W,A);
}
function main(){
  const out={haarSubgroups:0,orderedPairs:0,strictGaps:0,arbitraryLaws:0,examples:0};
  for(const R of [local(1,3),local(1,4),local(2,2),local(2,3),mixed(3),mixed(4)]){
    for(const V of subgroups(R)){
      const q=quotient(V,R),st=!q||subring(q.W,q.A),{D,ordered}=direct(V,R);
      ck((D===0n)===st,"one-pair classification");
      if(D){
        out.strictGaps++;
        ck(D*BigInt(q.W.length)**3n>=BigInt(V.length)**4n,"gap uses visible rather than original subgroup");
      }
      out.haarSubgroups++;out.orderedPairs+=ordered;
    }
  }
  const R=local(2,2),V=[0,1,4,5,8,9,12,13],d=direct(V,R).D;
  ck(128n*d===3n*8n**4n,"explicit non-chain subring gap");out.examples++;
  const A=mixed(3),w=[0n,0n,1n,0n,1n,0n,0n,0n];
  ck(visible(w,A)&&arbitraryTest(w,A,8),"non-Haar fibers invisible after division");out.examples++;
  for(const A of [mixed(2),mixed(3),local(1,2)]){
    const D=A.Q===8?2:4;
    for(let d=1;d<=D;d++)for(const w of compositions(d,A.Q)){
      ck(arbitraryTest(w,A,8)===visible(w,A),"short-scope arbitrary-law fixture");
      out.arbitraryLaws++;
    }
  }
  console.log("PASS chain-ring iid width-symmetry checks:",JSON.stringify(out));
  return out;
}
main();
