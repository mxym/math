#!/usr/bin/env node
'use strict';
// Exhaustive finite certificate in dimension 10; no packages.
const assert=(b,msg)=>{if (!b) throw Error(msg)};
const bits=x=>{let w=0;for(;x;x&=x-1)w++;return w};
const dot=(x,y)=>bits(x&y)&1;
const code=p=>p.reduce((s,x,i)=>s+(x<<(3*i)),0);
const fact=[1];for(let a=1;a<=8;a++)fact.push(a*fact.at(-1));
function allPerms(n){
  const out=[],a=[];
  function visit(mask){
    if(a.length===n){out.push(a.slice());return}
    for(let i=0;i<n;i++)if(!(mask>>i&1)){a.push(i);visit(mask|(1<<i));a.pop()}
  }
  visit(0);return out;
}
const perms=allPerms(8),pindex=new Map(perms.map((p,i)=>[code(p),i]));
const odd=p=>p.reduce((s,x,i)=>s^p.slice(0,i).reduce((a,y)=>a^(y>x),0),0);
const signs=Uint8Array.from(perms.map(odd));
const edges=[],eIndex=Array.from({length:8},()=>Array(8).fill(-1));
for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){
  eIndex[i][j]=eIndex[j][i]=edges.length;edges.push([i,j]);
}
const edgeMap=Uint8Array.from(perms.flatMap(p=>edges.map(([i,j])=>eIndex[p[i]][p[j]])));
const phiQ=a=>((a&1)*(a>>5&1))^((a>>1&1)*(a>>4&1))^((a>>2&1)*(a>>3&1));
const even8=Array.from({length:128},(_,i)=>i).filter(i=>bits(i)%2===0);
const hq=x=>(bits(x)>>1)&1;
let pool=even8,hbasis=new Array(6).fill(0);
for(let k=0;k<3;k++){
  const x=pool.find(z=>z&&!hq(z)),y=pool.find(z=>!hq(z)&&dot(x,z));
  assert(x&&y,'split Pfaffian hyperbolic pairs');
  hbasis[k]=x;hbasis[5-k]=y;
  pool=pool.filter(z=>!dot(x,z)&&!dot(y,z));
}
const toEven=Array.from({length:64},(_,m)=>hbasis.reduce((s,x,i)=>s^(m>>i&1?x:0),0));
const fromEven=new Map(toEven.map((p,i)=>[p,i]));
assert(fromEven.size===64&&toEven.every((x,i)=>phiQ(i)===hq(x)),'explicit split isometry');
const norm8=x=>x&128?x^255:x;
const polar=edges.map(([i,j])=>fromEven.get(norm8((1<<i)|(1<<j))));
const eOfPolar=new Map(polar.map((p,i)=>[p,i]));
assert(eOfPolar.size===28&&polar.every(phiQ),'alternating nonsingular matrices = 28 edges');
const bp=(x,y)=>phiQ(x^y)^phiQ(x)^phiQ(y);
const orth=polar.map(a=>Array.from({length:64},(_,j)=>j).reduce((s,x)=>
  x&&!phiQ(x)&&!bp(x,a)?s|(1n<<BigInt(x)):s,0n));
