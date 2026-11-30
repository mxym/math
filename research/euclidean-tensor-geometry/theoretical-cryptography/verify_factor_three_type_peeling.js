#!/usr/bin/env node
"use strict";
// A row of an a-by-b block is a b-bit mask; all labels below are local.
const assert = (b, m = "exact check failed") => { if (!b) throw new Error(m); };
const range = n => Array.from({ length: n }, (_, i) => i);
const pc = range(1 << 16).map(x => { let n = 0; for (; x; x &= x - 1) n++; return n; });
const count = n => (1 << n) - 1;

function block(rows, b) {
  const a = rows.length;
  const cols = range(b).map(j => rows.reduce((x, s, i) => x | (((s >> j) & 1) << i), 0));
  function map(masks, n) {
    const z = new Uint8Array(1 << n);
    for (let s = 1; s < z.length; s++) {
      const bit = s & -s;
      z[s] = z[s ^ bit] ^ masks[31 - Math.clz32(bit)];
    }
    return z;
  }
  const mixed = (bits, n) => bits.reduce((x, s, i) => x | ((s !== 0 && s !== count(n) ? 1 : 0) << i), 0);
  return {
    rows, cols, a, b,
    mixedRows: mixed(rows, b), mixedCols: mixed(cols, a),
    byRows: map(rows, a), byCols: map(cols, b),
  };
}

function prefixBlocks(a, b, sortedRows) {
  const result = [];
  function f(xs, low) {
    if (xs.length === a) { result.push(block(xs, b)); return; }
    for (let j = low; j <= b; j++) f([...xs, count(j)], sortedRows ? j : 0);
  }
  f([], 0);
  return result;
}

function allLabelledChains(a, b) {
  const result = [];
  function f(xs) {
    if (xs.length === a) { result.push(block(xs, b)); return; }
    for (let x = 0; x <= count(b); x++) {
      if (xs.every(y => (x & y) === x || (x & y) === y)) f([...xs, x]);
    }
  }
  f([]);
  return result;
}

function eligibleTriples(ab, ac, bySize) {
  const es = n => range(1 << n).filter(x => bySize ? pc[x] === 2 : !(pc[x] & 1));
  const xs = es(ab.a), ys = es(ab.b), zs = es(ac.b);
  const trials = [];
  for (const x of xs) for (const y of ys) for (const z of zs) {
    if (!(x | y | z)) continue;
    if (((ab.byCols[y] ^ ac.byCols[z]) & x) !== x) continue;
    trials.push([x, y, z, ab.byRows[x] & y, ac.byRows[x] & z]);
  }
  return trials;
}

function finds(trials, bc) {
  for (const [x, y, z, b, c] of trials) {
    if ((((bc.byCols[z] & y) ^ b) === y) && (((bc.byRows[y] & z) ^ c) === z)) return true;
  }
  return false;
}

function scan(a, b, c) {
  const AB = prefixBlocks(a, b, true);
  const AC = prefixBlocks(a, c, false);
  const BC = allLabelledChains(b, c);
  let nopeel = 0, small = 0, large = 0;
  for (const ab of AB) for (const ac of AC) {
    if ((ab.mixedRows | ac.mixedRows) !== count(a)) continue;
    const mustB = count(b) ^ ab.mixedCols;
    const mustC = count(c) ^ ac.mixedCols;
    const pairwise = eligibleTriples(ab, ac, true);
    const full = eligibleTriples(ab, ac, false);
    for (const bc of BC) {
      if ((bc.mixedRows & mustB) !== mustB || (bc.mixedCols & mustC) !== mustC) continue;
      nopeel++;
      if (finds(pairwise, bc)) small++;
      else {
        assert(finds(full, bc), "counterexample: " + JSON.stringify({ a, b, c, ab: ab.rows, ac: ac.rows, bc: bc.rows }));
        large++;
      }
    }
  }
  return [AB.length, AC.length, BC.length, nopeel, small, large];
}

