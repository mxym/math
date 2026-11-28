// No packages needed. Run: node verify_factor_linear_degree_four_gap.mjs
function check(cond, label = 'check') { if (!cond) throw Error(label); }
const sort = a => [...a].sort((i,j) => i-j);
const key = a => sort(a).join(',');
const range = n => Array.from({length:n}, (_, i) => i);
const equal = (a,b) => JSON.stringify(a)===JSON.stringify(b);
const planes = [];
const points = range(9).map(i => [Math.floor(i/3), i%3]);
for (const [i,j] of [[1,0],[0,1],[1,1],[1,2]]) {
  const lines = Array.from({length:3}, () => []);
  for (const [x,y] of points) lines[(i*y-j*x+6)%3].push(3*x+y);
  planes.push(lines);
}
const internal = planes.flatMap(x=>x.slice(1)).map(a => a.map(v=>v-1));
const pairs = planes.map(x=>x[0].filter(v=>v).map(v=>v-1));
const mask = e => e.reduce((a,b) => a | (1<<b),0);
const wt = x => { let n=0; for(;x;x&=x-1) ++n; return n; };
const termsSum = (masks, n) => {
  let t=0;
  for(let x=0;x<2**n;++x) { let sign=1; for(const m of masks) if((m&x)===m) sign=-sign; t+=sign; }
  return t;
};
const alternateSum = (masks, n) => {
  let t=0;
  for(let a=0;a<2**masks.length;++a) {
    let v=0;
    for(let i=0;i<masks.length;++i) if(a&(1<<i)) v|=masks[i];
    t+=(-2)**wt(a)*2**(n-wt(v));
  }
  return t;
};
const mat = [[4n,1n],[7n,-6n]];
const plus = [1n,1n];
const stepQ = a => [a[0]*mat[0][0]+a[1]*mat[1][0],a[0]*mat[0][1]+a[1]*mat[1][1]];
function rooted(h) {
  let a=96n,b=176n,n=12;
  for(let i=0;i<h;i++) {
    const U=(a**3n+b**3n)**2n,V=U-2n*b**6n;
    [a,b,n]=[2n*(U+V),2n*U,6*n-1];
  }
  return [a,b,n];
}
const alpha = 90n*8n**5n;
function coeff({N,nc,w,k,p,c,d,h}) {
  const [a,b,n] = rooted(h);
  check(N===nc+k*n+10*p+c+46*d,'vertex accounting');
  return [(a+b)**BigInt(k)*80n**BigInt(p)*2n**BigInt(c)*(-alpha)**BigInt(d),N-nc-w];
}
function cmp([a,e], [b,f]) {
  check(a>0n&&b>0n,'cmp positive');
  let A=a*a,B=b*b;
  if(e>f) B <<= BigInt(e-f); else A <<= BigInt(f-e);
  return A>B ? 1 : A<B ? -1 : 0;
}
function scaleChoices(nc,w,k,h) {
  const [, ,n]=rooted(h);
  let p=w-1,c=0,d=0,N=nc+k*n+10*p;
  // Compare the geometric factors using squared integer numerators/denominators.
  let [M,E]=coeff({N,nc,w,k,p,c,d,h});
  let X=M*M,Y=1n;
  if(E>=0) Y<<=BigInt(E); else X<<=BigInt(-E);
  while(X<Y) { X*=25n; Y*=2n; ++p; ++c; N+=11; }
  while(X>Y) { X*=225n**4n; Y*=256n**4n; p+=2; d+=2; N+=112; }
  const Z=coeff({N,nc,w,k,p,c,d,h});
  check(cmp(Z,[1n,0])<=0&&cmp(Z,[1n,2])>=0,'calibration range');
  return {N,p,c,d};
}
class Build {
  constructor(n) { this.N=n; this.edges=[]; }
  add(...x) { this.edges.push(x); }
  fresh() { return this.N++; }
  cell(a,b,p) {
    const v=Array.from({length:8},()=>this.fresh());
    for(const e of internal) this.add(...e.map(j=>v[j]));
    pairs.forEach((e,j)=>this.add(...e.map(i=>v[i]),j<p?a:b));
  }
  bridge(x,y) {
    const a=this.fresh(),b=this.fresh();this.cell(a,b,2); this.add(a,x,y);
  }
  tail() {
    const a=Array.from({length:6},()=>this.fresh());
    for(let i=0;i<5;++i) this.cell(a[i],a[i+1],1);
    return [a[0],a[5]];
  }
  tower(r,h) {
    if(!h) {
      const a=this.fresh(),b=this.fresh(),y=this.fresh();this.cell(a,b,1);this.add(r,b,y);
      return;
    }
    const s=this.fresh(),u=this.fresh(),v=this.fresh(),y=this.fresh();
    for(const l of [u,v]) for(let i=0;i<3;++i) this.tower(l,h-1);
    this.add(s,u,v); this.add(r,s,y);
  }
}
function build(paths,unaries,cubics,h,calibrate) {
  const nc=paths.flat().length,w=paths.length, B=new Build(nc);
  let k=0;
  for(const path of paths) for(let j=1;j<path.length;++j) {
    const r=B.fresh(); B.tower(r,h); B.add(r,path[j-1],path[j]); ++k;
  }
  for(const x of unaries) {
    const r=B.fresh(),s=B.fresh(); B.tower(r,h); B.tower(s,h); B.add(x,r,s); k+=2;
  }
  for(const e of cubics) B.add(...e);
  const ends=paths.map(p=>p.at(-1));
  for(let j=1;j<w;++j) B.bridge(ends[j-1],ends[j]);
  if(calibrate) {
    const {N,c,d}=scaleChoices(nc,w,k,h);
    let u=ends.at(-1);
    for(let j=0;j<c;++j) { const v=B.fresh(); B.bridge(u,v); u=v; }
    for(let j=0;j<d;++j) { const [v,z]=B.tail(); B.bridge(u,v); u=z; }
    check(B.N===N,'build scaling');
  }
  return B;
}
function constructCellIndex() {
  const set = new Set(), p=[];
  function loop(rem) {
    if(rem.length) {
      for(const v of rem) { p.push(v); loop(rem.filter(a=>a!==v)); p.pop(); }
      return;
    }
    const I=internal.map(e=>mask(e.map(i=>p[i]))).sort((a,b)=>a-b).join(',');
    const P=pairs.map(e=>mask(e.map(i=>p[i])));
    for(const s of [1,2,3]) {
      set.add(I+';'+P.slice(0,s).sort((a,b)=>a-b).join(',')+
        ';'+P.slice(s).sort((a,b)=>a-b).join(','));
    }
  }
  loop(range(8));
  return set;
}
const cellIndex=constructCellIndex();
function parseCore(V,E) {
  const Adj=new Map([...V].map(x=>[x,[]])), L=new Set(), C=new Map(), ekeys=new Set();
  for(let j=0;j<E.length;j++) {
    const e=E[j];
    check(!ekeys.has(key(e)),'repeated core term'); ekeys.add(key(e));
    if(e.length===1) L.add(e[0]);
    if(e.length===2) { Adj.get(e[0]).push(e[1]); Adj.get(e[1]).push(e[0]); }
    if(e.length===3) for(const x of e) { check(!C.has(x),'cubic overlap'); C.set(x,j); }
  }
  check([...L].every(x=>!C.has(x)),'Z/CCZ overlap');
  const W=new Map(), paths=[], next=new Map();
  let num=E.length;
  for(const x of V) {
    if(Adj.get(x).length!==1||!L.has(x)||W.has(x)) continue;
    let a=null,b=x,path=[], Had=[num++];
    for(;;) {
      check(!W.has(b),'quadratic cycle'); W.set(b,paths.length); path.push(b);
      const nexts=Adj.get(b).filter(j=>j!==a);
      Had.push(num++);
      if(!nexts.length) break;
      check(nexts.length===1,'not a path'); [a,b]=[b,nexts[0]];
    }
    check(!L.has(b),'ambiguous orientation'); paths.push(path);
    for(let i=0;i<path.length;i++) {
      const x=path[i], g=L.has(x)?num++:C.get(x);
      const add=(a,b)=>{ if(!next.has(a)) next.set(a,[]); next.get(a).push(b); };
      if(g===undefined) add(Had[i],Had[i+1]);
      else { add(Had[i],g); add(g,Had[i+1]); }
    }
  }
  check(W.size===V.size&&paths.length>0,'unoriented wire');
  for(const e of E.filter(e=>e.length===3)) check(new Set(e.map(x=>W.get(x))).size===3,'same-wire cubic');
  const ins=new Int32Array(num);
  for(const O of next.values()) for(const y of O) ++ins[y];
  const queue=range(num).filter(j=>!ins[j]);
  for(let i=0;i<queue.length;i++) for(const y of (next.get(queue[i])||[])) if(--ins[y]===0) queue.push(y);
  check(queue.length===num,'cyclic schedule');
  return {w:paths.length,q:E.filter(e=>e.length===2).length,l:L.size, paths};
}
function parse(N,input,checkPromise=true) {
  const edge=input.map(sort), E=new Set(range(edge.length)), used=new Set(range(N));
  const A=Array.from({length:N},()=>new Set()), Inc=Array.from({length:N},()=>new Set());
  for(const j of E) {
    const e=edge[j]; check(e.length===3&&e[0]>=0&&e[0]<e[1]&&e[1]<e[2]&&e[2]<N,'not 3-simple');
    for(const x of e) {
      Inc[x].add(j); check(Inc[x].size<=4,'degree');
      for(const y of e) if(x!==y) { check(!A[x].has(y),'not linear'); A[x].add(y); }
    }
  }
  const reach=new Set([0]);
  for(const a of reach) for(const b of A[a]) reach.add(b);
  check(reach.size===N,'not connected');
  function remove(ids,vertices) {
    for(const j of ids) if(E.delete(j)) for(const x of edge[j]) Inc[x].delete(j);
    for(const x of vertices) { check(Inc[x].size===0&&used.delete(x),'deletion touches survivor'); }
  }
  const cores=[], all=new Set();
  for(let v=0;v<N;v++) {
    const ns=[...A[v]].filter(x=>x>v);
    if(ns.length<7) continue;
    for(let j=-1;j<(ns.length===8?8:0);++j) {
      const C=[v,...ns.filter((x,i)=>i!==j)];
      if(C.length!==8||!C.every(x=>C.every(y=>x===y||A[x].has(y)))) continue;
      for(const x of C) { check(!all.has(x),'overlapping 8 cliques');all.add(x); }
      cores.push(sort(C));
    }
  }
  const cells=[];
  for(const C of cores) {
    const ids=new Set(C.flatMap(x=>[...Inc[x]])), I=[], P=new Map();
    const loc=new Map(C.map((x,i)=>[x,i]));
    for(const j of ids) {
      const e=edge[j], B=e.filter(x=>loc.has(x)), X=e.filter(x=>!loc.has(x));
      const b=mask(B.map(x=>loc.get(x)));
      if(X.length===0) I.push(b);
      else {
        check(X.length===1&&B.length===2&&!all.has(X[0]),'bad boundary');
        if(!P.has(X[0])) P.set(X[0],[]);
        P.get(X[0]).push(b);
      }
    }
    check(I.length===8&&P.size===2,'cell counts');
    const ends=[...P.keys()].sort((x,y)=>P.get(x).length-P.get(y).length);
    const sig=I.sort((a,b)=>a-b).join(',')+';'+ends.map(x=>P.get(x).sort((a,b)=>a-b).join(',')).join(';');
    check(cellIndex.has(sig),'outside cell atlas');
    const t=P.get(ends[0]).length;
    cells.push([t, ...ends]);
    remove(ids,C);
  }
  const W=new Map();
  cells.forEach((e,j)=>{ for(const x of e.slice(1)) {
    if(!W.has(x)) W.set(x,[]);
    W.get(x).push(j);
  } });
  let p=0,c=0,d=0;
  const bridgeEnds=new Set(), bridgeUsed=new Set(), Pdel=new Set();
  for(const [t,a,b] of cells) if(t===2) {
    ++p;
    check(W.get(a).length===1&&W.get(b).length===1,'P selectors');
    const z=Inc[a].size===1?a:b, y=a+b-z;
    check(Inc[z].size===1&&!Inc[y].size,'P bridge degree');
    const j=[...Inc[z]][0];
    check(!bridgeUsed.has(j),'two P roots');
    bridgeUsed.add(j); Pdel.add(z); Pdel.add(y);
    for(const a of edge[j]) if(a!==z) bridgeEnds.add(a);
  }
  check([...Pdel].every(x=>!bridgeEnds.has(x)),'P endpoint collision');
  remove(bridgeUsed,Pdel);
  const bases=[], atenends=new Set(), visited=new Set();
  for(let i=0;i<cells.length;++i) {
    if(cells[i][0]!==1||visited.has(i)) continue;
    const ci=new Set([i]), vi=new Set();
    for(const j of ci) for(const x of cells[j].slice(1)) {
      vi.add(x);
      for(const k of W.get(x)) { check(cells[k][0]===1,'mixed marked components'); ci.add(k); }
    }
    for(const j of ci) visited.add(j);
    if(ci.size===1) { bases.push(cells[i]); continue; }
    check(ci.size===5&&vi.size===6,'bad attenuation length');
    const left=new Map(), right=new Map();
    for(const j of ci) {
      const [,u,v]=cells[j];
      check(!left.has(u)&&!right.has(v),'bad attenuation orientation');
      left.set(u,v);right.set(v,u);
    }
    const l=[...vi].filter(x=>!right.has(x)),r=[...vi].filter(x=>!left.has(x));
    check(l.length===1&&r.length===1,'bad attenuation endpoints');
    let x=l[0], count=1; while(left.has(x)&&count<=6) { x=left.get(x);count++; }
    check(x===r[0]&&count===6,'attenuation not path');
    check([...vi].every(y=>!Inc[y].size&&(!bridgeEnds.has(y)||y===l[0]||y===r[0])),'attenuation attachment');
    atenends.add(l[0]); atenends.add(r[0]); remove([],vi); ++d;
  }
  const tokens=new Map();
  function batch(plans,h) {
    const ids=new Set(),gone=new Set(),kep=new Set();
    for(const [item,xs,r] of plans) {
      for(const x of xs) { check(!gone.has(x),'overlapping stripped gadgets');gone.add(x); }
      for(const j of item) { check(!ids.has(j),'overlapping stripped triples'); ids.add(j); }
      kep.add(r);
    }
    for(const x of kep) check(!gone.has(x),'deleted root');
    remove(ids,gone);
    for(const x of gone) tokens.delete(x);
    for(const [, ,r] of plans) {
      if(!tokens.has(r)) tokens.set(r,[]);
      tokens.get(r).push(h);
    }
  }
  const leaf = x => Inc[x].size===1&&!W.has(x)&&!bridgeEnds.has(x)&&!tokens.has(x);
  batch(bases.map(([,u,v])=>{
    check(!bridgeEnds.has(u)&&!bridgeEnds.has(v)&&!Inc[u].size&&Inc[v].size===1,'base attachments');
    const j=[...Inc[v]][0], xy=edge[j].filter(x=>x!==v), yy=xy.filter(leaf);
    check(yy.length===1,'base free leaf');
    const y=yy[0],r=xy[0]+xy[1]-y;
    check(!W.has(r)&&!bridgeEnds.has(r),'base root boundary');
    return [[j],[u,v,y],r];
  }),0);
  for(let h=0;;h++) {
    const eligible=new Set([...tokens].filter(([x,t])=>t.length===3&&t.every(z=>z===h)).map(([x])=>x));
    const anyMultiple=[...tokens.values()].some(t=>t.length!==1);
    if(!eligible.size) { check(!anyMultiple,'unprocessed token multiplicity'); break; }
    const plans=[];
    for(const u of eligible) {
      check(Inc[u].size===1&&!bridgeEnds.has(u),'child boundary');
      const j=[...Inc[u]][0], e=edge[j];
      const C=e.filter(x=>eligible.has(x));
      check(C.length===2,'fork child count');
      if(u!==C[0]) continue;
      const v=C[1],s=e.find(x=>!eligible.has(x));
      check(!tokens.has(s)&&!bridgeEnds.has(s)&&Inc[s].size===2,'fork center');
      const j2=[...Inc[s]].find(x=>x!==j), xy=edge[j2].filter(x=>x!==s), yy=xy.filter(leaf);
      check(yy.length===1,'fork free leaf');
      const y=yy[0],r=xy[0]+xy[1]-y;
      check(!bridgeEnds.has(r)&&(Inc[r].size>=2||tokens.has(r)),'fork root');
      plans.push([[j,j2],[u,v,s,y],r]);
    }
    batch(plans,h+1);
  }
  // Each live token is used exactly once, at a final replacement triple.
  const levels=new Set([...tokens.values()].map(t=>t[0]));
  check(levels.size===1,'unequal terminal depth');
  const h=[...levels][0], k=tokens.size;
  for(const x of tokens.keys()) check(Inc[x].size===1&&!bridgeEnds.has(x),'terminal token port');
  const core=[];
  for(const j of E) {
    const e=edge[j].filter(x=>!tokens.has(x));check(e.length>0,'three pins');core.push(e);
  }
  const V=new Set(used);
  for(const x of V) {
    if(tokens.has(x)) V.delete(x);
    else if(!Inc[x].size) {
      check(bridgeEnds.has(x),'unattached free vertex'); V.delete(x); ++c;
    }
  }
  for(const x of bridgeEnds) check((used.has(x)&&!tokens.has(x))||atenends.has(x),'bad external endpoint');
  const R=parseCore(V,core), {w,q,l}=R, nc=V.size;
  check(k===q+2*l,'port count');
  const [a,b]=rooted(h), Z=coeff({N,nc,w,k,p,c,d,h});
  if(checkPromise) {
    check(b>=1000n*BigInt(q+l+1)*a,'insufficient pin radius');
    check(Z[0]>0n&&cmp(Z,[1n,0])<=0&&cmp(Z,[1n,2])>=0,'invalid scaling');
  }
  return {...R,N,nc,k,p,c,d,h,core,Z};
}

