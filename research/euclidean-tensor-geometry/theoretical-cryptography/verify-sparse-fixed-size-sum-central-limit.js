#!/usr/bin/env node
"use strict";
function insist(ok,s){if(!ok)throw Error(s);}
const Z=BigInt;
function* choose(a,k,i=0,b=[]){
  if(!k){yield b;return;}
  for(let j=i;j<=a.length-k;j++)yield*choose(a,k-1,j+1,[...b,a[j]]);
}
const rng=n=>Array.from({length:n},(_,i)=>i);
function* matchings(a,b,i=0,mask=0,edges=[]){
  if(i===a){if(edges.length)yield edges;return;}
  yield*matchings(a,b,i+1,mask,edges);
  for(let j=0;j<b;j++)if(!(mask&(1<<j)))yield*matchings(a,b,i+1,mask|(1<<j),[...edges,[i,j]]);
}
const mod=(x,p)=>(x%p+p)%p;
function rank(rows,d,p){
  const a=rows.map(row=>{
    const v=Array(d).fill(0);
    v[row[0]]=1;v[row[1]]=1;v[row[2]]=p-1;return v;
  });
  let r=0;
  for(let j=0;j<d&&r<a.length;j++){
    let k=r;while(k<a.length&&a[k][j]===0)k++;
    if(k===a.length)continue;
    [a[k],a[r]]=[a[r],a[k]];
    for(let u=r+1;u<a.length;u++){
      if(!a[u][j])continue;
      const x=a[r][j],y=a[u][j];
      for(let c=j;c<d;c++)a[u][c]=mod(x*a[u][c]-y*a[r][c],p);
    }
    r++;
  }
  return r;
}
let tested=0,rankCases=0,eqLow=0,eqHigh=0,cross2=0;
for(const [a,b,kMax] of [[1,1,5],[1,2,5],[1,3,5],[2,2,6],[2,3,5],[3,3,5],[3,4,3],[4,4,2]]){
  const match=[...matchings(a,b)],offset=a+b;
  function check(ms){
    const n=offset+ms.length,deg=Array(n).fill(0),parent=rng(n),edges=[];
    function root(i){while(parent[i]!==i)i=parent[i];return i;}
    for(let j=0;j<ms.length;j++)for(const [u,v] of ms[j]){
      const e=[u,a+v,offset+j];
      for(const i of e)deg[i]++;
      parent[root(e[0])]=root(e[2]);parent[root(e[1])]=root(e[2]);edges.push(e);
    }
    if(deg.slice(0,offset).some(x=>x<2))return;
    if(rng(n).some(i=>root(i)!==root(0)))return;
    tested++;
    for(const p of [2,3,5,7]){
      const r=rank(edges,n,p);rankCases++;
      insist(2*r>=n,"rank margin");
      if(2*r!==n)continue;
      if(ms.every(m=>m.length===1)){eqLow++;continue;}
      insist(ms.length===2&&ms.every(x=>x.length>=2),"no mixed or multipair equality");
      insist(ms[0].map(e=>e[0]).join(",")===ms[1].map(e=>e[0]).join(",")&&
        ms[0].map(e=>e[1]).sort().join(",")===ms[1].map(e=>e[1]).sort().join(","),"endpoints");
      if(JSON.stringify(ms[0])!==JSON.stringify(ms[1])){
        insist(p===2&&ms[0].length===2,"exceptional cross-match");cross2++;
      }
      eqHigh++;
    }
  }
  function walk(left,max,ms){
    if(!left){check(ms);return;}
    for(let i=max;i<match.length;i++)walk(left-1,i,[...ms,match[i]]);
  }
  for(let k=1;k<=kMax;k++)walk(k,0,[]);
}
insist(eqLow&&eqHigh&&cross2,"exercised all equality types");
console.log("PASS connected matching diagrams, rank checks, low/high/cross equality:",
  tested,rankCases,eqLow,eqHigh,cross2);