const sizes = [];
const actual = [];
function bitsetScan(a, b, c) {
  const AB = prefixBlocks(a, b, true);
  const AC = prefixBlocks(a, c, false);
  const BC = allLabelledChains(b, c);
  const words = Math.ceil(BC.length / 32);
  const all = new Uint32Array(words);
  const mixed = range(b+c).map(() => new Uint32Array(words));
  const sets = range(1<<(b+c)).map(() => new Map());
  const ev = n => range(1<<n).filter(x => !(pc[x]&1));
  const EA=ev(a), EB=ev(b), EC=ev(c);
  for (let i=0;i<BC.length;i++) {
    const word=i>>5, bit=1<<(i&31), bc=BC[i];
    all[word] |= bit;
    const u = bc.mixedRows | (bc.mixedCols << b);
    for(let j=0;j<b+c;j++) if((u>>j)&1) mixed[j][word] |= bit;
    for (const y of EB) for (const z of EC) {
      const key = (y | (z << b));
      const value = ((bc.byCols[z]&y) | ((bc.byRows[y]&z)<<b));
      if (!sets[key].has(value)) sets[key].set(value, new Uint32Array(words));
      sets[key].get(value)[word] |= bit;
    }
  }
  const popWord = x => pc[x&65535] + pc[x>>>16];
  let total=0;
  for(const ab of AB) for(const ac of AC) {
    if((ab.mixedRows|ac.mixedRows)!==count(a)) continue;
    const must = (count(b)^ab.mixedCols) | ((count(c)^ac.mixedCols)<<b);
    const avail = all.slice();
    for(let j=0;j<b+c;j++)if((must>>j)&1) for(let w=0;w<words;w++)avail[w]&=mixed[j][w];
    let left = avail.reduce((s,x)=>s+popWord(x),0);
    total += left;
    search: for(const x of EA) for(const y of EB) for(const z of EC) {
      if(!left)break search;
      if(!(x|y|z))continue;
      if(((ab.byCols[y]^ac.byCols[z])&x)!==x)continue;
      const expected = (y^(y&ab.byRows[x])) | ((z^(z&ac.byRows[x]))<<b);
      const reached = sets[y|(z<<b)].get(expected);
      if(!reached)continue;
      left=0;
      for(let w=0;w<words;w++){
        avail[w]&=~reached[w];
        left+=popWord(avail[w]);
      }
    }
    assert(!left, "bitset certificate finds a surviving no-peel matrix");
  }
  return total;
}

for (let a = 2; a <= 4; a++) for (let b = a; b <= 4; b++) for (let c = b; c <= 4; c++) {
  const row = scan(a, b, c);
  if (process.argv.includes("--bitsets")) assert(bitsetScan(a,b,c)===row[3]);
  sizes.push([a,b,c]);
  actual.push(row);
  console.log(a,b,c,...row);
}
// Fixed presentation counts from the exact replay. The optional bitset check reverses the coverage test.
{
  const expected = [
    [6,9,14,14,14,0],
    [6,16,46,124,124,0],
    [6,25,146,630,614,16],
    [10,16,230,1688,1688,0],
    [10,25,1066,14194,14050,144],
    [15,25,6902,167030,165998,1032],
    [20,64,230,23008,23008,0],
    [20,125,1066,258008,257128,880],
    [35,125,6902,3591650,3586322,5328],
    [70,625,6902,45202246,45181554,20692],
  ];
  for(let i=0;i<expected.length;i++) assert(JSON.stringify(expected[i])===JSON.stringify(actual[i]));
}

// A four-type obstruction to extrapolating the very same greedy rule.
const H = [377,290,364,3661,593,3815,3709,3232,1287,632,1512,2280];
const classes = [7,56,448,3584];
for(let i=0;i<12;i++) {
  assert((H[i]>>i)&1);
  assert((H[i]&classes[i/3|0])===(1<<i));
  assert(classes.some(c => (H[i]&c)!==0 && (H[i]&c)!==c && !((c>>i)&1)));
  for(let j=0;j<12;j++) assert(((H[i]>>j)&1)===((H[j]>>i)&1));
}
for(let x=1;x<4096;x++) {
  if(classes.some(c=>pc[c&x]&1)) continue;
  assert(range(12).some(i=>((x>>i)&1)&&(pc[H[i]&x]&1)));
}
for(let i=0;i<12;i++) for(let j=i+1;j<12;j++) if ((i/3|0)===(j/3|0))
  assert((H[i]^H[j]) & (4095 ^ (1<<i) ^ (1<<j)), "counterexample must also be twin-free");

