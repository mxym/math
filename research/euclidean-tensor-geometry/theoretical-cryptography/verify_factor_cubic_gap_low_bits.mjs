// Run: node verify_factor_cubic_gap_low_bits.mjs
function check(q,s) { if(!q) throw Error(s); }
const range=n=>Array.from({length:n},(_,i)=>i);
const pop=x=>{let s=0; for(;x;x&=x-1) ++s;return s;};
const bits=x=>{const a=[];for(;x;x&=x-1)a.push(31-Math.clz32(x&-x));return a;};
const full=n=>(1<<n)-1;
const union=s=>s.reduce((a,e)=>a|e,0);
const from=a=>[...a].reduce((z,x)=>z|(1<<x),0);
const aux=(S,i)=>S.filter(e=>(e>>i)&1);
function eachSubmask(m,f) {
  for(let z=m;;z=(z-1)&m) {f(z);if(!z)break;}
}
function summingTruth(V,E) {
  let G=0n;
  eachSubmask(V,x=>{
    let s=1n;
    for(const e of E) if((x&e)===e) s=-s;
    G+=s;
  });
  return G;
}
function expandingEdge(V,E,r,t) {
  const m=1n<<BigInt(t), n=pop(V)/r;
  let ans=0n;
  eachSubmask(full(E.length),s=>{
    const w=union(E.filter((e,i)=>(s>>i)&1));
    const a=pop(V)+pop(s)-pop(w)-n;
    check(a>=0,'nonnegative defect');
    if(a<t) ans+=(-1n)**BigInt(pop(s))*2n**BigInt(a);
  });
  return (ans%m+m)%m;
}
function directPM(V,E) {
  let M=0n;
  eachSubmask(full(E.length),s=>{
    let used=0;
    for(let i=0;i<E.length;++i) if((s>>i)&1) {
      if(used&E[i]) return;
      used|=E[i];
    }
    if(used===V) ++M;
  });
  return M;
}
function defects(V,E,r,t) {
  const out=[];
  eachSubmask(V,U=>{
    const u=pop(U);
    if((r-1)*u>r*(t-1))return;
    eachSubmask(V^U,O=>{
      if((r-1)*u+pop(O)>r*(t-1))return;
      const pool=E.filter(e=>e&O);
      eachSubmask(full(pool.length),chosen=>{
        const J=pool.filter((e,i)=>(chosen>>i)&1), W=union(J);
        if(W&U) return;
        const o=r*J.length-pop(W);
        const d=((r-1)*u+o)/r;
        if(o<pop(O)||!Number.isInteger(d)||d>=t)return;
        let once=0,multi=0;
        for(const e of J){multi|=e&once;once|=e;}
        if(multi!==O) return;
        const R=V^(U|W);
        if(pop(R)%r!==0)return;
        check(d>=0,'candidate defect');
        out.push({R,d,j:J.length});
      });
    });
  });
  return out;
}
const mod=(x,t)=>{
  const m=1n<<BigInt(t);
  return (x%m+m)%m;
};
function reductionToPM(V,E,r,t) {
  const F=defects(V,E,r,t).reduce((a,{R,d,j})=>
    a+(-1n)**BigInt(j+pop(R)/r)*2n**BigInt(d)*directPM(R,E.filter(e=>(e&R)===e)),0n);
  return mod(F,t);
}
function reductionToGap(V,E,r,t) {
  const cache = new Map();
  function M(V,E,t) {
    if(!V)return 1n;
    const k=[V,t].join();
    if(cache.has(k))return cache.get(k);
    const F = summingTruth(V,E)/(2n**BigInt(pop(V)/r));
    let s=F;
    for(const {R,d,j} of defects(V,E,r,t)){
      if(d===0) { check(R===V&&j===0,'unique empty defect');continue; }
      s-=(-1n)**BigInt(j+pop(R)/r)*2n**BigInt(d)*M(R,E.filter(e=>(e&R)===e),t-d);
    }
    const ans=mod((-1n)**BigInt(pop(V)/r)*s,t);
    cache.set(k,ans);return ans;
  }
  return M(V,E,t);
}
function propagation(V,E) {
  const A=new Map(E.map(e=>[e,[]])), F=new Set();
  for(const x of bits(V)) {
    const inc=aux(E,x);
    if(!inc.length)return 0n;
    if(inc.length===1)F.add(inc[0]);
    if(inc.length===2) { A.get(inc[0]).push(inc[1]); A.get(inc[1]).push(inc[0]); }
    check(inc.length<=2,'propagation restricted degree');
  }
  const seen=new Map();
  let ans=1n;
  for(const e of E) if(!seen.has(e)) {
    const C=new Set([e]), pins=new Set();
    seen.set(e,0);
    for(const x of C) {
      if(F.has(x))pins.add(seen.get(x));
      for(const y of A.get(x)) {
        if(!seen.has(y)) {seen.set(y,1-seen.get(x));C.add(y);}
        else if(seen.get(x)===seen.get(y))return 0n;
      }
    }
    if(pins.size===2)return 0n;
    if(pins.size===0)ans*=2n;
  }
  return ans;
}
let rng=3722277;
const rand=n=>{rng=(Math.imul(rng,1664525)+1013904223)>>>0;return (rng>>>7)%n;};
function sample(n,r,D,linear) {
  const E=[];
  const deg=Array(n).fill(0);
  for(let i=0;i<Math.min(n,5+rand(7))*10;++i) {
    const s=new Set();while(s.size<r)s.add(rand(n));
    const m=from(s);
    if(E.includes(m)||[...s].some(x=>deg[x]>=D)) continue;
    if(linear&&E.some(e=>pop(e&m)>=2))continue;
    if(rand(9)<3) continue;
    for(const v of s)++deg[v];E.push(m);
  }
  return E;
}
function partiteBilinear(E,n) {
  const m=n/3;
  let ans=0n;
  for(let y=0;y<(1<<m);++y)for(let z=0;z<(1<<m);++z) {
    let mask=0;
    for(const e of E) {
      const [i,j,k]=bits(e);
      if((y&(1<<(j-m)))&&(z&(1<<(k-2*m))))mask^=1<<i;
    }
    if(!mask) ++ans;
  }
  return ans;
}
function testUniqueSAT() {
  const triples=[[0,1,2],[0,1,3],[2,3,4],[4,0,5],
    [6,8,2],[7,9,2],[10,11,6],[12,13,8],[10,12,7],[11,13,9]];
  const Masks=triples.map(from);
  let count=0;
  eachSubmask(full(14),x=>{
    if(!Masks.every(e=>pop(e&x)===1)) return;
    const a=(x>>6)&1,b=(x>>7)&1;
    check(((x>>13)&1)===(a&b),'AND truth table');
    check((x&63)===18,'unique constants');
    count++;
  });
  check(count===4,'parsimonious gate');
}