function group(moduli){
  const n=moduli.reduce((a,b)=>a*b,1),I=rng(n);
  const V=I.map(x=>moduli.map(m=>{const z=x%m;x=Math.floor(x/m);return z;}));
  const add=I.map(i=>I.map(j=>{
    let d=1,v=0;
    for(let k=0;k<moduli.length;k++){
      v+=d*((V[i][k]+V[j][k])%moduli[k]);d*=moduli[k];
    }
    return v;
  }));
  const neg=I.map(i=>I.find(j=>add[i][j]===0));
  return {n,I,add,neg};
}
function bin(n,k){
  if(k<0||k>n)return 0n;
  let v=1n;for(let j=1;j<=k;j++)v=v*Z(n-j+1)/Z(j);return v;
}
function fall(n,j){let v=1n;for(let k=0;k<j;k++)v*=Z(n-k);return v;}
let stable=0,exact=0,thin=0,mode=0;
for(const mods of [[5],[6],[2,2],[2,2,2],[2,3],[3,3],[2,4]]){
  const {n,I,add,neg}=group(mods);
  const blocks=[I,I.filter(i=>i%2===0),I.filter(i=>i<Math.floor(n/2)),[],I.filter(i=>i%3!==2)];
  for(const W of blocks)for(let j=2;j<=Math.min(4,n);j++){
    let sum=0;
    for(const A of choose(I,j)){
      const cs=new Map(),d=I.filter(h=>A.every(a=>A.includes(add[a][h]))).length;
      for(const x of W){
        const B=A.map(a=>add[x][neg[a]]).sort((a,b)=>a-b).join(",");
        cs.set(B,(cs.get(B)||0)+1);
      }
      insist([...cs.values()].every(c=>c<=d),"translate multiplicity");
      insist(j%d===0,"stabilizer divides size");
      if(d===1)insist(cs.size===W.length,"trivial stabilizer injectivity");
      sum+=[...cs.values()].reduce((a,c)=>a+c*c,0);stable++;
    }
    if(j===2){
      const invol=I.slice(1).filter(h=>add[h][h]===0),rev=invol.reduce((a,h)=>a+W.filter(x=>W.includes(add[x][h])).length,0);
      insist(Z(sum)===Z(W.length)*bin(n,2)+Z(n*rev)/2n,"weighted second variance count");exact++;
    }
  }
  const Asets=[...choose(I,3)],Bsets=[...choose(I,3)];
  const cnt=(A,B,x)=>A.reduce((s,a)=>s+B.includes(add[x][neg[a]]),0);
  for(let a0=0;a0<Asets.length;a0+=2)for(let b0=0;b0<Bsets.length;b0+=3){
    const A=Asets[a0],B=Bsets[b0];
    for(let wp=1;wp<=3;wp++)for(let tp=1;tp<=3;tp++)for(let x=0;x<n;x++)for(let j=1;j<=3;j++){
      let v=0n;
      for(const A1 of choose(A,wp))for(const B1 of choose(B,tp))v+=fall(cnt(A1,B1,x),j);
      insist(v*fall(3,j)**2n===bin(3,wp)*bin(3,tp)*fall(wp,j)*fall(tp,j)*fall(cnt(A,B,x),j),"factorial thinning");
      thin++;
    }
    // Check the four-category polynomial without a rational package: n^2 times a centered product.
    const w=3,t=3;
    for(const x of I){
      function elem(vals){
        const ec=[1n,0n,0n,0n,0n];
        for(const v of vals)for(let j=4;j>=1;j--)ec[j]+=v*ec[j-1];
        return ec;
      }
      const direct=elem(I.map(u=>Z(((A.includes(u)?n:0)-w)*((B.includes(add[x][neg[u]])?n:0)-t))));
      const c=cnt(A,B,x),weighted=[];
      for(const [k,v] of [[c,(n-w)*(n-t)],[w-c,-(n-w)*t],[t-c,-w*(n-t)],[n-w-t+c,w*t]])
        weighted.push(...Array(k).fill(Z(v)));
      insist(direct.every((v,i)=>v===elem(weighted)[i]),"four categories");mode++;
    }
  }
}
console.log("PASS weighted stabilizers/exact order-two count/thinning/four categories:",stable,exact,thin,mode);

let ortho=0,diff=0;
const fact=j=>fall(j,j);
function mixed(i,j,l) {
  let s=0n;
  for(let c=0;c<=Math.min(i,j);c++)s+=bin(i,c)*bin(j,c)*fact(c)*l**Z(i+j-c);
  return s;
}
for(const l of [1n,2n,3n,5n])for(let i=0;i<=8;i++)for(let j=0;j<=8;j++){
  let t=0n;
  for(let a=0;a<=i;a++)for(let b=0;b<=j;b++){
    t+=bin(i,a)*bin(j,b)*(-l)**Z(i+j-a-b)*mixed(a,b,l);
  }
  insist(t===(i===j?fact(i)*l**Z(i):0n),"Charlier orthogonality");ortho++;
  // f(x)=(x)_i; Delta^j f=(i)_j (x)_(i-j), or zero.
  let E=0n;
  for(let a=0;a<=j;a++)E+=bin(j,a)*(-l)**Z(j-a)*mixed(i,a,l);
  insist(E===(j<=i?fall(i,j)*l**Z(i):0n),"Poisson shift pairing");diff++;
}
console.log("PASS exact Charlier orthogonality/shift identities:",ortho,diff);
