#!/usr/bin/env node
"use strict";

const ck=(p,s)=>{if(!p)throw Error(s);};
function gcd(a,b){for(;b;)[a,b]=[b,a%b];return a;}
function pop(a){let n=0;while(a){a&=a-1n;n++;}return n;}
const bit=j=>1n<<BigInt(j);
function detNorm(k,r){
  const M=(1<<k)+1, exps=Array.from({length:r+1},(_,j)=>(1<<j)-1);
  const count=Array(r).fill(0), terms=new Map();
  function rec(v,inUse,z){
    if(v===M){const id=[z,...count].join(",");terms.has(id)?terms.delete(id):terms.set(id,1);return;}
    for(let j=0;j<=r;j++){
      const q=v+exps[j], b=1<<(q%M);
      if(!(inUse&b)){
        if(j)count[j-1]++;
        rec(v+1,inUse|b,z+Math.floor(q/M));
        if(j)count[j-1]--;
      }
    }
  }
  rec(0,0,0);
  return [...terms.keys()].map(x=>x.split(",").map(Number));
}
function selected(rows,degree,zeros){
  return rows.filter(x=>x[0]===degree&&zeros.every(j=>x[j]===0)).map(x=>x.slice(1).join(",")).sort().join(";");
}
const tables=[
  [2,3,[[4,[],["0,2,2"]],[2,[2],["3,0,1"]]]],
  [3,3,[[4,[],["1,0,5","0,5,3"]],[5,[],["3,0,6","1,3,5","0,1,6"]]]],
  [3,4,[[12,[],["0,1,0,7"]],[2,[2],["3,0,0,1"]],[4,[1,2],["0,0,3,1"]],[5,[1,2,3],["0,0,0,3"]]]],
  [3,5,[[24,[],["0,0,0,2,6"]],[23,[4],["0,0,3,0,6"]],[3,[3,4],["0,9,0,0,0"]],[1,[2,3,4],["9,0,0,0,0"]]]]
];
function arithmetic(n){
  const mod={3:11,5:37,7:131,9:529}[n],N=1<<n;
  function mul(a,b){
    let c=0;
    while(b){if(b&1)c^=a;b>>=1;a<<=1;if(a&N)a^=mod;}
    return c;
  }
  function pow(a,b){
    let c=1;for(;b;b>>=1,a=mul(a,a))if(b&1)c=mul(c,a);
    return c;
  }
  function frob(a,k){for(let i=0;i<k;i++)a=mul(a,a);return a;}
  const tr=a=>{let z=0;for(let i=0;i<n;i++,a=mul(a,a))z^=a;ck(z===0||z===1,"binary trace");return z;};
  // Exhaustively checking the field inverse identities also validates these moduli.
  for(let x=1;x<N;x++)ck(pow(x,N-1)===1,"finite field inverse");
  return {mul,pow,frob,tr,N};
}
function rank(xs) {
  let M=[];
  for(let v of xs)while(v){const p=31-Math.clz32(v);if(M[p])v^=M[p];else {M[p]=v;break;}}
  return M.filter(Boolean).length;
}
function* subspaces(n,r){
  function* select(start,piv){
    if(piv.length<r){for(let i=start;i<=n-(r-piv.length);i++)yield* select(i+1,[...piv,i]);return;}
    const bits=piv.map(p=>Array.from({length:n-p-1},(_,i)=>p+i+1).filter(q=>!piv.includes(q)));
    function* rows(i,v){
      if(i===r){yield v;return;}
      for(let m=0;m<1<<bits[i].length;m++){
        let w=1<<piv[i];
        for(let j=0;j<bits[i].length;j++)if(m>>j&1)w|=1<<bits[i][j];
        yield* rows(i+1,[...v,...v.map(x=>x^w)]);
      }
    }
    yield* rows(0,[0]);
  }
  yield* select(0,[]);
}
function main(){
  const stat={weights:0,wrap:0,orbits:0,normCoefficients:0,normMonomials:0,
    compatibleTests:0,compatible:0,traceRanks:0,cubicPlanes:0};
  for(let n=3;n<=113;n+=2)for(let k=1;k*2<n;k++)if(gcd(k,n)===1){
    const ord=bit(n)-1n;
    for(let j=1;j<=n;j++){
      const e=(bit(k)+1n)*(bit(j)-1n);
      ck(pop(e)===(j<=k?2*j:j),"binary Newton weight");stat.weights++;
      if(j<n&&j+k>=n){
        ck(pop(e%ord)===2*j-n,"wrap precisely carries into bit k");
        stat.wrap++;
      }
    }
  }
  for(let r=3;r<=63;r+=2)for(let h=1;h*2<r;h++){
    const ord=bit(r)-1n,seen=new Map();
    for(let j=0;j<r;j++){
      const e=(bit(j)-bit(h)-1n+ord)%ord;
      let z=e,min=e, count=0;
      do{z=(z<<1n)%ord;if(z<min)min=z;count++;}while(z!==e);
      ck(count===r,"full binary orbit");
      ck(!seen.has(min)||(j===h&&seen.get(min)===0),"only pair 0 and h can share an orbit");
      seen.set(min,j);stat.orbits++;
    }
  }
  for(const [k,r,items] of tables){
    const P=detNorm(k,r);stat.normMonomials+=P.length;
    for(const [z,zero,want] of items){
      ck(selected(P,z,zero)===want.sort().join(";"),"specified norm coefficient");stat.normCoefficients++;
    }
  }
  for(const n of [3,5,7]){
    const F=arithmetic(n),N=F.N;
    const maps=[];
    for(let k=1;k*2<n;k++)if(gcd(k,n)===1)maps.push(Array.from({length:N},(_,x)=>x?F.pow(x,N-2-(1<<k)):0));
    for(let r=0;r<=n;r++)for(const U of subspaces(n,r)){
      let expected=r<=1;
      if(r>=2){
        const a=U[1], inv=F.pow(a,N-2), rr=r===2?3:r;
        expected=n%rr===0&&U.every(x=>{const y=F.mul(x,inv);return F.frob(y,rr)===y;});
      }
      for(const p of maps){
        const good=rank(U.map(x=>p[x]))===r;
        ck(good===expected,"small field classification");
        stat.compatibleTests++;if(good)stat.compatible++;
      }
    }
    for(let h=1;h*2<n;h++){
      const d=(1<<h)+1, piv=new Map();
      for(let j=0;j<n;j++)for(let i=0;i<n;i++){
        const exp=((1<<j)-d+N-1)%(N-1);
        let v=0n;
        for(let t=1;t<N;t++)if(F.tr(F.mul(1<<i,F.pow(t,exp))))v|=bit(t-1);
        while(v){const p=v.toString(2).length-1;if(piv.has(p))v^=piv.get(p);else {piv.set(p,v);break;}}
      }
      ck(piv.size===n*(n-1),"direct trace restriction rank");stat.traceRanks++;
    }
  }
  const F=arithmetic(9), sub=Array.from({length:F.N},(_,x)=>x).filter(x=>F.frob(x,3)===x);
  ck(sub.length===8,"cubic base field");
  for(let a=0;a<F.N;a++)if(!sub.includes(a)){
    const U=sub.flatMap(x=>sub.map(y=>x^F.mul(a,y)));
    ck(rank(U)===6,"A-plane");
    for(const k of [1,2,4]){
      ck(rank(U.map(x=>x?F.pow(x,F.N-2-(1<<k)):0))>6,"cubic A-plane exclusion");
      stat.cubicPlanes++;
    }
  }
  console.log("PASS Gold compatible band and norm checks:",JSON.stringify(stat));
  return stat;
}
main();