function maskMat(m){
  const rr=[0,0,0,0], es=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
  es.forEach(([i,j],k)=>{if(m>>k&1){rr[i]|=1<<j;rr[j]|=1<<i}});
  return rr;
}
const pMat=Array.from({length:64},(_,i)=>maskMat(i));
const times=(rows,x)=>rows.reduce((s,r,i)=>s|(dot(r,x)<<i),0);
const rowPairs=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const gl3=[],gl4Map=new Map();
function invertibles(n,f) {
  const col=[], vals=[0];
  function go(){
    if(col.length===n){f(col,vals);return}
    for(let z=1;z<1<<n;z++)if(!vals.includes(z)){
      const len=vals.length;col.push(z);
      for(let i=0;i<len;i++)vals.push(vals[i]^z);
      go();vals.length=len;col.pop();
    }
  }
  go();
}
invertibles(3,(c,tab)=>{gl3.push(tab.slice())});
const aff=[];
for(const x of gl3)for(let o=0;o<8;o++){
  const p=x.map(v=>v^o), inv=Array(8);
  p.forEach((i,j)=>{inv[i]=j});aff.push({p,inv});
}
assert(gl3.length===168&&aff.length===1344,'affine label permutations');
function inducedPerm(ep){
  const p=[];
  for(let i=0;i<8;i++){
    const a=(i+1)%8,b=(i+2)%8;
    p.push(edges[ep[eIndex[i][a]]].find(x=>edges[ep[eIndex[i][b]]].includes(x)));
  }
  assert(p.every((v,i)=>v!==undefined&&p.indexOf(v)===i)&&
    edges.every(([i,j],e)=>eIndex[p[i]][p[j]]===ep[e]),'edge action reconstructs point permutation');
  return p;
}
invertibles(4,(columns,tab)=>{
  // Here columns form M^{-1}, and inverse[vector] is M[vector].
  const inverse=Array(16);tab.forEach((v,i)=>{inverse[v]=i});
  const ep=polar.map(P=>{
    const row=pMat[P],im=columns.map(c=>times(row,c));
    const a=rowPairs.reduce((s,[i,j],k)=>s|(dot(columns[i],im[j])<<k),0);
    return eOfPolar.get(a);
  });
  const p=inducedPerm(ep),i=pindex.get(code(p));
  assert(signs[i]===0&&!gl4Map.has(i),'inverse congruence acts faithfully as A8');
  gl4Map.set(i,inverse);
});
assert(gl4Map.size===20160,'GL4 congruence order');
const involute=a=>((a&1)<<5)|((a&2)<<3)|((a&4)<<1)|((a&8)>>1)|((a&16)>>3)|((a&32)>>5);
const ip=inducedPerm(polar.map(a=>eOfPolar.get(involute(a))));
assert(odd(ip)===1&&ip.every((v,i)=>ip[v]===i)&&polar.every(a=>
  Array.from({length:16},(_,x)=>times(pMat[involute(a)],times(pMat[a],x))).every((x,i)=>x===i)),'odd inversion lift and point action');