if (process.argv.includes("--bitsets")) console.log("PASS independent coverage by reversed bitset search");
let rng=200310127;
function rand(n) { rng=(Math.imul(rng,1664525)+1013904223)>>>0;return (rng>>>8)%n; }
function gfParity(x){return pc[x]&1;}
function lane(H,cl,pending,i,t){
  let r=0;
  for(let c=0;c<t;c++){
    const U=pending.filter(j=>cl[j]===c);
    if(U.length){
      const b=(H[i]>>U[0])&1;
      assert(U.every(j=>((H[i]>>j)&1)===b),"ineligible sweep vertex");
      r|=b<<c;
    }
  }
  return r;
}
function transferChecks(){
  let totals=0, fail=0, pos=0;
  for(let trial=0;trial<256;trial++){
    const t=1+rand(3), m=3+rand(8);
    const desc=range(t).map((_,j)=>[trial%4===0?1<<j:rand(1<<t), rand(2)]);
    if (trial%4===1) desc[0]=[0,0];
    const cl=range(m).map(i=>i<t?i:rand(t));
    const H=range(m).map(i=>desc[cl[i]][1]<<i);
    for(let i=0;i<m;i++){
      const r=rand(1<<t);
      for(let j=i+1;j<m;j++){
        const h=cl[i]===cl[j]?1^desc[cl[i]][1]:(r>>cl[j])&1;
        if(h){H[i]|=1<<j;H[j]|=1<<i;}
      }
    }
    const label=x=>desc.reduce((s,[e],i)=>s^(((x>>i)&1)?e:0),0);
    const p=range(m).map(i=>lane(H,cl,range(m).slice(i+1),i,t));
    let truth=false;
    for(let x=1;x<1<<m;x++){
      let phi=0;
      for(let i=0;i<m;i++) if((x>>i)&1) phi^=1<<cl[i];
      if(!label(phi) && range(m).every(i=>!((x>>i)&1) || !gfParity(x&H[i]))){truth=true;break;}
    }
    let any=false;
    const M=1<<t;
    for(let tau=0;tau<M;tau++){
      if(label(tau))continue;
      let states=new Set([0]);
      for(let i=0;i<m;i++){
        const next=new Set(states), bit=1<<cl[i];
        for(const s of states){
          const v=s&(M-1), u=(s>>t)&(M-1);
          if(desc[cl[i]][1]^gfParity(u&bit)^gfParity(p[i]&(tau^v^bit)))continue;
          next.add((v^bit) | ((u^p[i])<<t) | (1<<(2*t)));
        }
        states=next;
      }
      if([...states].some(s=>(s&(M-1))===tau&&(s>>(2*t))))any=true;
    }
    assert(truth===any);
    fail+=+any;pos+=+!any;
    const signs=rand(1<<m);
    const A0=range(m).map(()=>1+rand(3));
    const A1=range(m).map(()=>1+rand(3));
    const fast = range(M).map(()=>[0,0]), slow=range(M).map(()=>[0,0]);
    function add(dictionary,s,v){dictionary[s][0]+=v[0];dictionary[s][1]+=v[1];}
    function power(r,i){return [[r,0],[0,r],[-r,0],[0,-r]][i&3];}
    let map=range(M*M).map(()=>[0,0]);
    map[0]=[1,0];
    for(let i=0;i<m;i++){
      const update=range(M*M).map(()=>[0,0]);
      for(let q=0;q<M*M;q++){
        const [x,y]=map[q], syn=q&(M-1), ax=q>>t;
        add(update,q,[A0[i]*x,A0[i]*y]);
        const u=2*(((ax>>cl[i])&1)^((signs>>i)&1))-desc[cl[i]][1];
        const [a,b]=power(A1[i],u);
        add(update,(syn^desc[cl[i]][0]) | ((ax^p[i])<<t),[a*x-b*y,a*y+b*x]);
      }
      map=update;
    }
    for(let q=0;q<M*M;q++)add(fast,q&(M-1),map[q]);
    for(let x=0;x<1<<m;x++){
      let syn=0, w=1, phase=0;
      for(let i=0;i<m;i++){
        if((x>>i)&1){
          syn^=desc[cl[i]][0];
          w*=A1[i];
          phase+=2*((signs>>i)&1)+2*gfParity(H[i]&x&((1<<i)-1))-desc[cl[i]][1];
        }else w*=A0[i];
      }
      add(slow,syn,power(w,phase));
    }
    assert(JSON.stringify(fast)===JSON.stringify(slow));
    totals+=M;
  }
  assert(fail>25&&pos>25);
  console.log("parity recognizer yes/no",pos,fail,"exact Gaussian transfer entries",totals);
}
transferChecks();
console.log("PASS three-type peel certificate and four-type limitation");
