#!/usr/bin/env node
"use strict";
// Finite checks on synthetic permutations. No interfaces or external targets.
function ok(x,s){if(!x)throw new Error(s);}
const rg=n=>Array.from({length:n},(_,i)=>i);
function* perms(a,i=0){
  if(i===a.length){yield a.slice();return;}
  for(let j=i;j<a.length;j++){[a[i],a[j]]=[a[j],a[i]];yield* perms(a,i+1);[a[i],a[j]]=[a[j],a[i]];}
}
function* product(A,n,p=[]){
  if(!n){yield p;return;}
  for(let a of A)yield* product(A,n-1,[...p,a]);
}
function pop(x){let n=0;while(x){x&=x-1;n++;}return n;}
function cover(T,d,mask){
  const ints=[];
  for(let i=1;i<=T;i++){
    let u=i;while(u>0&&u>i-d&&mask>>(u-1)&1)--u;
    ints.push([u,Math.min(T,i+d)]);
  }
  let end=d, chosen=[];
  while(end<T){
    let j=-1;for(let i=0;i<T;i++)if(ints[i][0]<=end&&ints[i][1]>end&&(j<0||ints[i][1]>ints[j][1]))j=i;
    ok(j>=0,"interval continuation");chosen.push(j+1);end=ints[j][1];
  }
  return [chosen,ints];
}
let coverTests=0;
for(let T=2;T<=8;T++)for(let d=1;d<T;d++)for(let m=0;m<1<<T;m++){
  const [ch,I]=cover(T,d,m);let exact=T;
  // Independent simulation: choose initial seed vertices, propagate simultaneously.
  for(let s=0;s<1<<T;s++)if(pop(s)<exact){
    let V=(s<<1)|1,E=0;
    for(let r=0;r<d;r++){
      let w=V;
      for(let j=0;j<T;j++)if((V>>j&1)||((m>>j&1)&&(V>>(j+1)&1))){E|=1<<j;w|=(3<<j);}
      V=w;
    }
    if(E===(1<<T)-1)exact=pop(s);
  }
  ok(exact===ch.length,"greedy equals minimal seed simulation");
  if(!m)ok(exact===Math.ceil(T/d)-1,"forward closed form");
  if(m===(1<<T)-1)ok(exact===Math.ceil((T-d)/(2*d)),"bidirectional closed form");
  ++coverTests;
}
const N=4, all=[...perms(rg(N))], T=3;
function paths(P,starts){
  const xs=[starts];for(let f of P)xs.push(xs.at(-1).map(x=>f[x]));return xs;
}
function fact(n){let v=1;for(let i=1;i<=n;i++)v*=i;return v;}
function C(n,k){return k>n?0:fact(n)/(fact(k)*fact(n-k));}
function query(P,[j,rev,x]){
  const a=rev?P[j].indexOf(x):x;return [j,a,P[j][a]];
}
const schedules=[
 [[0,0,0]],[[1,1,3]],
 [[0,1,1],[2,0,0]],[[0,0,0],[1,1,2]],
 [[1,0,1],[1,1,3]],[[0,1,1],[1,0,0],[2,1,2]],
 [[0,0,0],[0,0,1],[2,1,1],[2,1,2]]
];
function countHist(h,s,q,mark){
  const starts=rg(s), group=new Map;
  for(const P of product(all,T)){
    const X=paths(P,starts), ans=q.map(x=>query(P,x));
    const tag=ans.map(([j,a,b])=>{
      const i=X[j].indexOf(a);
      return i>=0&&i<h?i:-1;
    });
    const key=JSON.stringify(mark?[ans,tag]:ans);
    if(!group.has(key))group.set(key,{ans,tag,comps:[],tot:0,states:new Map});
    const data=group.get(key);data.tot++;data.comps.push([P,X]);
    const code=JSON.stringify(X.slice(1).map(x=>x.slice(0,h)));
    data.states.set(code,(data.states.get(code)||0)+1);
  }
  return group;
}
let post=0, full=0, conditioned=0, factors=0;
for(let q of schedules){
  const G=countHist(1,1,q,false);
  for(const data of G.values()){
    let vec=rg(N).map(i=>i===0?1:0), norm=1;
    for(let j=0;j<T;j++){
      const partial=new Map(data.ans.filter(x=>x[0]===j).map(([,a,b])=>[a,b])), used=[...partial.values()];
      const n=N-partial.size, nxt=rg(N).map(()=>0);norm*=fact(n);
      for(let i=0;i<N;i++)for(let b=0;b<N;b++){
        if(partial.has(i)){if(partial.get(i)===b)nxt[b]+=vec[i]*fact(n);}
        else if(!used.includes(b))nxt[b]+=vec[i]*fact(n-1);
      }
      vec=nxt;
    }
    const hist=rg(N).map(()=>0);
    for(const [P,X] of data.comps)hist[X[T][0]]++;
    ok(norm===data.tot&&vec.every((v,i)=>v===hist[i]),"partial-bijection posterior");
    ++post;
  }
}
for(let q of schedules.slice(0,5)){
  const G=countHist(2,2,q,false);
  for(const data of G.values()){
    const complete=rg(2).filter(i=>{
      let x=i;
      for(let j=0;j<T;j++){
        const f=data.ans.find(([k,a])=>k===j&&a===x);
        if(!f)return false;x=f[2];
      }
      return true;
    }).length;
    const hist=new Map;
    for(const [P,X] of data.comps){const z=X[T].join(",");hist.set(z,(hist.get(z)||0)+1);}
    const W=N-q.length-2+1;
    ok(Math.max(...hist.values())*(W**(2-complete))<=data.tot,"multiple endpoint guessing bound");
    ++full;
  }
}
for(let h of [1,2])for(let q of schedules.slice(0,6)){
  const G=countHist(h,h,q,true);
  const ordered=[...perms(rg(N))].map(x=>x.slice(0,h));
  const allTuples=[...new Map(ordered.map(x=>[x.join(","),x])).values()];
  for(const data of G.values()){
    function legal(X){
      return data.ans.every(([j,a,b],i)=>{
        const u=X[j].indexOf(a), v=X[j+1].indexOf(b);
        return u===data.tag[i]&&v===data.tag[i];
      });
    }
    let allowable=0;
    for(let X of product(allTuples,T)){
      if(!legal([rg(h),...X]))continue;
      ++allowable;ok(data.states.has(JSON.stringify(X)),"marked compatibility");
    }
    ok(allowable===data.states.size&&[...data.states.values()].every(x=>x*allowable===data.tot),"marked conditional uniformity");
    ++conditioned;
    const requests=[[1,0],[1,2],[2,0],[2,3],[3,1]], known=new Set;
    for(let i=0;i<data.ans.length;i++)if(data.tag[i]>=0){
      const [j,a,b]=data.ans[i];known.add(j+","+a);known.add((j+1)+","+b);
    }
    const hist=rg(requests.length+1).map(()=>0);
    for(const code of data.states.keys()){
      const v=[rg(h),...JSON.parse(code)];
      hist[requests.filter(([j,a])=>!known.has(j+","+a)&&v[j].includes(a)).length]++;
    }
    const W=N-q.length-h+1;
    if(W>=1)for(let k=1;k<=requests.length;k++){
       const M=hist.reduce((x,n,j)=>x+n*C(j,k),0);
       ok(M*W**k<=allowable*C(requests.length,k)*h**k,"one-round marked factorial bound");++factors;
    }
  }
}
const small=[...perms(rg(3))];
let pieces=0;
for(const m of [0,3,5,15])for(const d of [1,2,3]){
  const [cc,I]=cover(4,d,m), k=cc.length;let hits=0,n=0;
  for(const P of product(small,4)){
    n++;
    const X=paths(P,[0,1]), hit=cc.every(i=>X[i].every(x=>x<2));
    if(!hit)continue;
    ++hits;
    let e=0;
    // Construct only a synthetic set of actual edges recorded at the selected centers.
    for(let i=0;i<d;i++)e|=1<<i;
    for(let i of cc)for(let j=I[i-1][0];j<I[i-1][1];j++)e|=1<<j;
    ok(e===15,"cover records all edges when chosen labels hit");
  }
  ok(hits*3**k===n,"exact ordered-subset witness probability");++pieces;
}
let advice=0;
for(let n=2;n<=5;n++)for(const w of product([0,1,2],n))for(let s=1;s<=n;s++){
  let v=0;for(const x of perms(rg(n)))v+=x.slice(0,s).reduce((p,j)=>p*w[j],1);
  const rhs=Math.max(0,w.reduce((a,b)=>a+b,0)-2*(s-1));
  ok(v*n**s>=fact(n)*rhs**s,"without-replacement advice reduction");++advice;
}
console.log("PASS interval covers / matrix posteriors / endpoint bounds =",coverTests,post,full);
console.log("PASS marked completions / factorial bounds / exact witness / advice averages =",conditioned,factors,pieces,advice);