const matMap=perms.map((p,i)=>signs[i]?gl4Map.get(pindex.get(code(ip.map(v=>p[v])))):gl4Map.get(i));
assert(matMap.every(m=>m&&m.length===16),'all linear transport tables');
const isAff=new Uint8Array(1<<24), labelReps=[];
for(const p of perms)if(!isAff[code(p)]){
  labelReps.push(p);
  for(const a of aff)isAff[code(a.p.map(i=>p[i]))]=1;
}
assert(labelReps.length===30,'S8 modulo AGL3');
const arrangeCache=new Map();
function arrangements(ww){
  const which=ww.join(','),cached=arrangeCache.get(which);if(cached)return cached;
  const colors=ww.flatMap((x,i)=>Array(x).fill(i)), index=new Map(), items=[];
  for(const p of labelReps){
    const seq=p.map(c=>colors[c]);if(index.has(code(seq)))continue;
    const item={seq,trans:new Map()};
    for(let i=0;i<aff.length;i++){
      const h=code(aff[i].p.map(v=>seq[v]));
      if(!item.trans.has(h))item.trans.set(h,[]);
      item.trans.get(h).push(i);
      assert(!index.has(h)||index.get(h)===items.length,'disjoint AGL3 orbits');
      index.set(h,items.length);
    }
    items.push(item);
  }
  const z=fact[8]/ww.reduce((s,w)=>s*fact[w],1);
  assert(index.size===z,'all multiset label arrangements covered by 30 cosets');
  const out={items,index};arrangeCache.set(which,out);return out;
}
function degreeRows(frame){
  const B=new Uint16Array(16);
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){
    const need=(i?1<<(i-1):0)|(j?1<<(j-1):0);
    let s=0;for(let v=0;v<8;v++)if((v&need)===need)s^=frame[v];
    pMat[s].forEach((r,k)=>{B[4*i+k]|=r<<(4*j)});
  }
  return B;
}
function kernel(rows){
  rows=Array.from(rows);const piv=[];let r=0;
  for(let k=0;k<16;k++){
    const i=rows.findIndex((x,i)=>i>=r&&(x>>k&1));if(i<0)continue;
    [rows[r],rows[i]]=[rows[i],rows[r]];
    for(let j=0;j<16;j++)if(r!==j&&(rows[j]>>k&1))rows[j]^=rows[r];
    r++;piv.push(k);
  }
  const basis=[];
  for(let i=0;i<16;i++)if(!piv.includes(i)){
    let v=1<<i;
    piv.forEach((j,k)=>{if(rows[k]>>i&1)v|=1<<j});
    basis.push(v);
  }
  return basis;
}
function rank(vs){
  const basis=new Uint16Array(16);let r=0;
  for(let x of vs){while(x){
    const i=31-Math.clz32(x);
    if(!basis[i]){basis[i]=x;r++;break}
    x^=basis[i];
  }}
  return r;
}
const evalT=(t,v)=>(t&15)^((v&1)?(t>>4&15):0)^((v&2)?(t>>8&15):0)^((v&4)?(t>>12&15):0);
function moveT(t,frame,p,affid){
  const inv=aff[affid].inv,M=matMap[p],o=signs[p];
  const image=v=>{
    const u=inv[v], x=evalT(t,u);
    return M[o?times(pMat[frame[u]],x):x];
  };
  const a=image(0);
  return a|((a^image(1))<<4)|((a^image(2))<<8)|((a^image(4))<<12);
}
function checkMove(t,t1,frame,p,affid){
  const M=matMap[p],o=signs[p];
  return aff[affid].p.every((v,i)=>evalT(t1,v)===M[o?times(pMat[frame[i]],evalT(t,i)):evalT(t,i)]);
}

