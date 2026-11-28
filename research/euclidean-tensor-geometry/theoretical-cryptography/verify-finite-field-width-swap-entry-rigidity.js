#!/usr/bin/env node
"use strict";

const ck=(p,s)=>{if(!p)throw Error(s);};
const idx=n=>Array.from({length:n},(_,i)=>i);
const sum=a=>a.reduce((s,x)=>s+x,0n);
const sq=x=>x*x;
function field(q){
  const binary=[4,8,16].includes(q),p=binary?2:q,mod={4:7,8:11,16:19}[q];
  const add=binary ? (a,b)=>a^b : (a,b)=>(a+b)%q;
  const mul=binary ? (a,b)=>{let c=0;for(;b;b>>=1,a<<=1,(a&q)&&(a^=mod))if(b&1)c^=a;return c;} : (a,b)=>(a*b)%q;
  const neg=a=>binary?a:(q-a)%q,elems=idx(q);
  const inverse=elems.map(x=>x?elems.find(y=>mul(x,y)===1):0);
  ck(inverse.every((v,x)=>!x||v!==undefined),"selected field is a field");
  return {q,p,add,mul,neg,elems,inverse};
}
function* compositions(n,k,h=[]){
  if(k===1){yield [...h,BigInt(n)];return;}
  for(let z=0;z<=n;z++)yield* compositions(n-z,k-1,[...h,BigInt(z)]);
}
const atoms=w=>w.flatMap((v,i)=>v?[i]:[]);
function conv(a,b,F){
  const c=Array(F.q).fill(0n),A=atoms(a),B=atoms(b);
  for(const x of A)for(const y of B)c[F.add(x,y)]+=a[x]*b[y];
  return c;
}
const basis=(q,v=0)=>idx(q).map(i=>i===v?1n:0n);
function scale(a,v,F){
  const b=Array(F.q).fill(0n);
  for(const x of atoms(a))b[F.mul(v,x)]+=a[x];
  return b;
}
function classOf(w,F,additive){
  const A=atoms(w);
  if(A.length===1)return A[0]===0;
  if(!w[0]||A.some(x=>w[x]!==w[0]))return false;
  const V=A.map(x=>F.mul(F.inverse[A[1]],x)),has=new Set(V);
  return V.every(x=>V.every(y=>has.has(F.mul(x,y))&&(!additive||has.has(F.add(x,y)))));
}
function thin(w,F,max){
  const den=sum(w), A=atoms(w).filter(x=>x!==0), rows=A.map(x=>scale(w,x,F));
  if(!A.length)return true;
  function test(first,lev,law,target){
    if(lev>max)return true;
    for(let s=first;s<rows.length;s++){
      const v=conv(law,rows[s],F);
      if(v[0]!==target||!test(s,lev+1,v,target*den))return false;
    }
    return true;
  }
  return test(0,1,basis(F.q),w[0]);
}
function primeOne(w,F){
  const den=sum(w),z=w[0],p=Array(F.q).fill(0n);
  for(const x of atoms(w))for(const y of atoms(w))p[F.mul(x,y)]+=w[x]*w[y];
  let u=basis(F.q);
  for(let k=1;k<=F.q;k++){
    u=conv(u,p,F);
    if(u[0]!==den**BigInt(k-1)*(z*den**BigInt(k)+(den-z)*z**BigInt(k)))return false;
  }
  return true;
}
function main(){
  const out={exactLaws:0,primeOne:0,widthTwo:0,widthThree:0,varianceIdentities:0,counterexamples:0};
  for(const q of [2,3,4,5,7,8,16]){
    const F=field(q),denMax=q>=8?3:5;
    for(let d=1;d<=denMax;d++)for(const w of compositions(d,q)){
      const sym=F.elems.every(x=>w[x]===w[F.neg(x)]),exact=classOf(w,F,true);
      if(q<=8){
        ck(thin(w,F,q)===exact,"general exact thin test");
        out.exactLaws++;
      }
      if(q===F.p){
        ck(primeOne(w,F)===exact,"prime-field initial width one");out.primeOne++;
      }
      if(sym){
        ck(thin(w,F,2)===classOf(w,F,false),"symmetric width-two frontier");out.widthTwo++;
        ck(thin(w,F,3)===exact,"symmetric width-three characterization");out.widthThree++;
      }
    }
  }
  for(const q of [2,3,4,5]){
    const F=field(q);
    for(const w of compositions(3,q))for(const k of [2,3]){
      const den=sum(w), z=w[0], fixed=den**BigInt(k), supp=atoms(w);
      let L=0n,P1=0n,P2=0n;
      function run(lev,law,weight,nz){
        if(lev===k){
          const p=law[0];
          P1+=weight*p*fixed; P2+=weight*p*p;
          if(nz)L+=weight*(p-z*den**BigInt(k-1))**2n;
          return;
        }
        for(const b of supp)run(lev+1,conv(law,scale(w,b,F),F),weight*w[b],nz||b!==0);
      }
      run(0,basis(q),1n,false);
      const ideal1=(z**BigInt(k)*den+(fixed-z**BigInt(k))*z)*(fixed*fixed/den);
      const ideal2=(z**BigInt(k)*den**2n+(fixed-z**BigInt(k))*z**2n)*(fixed*fixed/den**2n);
      ck(den*L===den*(P2-ideal2)-2n*z*(P1-ideal1),"conditional variance identity");
      out.varianceIdentities++;
    }
  }
  const F=field(7),w=[1n,1n,0n,0n,0n,0n,1n];
  ck(thin(w,F,2)&&!thin(w,F,3)&&conv(conv(w,w,F),w,F)[0]===7n,"symmetric width-two exception");
  out.counterexamples++;
  for(const p of [2,3,5,7]){
    const fp=field(p),u=basis(p,1);
    ck(thin(u,fp,p-1)&&!thin(u,fp,p),"deterministic non-symmetric lower width");
    out.counterexamples++;
  }
  console.log("PASS width-swap iid rigidity checks:",JSON.stringify(out));
  return out;
}
main();