function perms(xs) {
  if(!xs.length)return [[]];
  return xs.flatMap(x=>perms(xs.filter(y=>y!==x)).map(z=>[x,...z]));
}
// The completion of the source's local equality gadget by a dummy neighbor
// of the three x-ports. Vary both matchings of flags and both y derangements.
function localConnectivityCheck() {
  const permutations=perms([0,1,2]), ps=[[0,1],[0,2],[1,2]];
  let good=0;
  for(const pi of permutations)for(const sigma of permutations)for(const b of [1,2]) {
    const T=[];
    for(let i=0;i<3;++i)T.push([0,1+i,4+i]);
    for(let i=0;i<3;++i) {
      const [j,k]=ps[i];
      T.push([1+j,1+k,7+i]);T.push([4+j,4+k,7+pi[i]]);
    }
    for(let j=0;j<3;++j) {
      T.push([7+sigma[j],10+j,13]);
      T.push([10+j,14,16+j]);T.push([10+(j+b)%3,15,16+j]);
    }
    const n=38, A=Array.from({length:n},()=>[]);
    const add=(i,j)=>{A[i].push(j);A[j].push(i);};
    for(let i=0;i<T.length;++i)for(const x of T[i]) add(x,19+i);
    for(let i=16;i<19;++i)add(i,37);
    check(A.every(x=>x.length===3),'completed source cubic incidence');
    for(let i=0;i<n;i++)for(let j=i+1;j<n;j++) {
      const start=i===0?(j===1?2:1):0, Q=new Set([start]);
      for(const x of Q)for(const y of A[x])if(y!==i&&y!==j)Q.add(y);
      check(Q.size===n-2,'completed source equality graph vertex connectivity');
    }
    good++;
  }
  return good;
}

function main() {
  testUniqueSAT();
  let counts=0,twos=0,negative=0;
  for(let r=2;r<=4;++r)for(let n of [...new Set([r,2*r,3*r])])for(let i=0;i<14;++i) {
    const D=i%2===0?2:3,t=1+i%(n>9?2:n>6?3:4);
    const V=full(n), E=sample(n,r,D,i%3===1);
    const G=summingTruth(V,E), M=directPM(V,E), div=2n**BigInt(n/r);
    check(G%div===0n,'classical divisor');
    check(mod(G/div,1)===mod(M,1),'first bit');
    if(G<0n)++negative;
    check(mod(G/div,t)===expandingEdge(V,E,r,t),'direct signed edge expansion');
    check(mod(G/div,t)===reductionToPM(V,E,r,t),'forward induced reduction');
    check(mod(M,t)===reductionToGap(V,E,r,t),'inverse induced reduction');
    if(D===2){check(M===propagation(V,E),'occurrence two propagation');++twos;}
    counts++;
  }
  const E=[];
  for(let i=0;i<3;++i)for(let j=0;j<3;++j)E.push(from([i,3+j,6+(i+j)%3]));
  const G=summingTruth(full(9),E);
  check(G/8n===partiteBilinear(E,9)&&G>0n,'partite bilinear count');
  check(mod(G/8n,1)===mod(directPM(full(9),E),1),'regular partite parity');
  const pad=[[1,4,8],[0,5,7],[2,3,8],[1,5,6]].map(from);
  check(summingTruth(full(9),pad)===208n&&partiteBilinear(pad,9)===26n,'higher-bit padding');
  for(let j=0;j<5;j++)for(let k=-85;k<=85;k++) {
    const p=BigInt(k)*(26n**BigInt(j));
    check((mod(p,j+1)>>BigInt(j))===mod(BigInt(k),1),'parity padded to fixed offset');
  }
  // Affine plane provides a negative signed test, not a cubic-incidence witness.
  const A=[];
  for(let j=0;j<3;j++) A.push(from([3*j,3*j+1,3*j+2]));
  for(let d=0;d<3;d++)for(let b=0;b<3;b++) A.push(from(range(3).map(i=>3*i+(d*i+b)%3)));
  const neg=summingTruth(full(9),A);
  check(neg===-16n,'negative fixture: '+neg);
  check(reductionToPM(full(9),A,3,3)===mod(neg/8n,3),'signed forward');
  check(reductionToGap(full(9),A,3,3)===mod(directPM(full(9),A),3),'signed inverse');
  const report={hypergraphs:counts, degreeTwo:twos, sampledNegative:negative, connectivityCharts:localConnectivityCheck(),extraFixtures:3, partiteGap:String(G), affineGap:String(neg), passed:true};
  if(typeof text==='function')text(report);else console.log(JSON.stringify(report));
}
main();