const adjacency=[];
for(let i=0;i<7;i++){
  const p=Array.from({length:8},(_,j)=>j);[p[i],p[i+1]]=[p[i+1],p[i]];
  const j=pindex.get(code(p)),tab=[];
  for(let off=0;off<28;off+=7){
    const K=new Uint32Array(128);
    for(let x=1;x<128;x++){
      const low=x&-x,bit=31-Math.clz32(low);
      K[x]=K[x^low]|(1<<edgeMap[28*j+off+bit]);
    }
    tab.push(K);
  }
  adjacency.push(tab);
}
const visited=new Uint32Array(1<<23);
const seen=x=>(visited[x>>>5]>>>(x&31))&1;
const mark=x=>{visited[x>>>5]|=1<<(x&31)};
function supportOrbit(x){
  const queue=[x];mark(x);
  for(let i=0;i<queue.length;i++){
    const u=queue[i];
    for(const T of adjacency){
      const v=T[0][u&127]|T[1][u>>7&127]|T[2][u>>14&127]|T[3][u>>21&127];
      if(!seen(v)){mark(v);queue.push(v)}
    }
  }
  return queue.length;
}
function supportAuto(mask,es){
  const A=[];
  for(let p=0;p<perms.length;p++) {
    const off=p*28;
    if (!es.every(e=>mask>>edgeMap[off+e]&1))continue;
    A.push({p,pi:es.map(e=>es.indexOf(edgeMap[off+e]))});
  }
  return A;
}
function compositions(n,k){
  const out=[],x=[];
  function gen(left,more){
    if(more===1){out.push([...x,left]);return}
    for(let u=1;u<=left-more+1;u++){x.push(u);gen(left-u,more-1);x.pop()}
  }
  gen(n,k);return out;
}
const stats={
  simpleTypes:[0,0,0,0,0,0,0,0,0],rawSupport:[0,0,0,0,0,0,0,0,0],weightedTypes:0,goodWeights:0,
  splitWeights:0, framesRaw:0, pairsRaw:0, maxEA:0,maxHit:0,
  ea:{f:0,c:0,fr:0,pr:0,r:{},h:{}}, dual:{f:0,c:0,fr:0,pr:0,r:{},h:{}}
};
function getStab(A,ar,es,which,evenOnly,frame,ker,ww){
  let F=0,sz=0;
  const self=ar.items[which];
  const ind=[0];for(let j=0;j<ker.length;j++){const len=ind.length;for(let i=0;i<len;i++)ind.push(ind[i]^ker[j])}
  const idx=new Map(ind.map((x,i)=>[x,i])),parent=ind.map((_,i)=>i);
  function root(i){while(parent[i]!==i){parent[i]=parent[parent[i]];i=parent[i]}return i}
  for(const {p,pi} of A)if(!(evenOnly&&signs[p])){
    const t=code(self.seq.map(x=>pi[x])),ts=self.trans.get(t);
    if(ts===undefined)continue;
    for(const li of ts){
      sz++;
      assert(aff[li].p.every((v,i)=>es[self.seq[v]]===edgeMap[28*p+es[self.seq[i]]]),'exact stabilizer orientation');
      const transform=ker.map(x=>{
        const y=moveT(x,frame,p,li);
        assert(checkMove(x,y,frame,p,li),'whole affine array rather than merely section');
        return y;
      });
      F+=1<<(ker.length-rank(transform.map((x,i)=>x^ker[i])));
      const images=[0];for(let j=0;j<transform.length;j++){
        const len=images.length;for(let i=0;i<len;i++)images.push(images[i]^transform[j]);
      }
      for(let j=0;j<images.length;j++){
        const target=idx.get(images[j]);assert(target!==undefined,'every transport preserves radical');
        parent[root(j)]=root(target);
      }
    }
  }
  assert(sz&&F%sz===0,'Burnside integer');
  const matCount=new Set(ind.map((_,i)=>root(i))).size;
  assert(matCount===F/sz,'point fixed-count sum independently matches literal vector orbit union');
  return {count:1+F/sz,sz,F};
}
function isAdmissible(ww,es){
  let xo=0, bad=~0n;
  for(let i=0;i<ww.length;i++){
    if(ww[i]&1)xo^=polar[es[i]];
    bad&=orth[es[i]];
  }
  const AA=Array.from({length:8},(_,i)=>1<<i);
  let dpar=0;
  for(let i=0;i<ww.length;i++){
    const [a,b]=edges[es[i]];
    AA[a]|=1<<b;AA[b]|=1<<a;
    if(ww[i]&1)dpar^=(1<<a)|(1<<b);
  }
  let left=255,sums=1;
  while(left){
    let comp=left&-left;
    while(true){
      const n=AA.reduce((s,r,i)=>s|(comp>>i&1?r:0),comp);
      if(comp===n)break;comp=n;
    }
    left^=comp;sums|=sums<<bits(comp);
  }
  const allowed=dpar!==0&&dpar!==255&&!(sums>>4&1);
  assert(allowed===(xo!==0&&bad===0n),'independent graph degree and four-component-cut criterion');
  return allowed;
}
function countTypes(A,ar,es,ww,evenOnly,copy,decored){
  const known=new Set(),T=evenOnly?stats.ea:stats.dual,group=(evenOnly?20160:40320)*1344;
  for(let i=0;i<ar.items.length;i++) {
    if(known.has(i))continue;
    const self=ar.items[i],frame=self.seq.map(x=>polar[es[x]]);
    for(const {p,pi} of A)if(!(evenOnly&&signs[p])){
      const j=ar.index.get(code(self.seq.map(x=>pi[x])));
      assert(j!==undefined,'permute equal-multiplicity colors');
      known.add(j);
    }
    const ker=decored[i],r=ker.length;
    assert(r<=8&&(r&1)===0,'sharp rank suite');
    const {count,sz}=getStab(A,ar,es,i,evenOnly,frame,ker,ww);
    assert(group%sz===0,'orbit-stabilizer integer');
    T.f+=copy;T.c+=copy*count;T.fr+=copy*group/sz;
    T.pr+=copy*(group/sz)*(1<<r);
    T.r[r]=(T.r[r]??0)+copy;
    T.h[r]=(T.h[r]??0)+copy*count;
    if(evenOnly){
      if(count>stats.maxEA){
        stats.maxEA=count;stats.maxHit=0;stats.example={frame,rank:16-r,stabilizer:sz,multiplicities:ww};
      }
      if(count===stats.maxEA)stats.maxHit+=copy;
    }
  }
}
function analyze(mask,k,orbit){
  const es=edges.map((_,i)=>i).filter(i=>mask>>i&1),AA=supportAuto(mask,es);
  assert(AA.length*orbit===40320,'simple graph orbit-stabilizer check');
  for(const ww of compositions(8,k)){
    const key=code(ww);
    const W=[];let newRep=true;
    for(const a of AA){
      const p=Array(k);a.pi.forEach((x,i)=>{p[x]=ww[i]});
      const w=code(p);if(w<key){newRep=false;break}
      if(w===key)W.push(a);
    }
    if(!newRep)continue;
    stats.weightedTypes++;
    if(!isAdmissible(ww,es))continue;
    stats.goodWeights++;
    const even= W.every(x=>!signs[x.p]),copy=even?2:1;
    if(even)stats.splitWeights++;
    const ar=arrangements(ww),spanRaw=40320/W.length;
    const decored=ar.items.map(item=>kernel(degreeRows(item.seq.map(x=>polar[es[x]]))));
    for(let j=0;j<ar.items.length;j++){
      const r=decored[j].length,mult=ar.items[j].trans.size;
      stats.framesRaw+=spanRaw*mult;
      stats.pairsRaw+=spanRaw*mult*(1<<r);
    }
    countTypes(W,ar,es,ww,true,copy,decored);
    countTypes(W,ar,es,ww,false,1,decored);
  }
}
stats.simpleTypes[0]=stats.rawSupport[0]=1;
for(let k=1;k<=8;k++){
  for(let mask=(1<<k)-1;mask<(1<<28);){
    if(!seen(mask)){
      const orbit=supportOrbit(mask);
      stats.simpleTypes[k]++;stats.rawSupport[k]+=orbit;
      if(k>=4)analyze(mask,k,orbit);
    }
    const low=mask&-mask,r=mask+low;mask=(((r^mask)>>>2)/low)|r;
  }
}
assert(stats.ea.fr===stats.framesRaw&&stats.dual.fr===stats.framesRaw,'all ordered frames reconstructed twice');
assert(stats.ea.pr===stats.pairsRaw&&stats.dual.pr===stats.pairsRaw,'all ordered radical pairs reconstructed twice');
stats.dualFixed={f:2*stats.dual.f-stats.ea.f,c:2*stats.dual.c-stats.ea.c};
let bin28=1;for(let k=0;k<=8;k++){
  assert(stats.rawSupport[k]===bin28,'all support masks counted');bin28=bin28*(28-k)/(k+1);
}
const gauss=[1n,2n,4n].reduce((x,u)=>x*(1024n-u),1n)/[1n,2n,4n].reduce((x,u)=>x*(8n-u),1n);
const truth=gauss*127n*126n*124n*(1n<<43n)*BigInt(stats.framesRaw);
assert(truth===39634352867712687143652041368692326400n,'recover the previous independent truth-table count');
stats.truth=String(truth);
assert(stats.ea.f===15363&&stats.ea.c===83982&&stats.dual.f===10887&&stats.dual.c===58214,'pinned orbit totals');
assert(stats.maxEA===137&&stats.maxHit===2&&stats.dualFixed.c===32446,'pinned extremal and dual-fixed totals');
console.log(JSON.stringify(stats,null,2));