function testAffPlane() {
  const I=internal.map(mask), P=pairs.map(mask), seen=[];
  for(let s=0;s<16;++s) {
    const T=[...I,...P.filter((p,i)=>s&(1<<i))], a=termsSum(T,8);
    check(a===alternateSum(T,8),'independent affine table');
    check(a===[32,56,48,8,-48][wt(s)],'affine cell entry');
    seen.push(a);
  }
  check(cellIndex.size===11760,'affine atlas');
  let z=plus;for(let i=0;i<5;++i) z=stepQ(z);
  check(z[0]===10747n&&z[1]===-10837n,'signed attenuation');
  const B=new Build(1);B.tower(0,0);
  const masks=B.edges.map(mask);
  const a=termsSum(masks.filter(t=>!(t&1)).map(t=>t>>1),11);
  const b=termsSum(masks.map(t=>t>>1),11);
  check(a===96&&b===176,'direct 12-variable base');
  const [a2,b2,n2]=rooted(2),[a4,b4,n4]=rooted(4);
  check(b2>2n*a2&&b4>3n*a4&&n2===425&&n4===15293,'amplification thresholds');
  const [a6,b6,n6]=rooted(6);
  check(b6>96000n*a6&&n6===550541,'large exact amplifier');
  let x=1n,y=0, d=0;
  while(cmp([x,y],[1n,0])<=0) { 
    x*=5n;y+=1;d++;
    if(cmp([x,y],[1n,0])===1) break;
  }
  check(d===1,'boost comparison');
  for(let nc=2;nc<15;nc++) {
    scaleChoices(nc,1,3,0);
    scaleChoices(nc,1,0,0);
  }
  return seen;
}
let rand = 137181;
function nextInt(n) { rand=(Math.imul(rand,1664525)+1013904223)>>>0; return rand%n; }
function shuffle(n) {
  const p=range(n);
  for(let i=p.length-1;i>0;--i) { const j=nextInt(i+1); [p[i],p[j]]=[p[j],p[i]]; }
  return p;
}
function named(B,p) { return B.edges.map(e=>e.map(i=>p[i])).reverse(); }
function termContraction(h,E,n) {
  const [a,b]=rooted(h), S=a+b; let total=0n;
  for(let x=0;x<2**n;x++){
    let value=1n;
    for(const e of E) {
      const one=e.every(i=>x&(1<<i));
      if(e.length===3) { if(one)value=-value; }
      else if(!one) value*=S**BigInt(3-e.length);
      else if(e.length===2) value*=S-2n*b;
      else value*=S*S-2n*b*b;
    }
    total+=value;
  }
  return total;
}
function propagated(h,paths,L,C) {
  const [a,b]=rooted(h), S=a+b, w=paths.length;
  let amplitudes=Array(2**w).fill(0n); amplitudes[0]=1n;
  function transition(i,interior) {
    const j=1<<i;
    for(let x=0;x<j;x++) for(let y=x;y<amplitudes.length;y+=2*j) {
      const u=amplitudes[y],v=amplitudes[y+j];
      amplitudes[y]=interior?S*(u+v):u+v;
      amplitudes[y+j]=interior?S*u+(S-2n*b)*v:u-v;
    }
  }
  const location=new Map();
  paths.forEach((p,j)=>p.forEach((x,i)=>location.set(x,[j,i])));
  let done=Array(w).fill(0);
  const gAt=x=>L.has(x)?[x]:C.find(e=>e.includes(x));
  const finish=(j,i)=>{ transition(j,i<paths[j].length-1); done[j]++; };
  for(let j=0;j<w;++j) transition(j,false);
  let remaining=paths.flat().length;
  while(remaining) {
    const old=remaining;
    for(let j=0;j<w;j++){
      const i=done[j], x=paths[j][i]; if(x===undefined)continue;
      const g=gAt(x);
      if(g===undefined) { finish(j,i);--remaining; }
      else if(g.length===1) {
        for(let z=0;z<amplitudes.length;z++) amplitudes[z]*=z&(1<<j)?S*S-2n*b*b:S*S;
        finish(j,i); --remaining;
      }
      else if(g.every(v=> {const [k,t]=location.get(v);return done[k]===t;})) {
        const m=g.reduce((a,v)=>a|(1<<location.get(v)[0]),0);
        for(let z=0;z<amplitudes.length;z++) if((z&m)===m)amplitudes[z]*=-1n;
        for(const v of g) finish(...location.get(v));
        remaining-=3;
      }
    }
    check(remaining<old,'propagation schedule stalled');
  }
  return amplitudes[0];
}
function main() {
  const vals=testAffPlane();
  let count=0, balanced=0, errors=0, contractions=0;
  const fixtures=[
    [[[0,1,2]],[0],[]],
    [[[0,1,2],[3,4,5]],[0,3,4],[]],
    [[[0,1,2],[3,4,5],[6,7,8]],[0,3,6],[[1,4,7]]],
    [[[0,1,2,3],[4,5,6,7],[8,9,10,11]],[0,4,8],[[1,5,9],[2,6,10]]],
    [[[0,1,2,3],[4,5,6,7],[8,9,10,11]],[0,4,8,10],[[2,5,9]]],
  ];
  for(const [paths,unaries,cubics] of fixtures) for(const h of [0,1,2]) {
    const calibrated=h===0;
    const B=build(paths,unaries,cubics,h,calibrated);
    const n0=paths.flat().length, q=paths.reduce((a,e)=>a+e.length-1,0), l=unaries.length;
    const Anc=build(paths,unaries,cubics,h,false);
    const impl=parse(Anc.N,Anc.edges,false);
    const coreExpected=[...unaries.map(x=>[x]), ...cubics, ...paths.flatMap(p=>p.slice(1).map((x,i)=>[p[i],x]))];
    check(equal(impl.core.map(key).sort(),coreExpected.map(key).sort()),'unlabeled core terms');
    check(termContraction(h,impl.core,n0)===propagated(h,paths,new Set(unaries),cubics),'independent core contraction');
    ++contractions;
    for(let r=0;r<(h===2?2:5);r++){
      const perm=shuffle(B.N);
      const R=parse(B.N,named(B,perm),false);
      check(R.h===h&&R.q===q&&R.l===l&&R.w===paths.length&&R.nc===n0,'renamed parse');
      check(equal(R.core.map(t=>key(t.map(x=>perm.indexOf(x)))).sort(),coreExpected.map(key).sort()),'renamed core');
      count++;
      if(calibrated) {
        check(cmp(R.Z,[1n,0])<=0&&cmp(R.Z,[1n,2])>=0&&R.d%2===0,'signed calibration');
        balanced++;
      }
      try { parse(B.N,named(B,perm),true); throw Error('accepted insufficient amplifier'); }
      catch(e) { if(e.message!=='insufficient pin radius') throw e; ++errors; }
    }
  }
  const bad=build([[0,1,2],[3,4,5],[6,7,8]],[0,5,6],[[0,3,6]],0,false);
  // Its plain build uses a last vertex in a different CCZ/marker configuration; the parser must reject.
  let rejected=false;
  try { parse(bad.N,bad.edges,false); } catch(e) { check(e.message==='Z/CCZ overlap','malformed gate witness');rejected=true; }
  check(rejected,'unrejected core anomaly');
  const cycle=build([[0,1,2,3],[4,5,6,7],[8,9,10,11]],[0,4,8],[[1,6,9],[2,5,10]],0,false);
  rejected=false;
  try { parse(cycle.N,cycle.edges,false); } catch(e) { check(e.message==='cyclic schedule','cyclic witness');rejected=true; }
  check(rejected,'unrejected cyclic constraints');
  textOrPrint({cells:vals,atlas:cellIndex.size,renamings:count,calibrated:balanced,weakPinsRejected:errors,contractions,malformed:2,passed:true});
}
function textOrPrint(x) { if(typeof text==='function') text(x); else console.log(JSON.stringify(x)); }
main();
