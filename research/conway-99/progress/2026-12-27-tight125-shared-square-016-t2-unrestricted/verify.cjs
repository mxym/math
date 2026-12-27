function near(sumOdd){let pair=[],tt=[],mp=new Map;for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)pair.push([i,j]);let pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return (((x+x>>>0) && ((x+(x>>>4))&0xf0f0f0f)*0x1010101)>>>24)};for(let i=0;i<128;i++)if(pc(i)==3){mp.set(i,tt.length);tt.push(i)}let ed=tt.map(b=>pair.reduce((s,[i,j],k)=>s+((b>>i&b>>j&1)?2**k:0),0));let subs=[],N=0;function go(z,one,two,arr,id){if(arr.length==6){if(pc(one)==sumOdd){subs.push([arr.slice(),id,one]);N++}return}for(let j=z;j<=35-(6-arr.length);j++){if(two&ed[j])continue;arr.push(j);go(j+1,one^ed[j],two|(one&ed[j]),arr,id+2**j);arr.pop()}}go(0,0,0,[],0);let PP=[];function perm(ch,t){if(!ch.length){PP.push(tt.map(b=>mp.get(t.reduce((s,j,i)=>s+((b>>i&1)<<j),0))));return}for(let i=0;i<ch.length;i++)perm(ch.filter((_,j)=>j!=i),t.concat(ch[i]))}perm([0,1,2,3,4,5,6],[]);let seen=new Set,or=[];for(let [g,id,one] of subs){if(seen.has(id))continue;let n0=seen.size;for(let P of PP)seen.add(g.reduce((s,j)=>s+2**P[j],0));or.push([g.map(i=>tt[i]),one,seen.size-n0])}let matches=[];function mm(a,t){if(!a.length){matches.push(t);return}for(let j=1;j<a.length;j++)mm(a.filter((_,j0)=>j0&&j0!=j),t.concat([[a[0],a[j]]]))}mm([0,1,2,3,4,5],[]);return {N,or,pair,matches}}
let r=near(4),assert=require('node:assert/strict');assert.equal(r.N,14070);assert.equal(r.or.length,8);
function templates(r){let pts=[];for(let [tt,odd,orbit] of r.or){let pairs=r.pair,as=tt.map(t=>[0,1,2,3,4,5,6].filter(j=>t>>j&1)),counts=pairs.map(([a,b])=>tt.filter(m=>(m>>a&m>>b)&1).length),od=pairs.map((t,j)=>j).filter(j=>counts[j]==1);for(let u of od)for(let v of od){if(u>=v||pairs[u].some(k=>pairs[v].includes(k)))continue;let ns=as.concat(pairs.filter((_,i)=>!counts[i]||i==u||i==v));if(ns.length!=18)throw Error('bad isolates');for(let M of r.matches){if(M.some(([a,b])=>as[a].filter(f=>as[b].includes(f)).length>1))continue;let A=Array.from({length:25},()=>Array(25).fill(0));for(let j=0;j<18;j++)for(let k of ns[j])A[k][7+j]=A[7+j][k]=1;for(let [i,j] of M)A[i+7][j+7]=A[j+7][i+7]=1;let bad=false;for(let i=0;i<25;i++)for(let j=0;j<i;j++)if(A[i].reduce((s,k,l)=>s+k*A[j][l],0)>2-A[i][j])bad=true;if(!bad)pts.push([tt,u,v,M,A]);}}}return pts}
const single=templates(r);function doubleboards(r){let pts=[];for(let [tt,odd,orbit] of r.or){let pairs=r.pair,as=tt.map(t=>[0,1,2,3,4,5,6].filter(j=>t>>j&1)),counts=pairs.map(([a,b])=>tt.filter(m=>(m>>a&m>>b)&1).length),od=pairs.map((t,j)=>j).filter(j=>counts[j]==1);let support=new Set(od.flatMap(i=>pairs[i]));let poss=pairs.map((_,i)=>i).filter(i=>pairs[i].every(j=>support.has(j))&&!counts[i]);for(let u of poss)for(let v of poss){if(u>=v||pairs[u].some(k=>pairs[v].includes(k)))continue;let ns=as.concat(pairs.filter((_,i)=>!counts[i]),[pairs[u],pairs[v]]);if(ns.length!=18)throw Error('bad isolates');for(let M of r.matches){if(M.some(([a,b])=>as[a].filter(f=>as[b].includes(f)).length>1))continue;let A=Array.from({length:25},()=>Array(25).fill(0));for(let j=0;j<18;j++)for(let k of ns[j])A[k][7+j]=A[7+j][k]=1;for(let [i,j] of M)A[i+7][j+7]=A[j+7][i+7]=1;let bad=false;for(let i=0;i<25;i++)for(let j=0;j<i;j++)if(A[i].reduce((s,k,l)=>s+k*A[j][l],0)>2-A[i][j])bad=true;if(!bad)pts.push([tt,u,v,M,A]);}}}return pts}
let double=doubleboards(r);assert.equal(single.length,28);assert.equal(double.length,5);
for(let [tt,u,v,M,A] of [...single,...double]){
 let miss=[0,1,2,3,4,5,6].filter(i=>tt.every(t=>!(t>>i&1)));
 assert.equal(miss.length,1);assert(M.filter(([j,k])=>tt[j]&tt[k]).length>=2);
 let p=miss[0],C=A[p].map((b,i)=>b?i:-1).filter(i=>i>=0);
 assert.equal(C.length,6);for(let c of C)assert.equal(A[c].reduce((s,x)=>s+x,0),2);
 for(let y=0;y<7;y++)if(y!=p)assert.equal(C.filter(c=>A[y][c]).length,1);
}
const ch=x=>x<2?0:x*(x-1)/2;
for(let d=0;d<=6;d++)assert.equal(ch(d),d-1+(d==0)+ch(Math.max(0,d-1)));
console.log('PASS 14070 labeled systems / 8 orbits, 28 single and 5 double boards; unique clean positive, >=2 positive caps, 6 distinct common negatives and three-unit sum arithmetic');

let allBoards=single.concat(double);let capData=[];
for(let [tt,u,v,M,A] of allBoards){
 let cap=0,paid=new Set;
 for(let key of [u,v]){let [x,y]=r.pair[key],g=[0,1,2,3,4,5].filter(i=>A[x][7+i]&&A[y][7+i]);
 if(!g.length)continue;assert.equal(g.length,1);let i=g[0],e=M.find(([a,b])=>i==a||i==b),j=e[0]+e[1]-i;
 if(A[x][7+j]||A[y][7+j]){cap++;let tag=e.join(':');assert(!paid.has(tag));paid.add(tag)}}
 capData.push(cap);
}
let perms=[];function per(a,v){if(!a.length){perms.push(v);return}for(let i of a)per(a.filter(x=>x!=i),v.concat(i))}per([0,1,2,3,4,5,6],[]);
let orbit=new Map;
for(let j=0;j<allBoards.length;j++){let [tt,u,v,M,A]=allBoards[j],best='zz';
 for(let p of perms){let tr=m=>p.reduce((w,k,i)=>w+((m>>i&1)<<k),0),P=[u,v].map(k=>tr(r.pair[k].reduce((w,i)=>w+(1<<i),0))).sort((a,b)=>a-b),N=M.map(([a,b])=>[tr(tt[a]),tr(tt[b])].sort((c,d)=>c-d).join(':')).sort();let c=JSON.stringify([N,P]);if(c<best)best=c}
 if(!orbit.has(best))orbit.set(best,[]);orbit.get(best).push(j)}
assert.equal(orbit.size,20);let h=[0,0,0];
for(let a of orbit.values()){assert(a.every(j=>capData[j]==capData[a[0]]));h[capData[a[0]]]++}assert.deepEqual(h,[10,6,4]);
for(let idx of [4,7]){
 let A=allBoards[idx][4],x=idx==4?5:6,S=[1,7,8,10,11];
 const co=(i,j)=>A[i].reduce((s,b,k)=>s+b*A[j][k],0);
 let demand=S.reduce((s,j)=>s+2-A[x][j]-co(x,j),0);assert.equal(demand,9);
 // One zero additional common neighbor already seeing x may never see two points of S.
 for(let i=0;i<5;i++)for(let j=0;j<i;j++)assert.equal(2-A[S[i]][S[j]]-co(S[i],S[j]),0);
 assert.equal(14-A[x].reduce((s,b)=>s+b,0),8)
}
console.log('PASS canonical 20 = 10 no-cap + 6 single-cap + 4 two-cap; two single-cap orbit price 9>8, leaving 4+4 payer types.');
function tightHighDecks(){let T=[],pos={},pm=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)for(let k=j+1;k<7;k++){let m=(1<<i)|(1<<j)|(1<<k);pos[m]=T.length;T.push(m)}
let basis=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++)basis.push([(1<<i)|(1<<j)|(1<<k),(1<<i)|(1<<j)|64,(1<<i)|(1<<k)|64,(1<<j)|(1<<k)|64].reduce((s,m)=>s|(1n<<BigInt(pos[m])),0n));const pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24};
let prev=0n,ss=new Set,raw=[0,0];for(let i=1;i<1<<20;i++){prev^=basis[31-Math.clz32(i&-i)];let w=pc(Number(prev&0xffffffffn))+pc(Number(prev>>32n));if(w!=8&&w!=10)continue;let L=T.filter((x,j)=>(prev>>BigInt(j))&1n),can=true;for(let i=0;i<7&&can;i++)for(let j=0;j<i;j++)if(L.filter(m=>m>>i&m>>j&1).length>2){can=false;break}if(can){raw[(w-8)/2]++;ss.add(prev)}}function rec(P,unused){if(!unused.length){pm.push(T.map(m=>P.reduce((s,x,i)=>s+((m>>i&1)<<x),0)));return}for(let i of unused)rec(P.concat(i),unused.filter(x=>x!=i))};rec([],[0,1,2,3,4,5,6]);let orbits=[];while(ss.size){let b=ss.values().next().value,tf=T.map((x,i)=>(b>>BigInt(i))&1n?i:-1).filter(i=>i>=0),cnt=0;for(let f of pm){let m=tf.reduce((s,i)=>s|(1n<<BigInt(pos[f[i]])),0n);if(ss.delete(m))cnt++}orbits.push([tf.map(i=>T[i]),cnt])}return {raw,orbits}}

function tightHighList(orbits){const bits=m=>Array.from({length:7},(_,i)=>i).filter(i=>m>>i&1),pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24};let pairs=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)pairs.push(1<<i|1<<j);let cases=[];
for(let [tt,sz]of orbits){let a=(tt.length-6)/2,unused=pairs.filter(m=>!tt.some(t=>(t&m)==m)),boards=[],kks=0,nms=0;
 for(let e1 of unused)for(let e2 of unused){if((a==2&&e2<=e1)||(e1&e2))continue;let [x,y]=bits(e1),[w,z]=bits(e2);for(let [b,c]of [[1<<x|1<<w,1<<y|1<<z],[1<<y|1<<w,1<<x|1<<z]]){if(!(unused.includes(b)&&unused.includes(c)))continue;kks++;let P=a==2?[e1,e2]:[e1],Z=a==2?0:e2,N=tt.slice();for(let q of unused){if(q==Z)continue;N.push(q);if(q==b||q==c)N.push(q)}if(N.length!=18)throw 'bad';
let M=[],n=tt.length,adj=Array(25).fill(0);function add(i,j){adj[i]|=1<<j;adj[j]|=1<<i}for(let e of P){let[i,j]=bits(e);add(i,j)}for(let k=0;k<18;k++)for(let i of bits(N[k]))add(i,k+7);
function allowed(){for(let i=0;i<25;i++)for(let j=0;j<i;j++)if(pc(adj[i]&adj[j])>2-((adj[i]>>j)&1))return false;return true}
if(!allowed())continue;
function go(us){if(!us){nms++;if(allowed())boards.push([tt,pairs.indexOf(b),pairs.indexOf(c),M.slice(),adj.map(m=>Array.from({length:25},(_,i)=>m>>i&1))]);return}let i=31-Math.clz32(us&-us);us^=1<<i;for(let j=i+1;j<n;j++)if((us>>j)&1&&pc(tt[i]&tt[j])<=1){add(i+7,j+7);M.push([i,j]);if(allowed())go(us^(1<<j));M.pop();adj[i+7]^=1<<(j+7);adj[j+7]^=1<<(i+7)}}go((1<<n)-1)
}}cases.push([tt,kks,nms,boards])}return cases}

function sourceCanon(A){let P=[0,1,2,3,4,5,6],N=Array.from({length:18},(_,i)=>i+7),ne=A.map(r=>r.reduce((s,x,i)=>s|(BigInt(x)<<BigInt(i)),0n));const n=25,bit=i=>1n<<BigInt(i),adj=P.concat(N).map(i=>P.concat(N).map(j=>Number(Boolean(ne[i]&bit(j))))),C=Array(7).fill(1).concat(Array(18).fill(2));
let colors=C;for(let s=0;s<25;s++){let sig=adj.map((row,i)=>colors[i]+'|'+row.map((a,j)=>[a,colors[j]]).filter(([a])=>a).map(z=>z[1]).sort((a,b)=>a-b).join('.'));let all=[...new Set(sig)].sort(),cc=sig.map(x=>all.indexOf(x));let num=new Set(colors).size;colors=cc;if(all.length==num)break}
let splits=new Map;for(let i=0;i<7;i++){(splits.get(colors[i])??(splits.set(colors[i],[]),splits.get(colors[i]))).push(i)}
let pp=[...splits.keys()].sort((a,b)=>a-b).map(k=>splits.get(k)),per=[];function tr(i,l){if(i==pp.length){per.push(l);return}function rr(a,ord){if(!a.length){tr(i+1,l.concat(ord));return}for(let x of a)rr(a.filter(y=>y!=x),ord.concat(x))}rr(pp[i],[])}tr(0,[]);
const ixN=N.map((l,i)=>N.map((k,j)=>Number(Boolean(ne[l]&bit(k)))?j:-1).filter(x=>x>=0)),pr=P.map(i=>P.map(k=>Number(Boolean(ne[i]&bit(k)))));let cp=[];for(let j=0;j<18;j++)if(!ixN[j].length)cp.push([j]);else if(ixN[j].length==1&&ixN[ixN[j][0]].length==1&&ixN[j][0]>j)cp.push([j,ixN[j][0]]);else if(ixN[j].length==2)cp.push([j,...ixN[j]]);
let min=null,saves=[];for(let pm of per){let masks=N.map(i=>pm.reduce((s,j,k)=>s+(Number(Boolean(ne[i]&bit(P[j])))<<k),0)),E=pm.flatMap((i,j)=>pm.slice(0,j).map(k=>pr[i][k])).join('');
let ls=cp.map(cc=>{let l=cc.slice();if(l.length==2)l.sort((i,j)=>masks[i]-masks[j]);if(l.length==3&&masks[l[2]]<masks[l[1]])[l[1],l[2]]=[l[2],l[1]];return [l.length+'.'+l.map(i=>masks[i].toString(16).padStart(2,'0')).join('.'),l]}).sort((a,b)=>a[0].localeCompare(b[0],'en'));let key=E+'|'+ls.map(z=>z[0]).join(':');if(min===null||key<min){min=key;saves=[]}if(key==min)saves.push([pm,ls,masks])}
return min}
let S=new Map;for(let[t,k,n,B]of tightHighList(tightHighDecks().orbits))for(let b of B){let c=sourceCanon(b[4]);if(!S.has(c))S.set(c,b)}let base=[...S.values()].concat([0,1,5,6,8,9,10,11,13,14,16,17,18,24,25,28,29,31].map(i=>allBoards[i]));assert.equal(base.length,371);let classes=base.reduce((s,b)=>(s[b[0].length]=(s[b[0].length]||0)+1,s),{});assert.deepEqual(classes,{6:18,8:45,10:308});console.log('PASS',classes);if(process.argv.includes('--json'))console.log(JSON.stringify(base));const bc=z=>{z-=z>>>1&0x55555555;z=(z&0x33333333)+(z>>>2&0x33333333);return ((z+(z>>>4)&0x0f0f0f0f)*0x01010101)>>>24};
const bv=m=>{let a=[];for(;m;m&=m-1)a.push(31-Math.clz32(m&-m));return a};
const comb=(m,k)=>{let out=[];function r(m,k,s){if(!k){out.push(s);return}for(;m;m&=m-1)r(m- (m&-m),k-1,s|(m&-m))}r(m,k,0);return out}
const ps=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)ps.push((1<<i)|(1<<j));
const prs=x=>{let out=[];function r(a,b){if(!b.length)out.push(a);for(let k=0;k<b.length;k++)r([...a,b[k]],[...b.slice(0,k),...b.slice(k+1)])}r([],x);return out};
let lutm=new Map();function cm(m,k){let key=m*16+k;if(!lutm.has(key))lutm.set(key,comb(m,k));return lutm.get(key)}
const dx=[53,77,83,106,154,166,169,212], dom={};for(let t=2;t<=4;t++){let U=new Set;for(let a of cm(255,t))for(let ord of prs(bv(a)))for(let b of cm(255,8-t)){let cols=bv(b).map(j=>ord.reduce((v,i,k)=>v|((dx[i]>>j&1)<<k),0)).sort((a,b)=>a-b);U.add(cols.reduce((v,i)=>v*16+i,0))}dom[t]=U}
const PAY=[353,355,356,358,360,362,363,365], ALL=(1<<25)-1;
function lift(G,k,masked,Dmask,Cmask,phase,teststage){
 let counters=[0,0,0],R=G[4].map(row=>row.reduce((s,v,i)=>s|(v<<i),0)), K=ps[G[k]], Ctip=bv(K);
 let N=ALL^127, ng=N&R[Ctip[0]]&R[Ctip[1]];if(bc(ng)!=2)throw Error('key');
 for(let t=2;t<=2;t++){
 for(let a of cm(127^K,t)){
  let al=bv(a),P0=127^a,p=bv(P0),nbs=R.map(v=>bc(v&a));
  if(al.some(x=>R[x]&a))continue;
  // all common sites have height at most two; a site with >2 selected neighbours must be among the removed negatives
  let nreq=0;for(let i=7;i<25;i++)if(nbs[i]>2)nreq|=1<<i;
  if((nreq&ng)||bc(nreq)>8-t)continue;
  let maskA=R.map(v=>al.reduce((s,j,k)=>s|(((v>>j)&1)<<k),0));
  // T positives common with a source have at most 2 D neighbours
  if(p.some(x=>nbs[x]>2))continue;
  let oP=Ctip.concat(p.filter(i=>!(K>>i&1)));
  for(let b0 of cm(N^(ng|nreq),8-t-bc(nreq))){
   let b=b0|nreq;let sel=bv(b);
   if(sel.some(x=>R[x]&b))continue;
   if(al.some(x=>bc(R[x]&b)<4-t)||p.some(x=>bc(R[x]&b)>2))continue;
   let cols=sel.map(i=>maskA[i]).sort((x,y)=>x-y).reduce((s,v)=>s*16+v,0);if(!dom[t].has(cols))continue;
   const nc=N^b;
   counters[t-2]++;
   if(teststage)teststage(R,t,a,b,oP,nc,K,ng,k,G);
  }
 }
 }
 return counters
}
function zeroRows(A){let n=A.length, masks=A.map(r=>r.reduce((t,x,j)=>t+x*2**j,0)),pc=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24},rem=A.map((r,i)=>r.map((a,j)=>2-a-pc(masks[i]&masks[j]))),forbid=A.map((r,i)=>r.reduce((s,a,j)=>s+(((j!=i)&&!rem[i][j])?2**j:0),0)),N=[...Array(10)].map(()=>[]);for(let m=0;m<1<<18;m++){let k=pc(m);if(k<=9)N[k].push(m<<7)}let rows=[];for(let U=0;U<128;U++){let k=pc(U);for(let V of N[k+2]){let mask=U|V,ok=true;for(let i=0;i<n;i++){if(((mask>>i)&1)&&((mask&forbid[i])||pc(mask&masks[i])>1)||!((mask>>i)&1)&&pc(mask&masks[i])>2){ok=false;break}}if(ok)rows.push(mask)}}return {rows,rem}}const proJs={};
function pro(t){
 if(proJs[t])return proJs[t];let k=8-t, temp=new Map, lut=new Map;
 // Ordered physical B sites -> table of row masks in the full 016.
 for(let mk of cm(255,k)){let bb=bv(mk), rest=bv(255^mk);for(let cols of prs(bb)){
  let raw=dx.map(r=>cols.reduce((w,c,j)=>w+((r>>c&1)<<j),0));if(new Set(raw).size<8)throw Error('duplicate restricted rows');
  let keys=prs(rest).map(rr=>raw.map((v,j)=>v*8+rr.reduce((s,z,i)=>s|((dx[j]>>z&1)<<i),0)).sort((x,y)=>x-y).join('.'));let key=keys.sort()[0];if(temp.has(key))continue;temp.set(key,1);
  // First 2/3 rows may be any selected A, their order records the physical A ordering.
  for(let mask of cm(255,t))for(let aa of prs(bv(mask))){
   let emp=raw.filter((_,i)=>!(mask>>i&1)), need=rest.map(z=>aa.reduce((s,u,j)=>s|(((dx[u]>>z)&1)<<j),0));
   let lk=aa.reduce((s,j)=>s*64+raw[j],0);(lut.get(lk)??(lut.set(lk,[]),lut.get(lk))).push([emp,need])
  }
 }}
 proJs[t]=lut;return lut
}
let boardstate=new Map;
function setup(G){
 if(boardstate.has(G))return boardstate.get(G);let r=zeroRows(G[4]).rows;let data={rows:r,byA:new Map};boardstate.set(G,data);return data
}
function bank(G,t,A){
 let d=setup(G);if(d.byA.has(A))return d.byA.get(A);
 let dc=new Set,extra=new Map,pr=Array.from({length:1<<t},()=>[]), aa=bv(A);
 for(let row of d.rows){let u=row&127,n=row>>>7;
  if(!(u&A)){dc.add(n);for(let x=n;x;x&=x-1){let b=x&-x,w=n^b;extra.set(w,(extra.get(w)||0)|b)}}
  if(bc(u&~A)<=1){let k=aa.reduce((s,pp,j)=>s|((u>>pp&1)<<j),0);pr[k].push(n)}
 }
 pr=pr.map(x=>[...new Set(x)].sort((a,b)=>bc(a)-bc(b)));
 let data=[dc,extra,pr,new Map];d.byA.set(A,data);return data
}
function probe(R,t,am,bm,G){
 const [dd,ee,pr,cache]=bank(G,t,am);let b=bm>>>7;
 if(cache.has(b))return cache.get(b);
 const aa=bv(am),bb=bv(bm),K=1<<bb.length,bt=Array(K).fill(0);for(let m=1;m<K;m++){let v=m&-m;bt[m]=bt[m^v]|(1<<(bb[31-Math.clz32(v)]-7))}
 let code=0;for(let x of aa)code=code*64+bb.reduce((s,j,u)=>s|((R[x]>>j&1)<<u),0);
 let slots=pro(t).get(code),good=[],ap=Array(1<<t).fill(-1);
 if(slots)for(let [l,n]of slots){
  if(l.some(s=>!dd.has(bt[s])&&!((ee.get(bt[s])||0)&~b)))continue;
  if(n.some(s=>(ap[s]<0&&(ap[s]=Number(pr[s].some(v=>!(v&b)))),!ap[s])))continue;
  good.push([l,n]);
 }
 cache.set(b,good.length>0);return good.length>0
}
function forest(R,S,T,others){
 let li=bv(S),len=li.length,mat=li.map(()=>[]),edges=0;
 for(let i=0;i<len;i++)for(let j=0;j<i;j++){
  let old=bc(R[li[i]]&R[li[j]]&others);
  if(old>1)return false;
  if(old){mat[i].push(j);mat[j].push(i);if(mat[i].length>2||mat[j].length>2)return false;edges++;}
 }
 let seen=0;for(let i=0;i<len;i++)if(!(seen>>i&1)){let s=[i],k=0,e=0;seen|=1<<i;
  for(let j=0;j<s.length;j++){let u=s[j];k++;e+=mat[u].length;for(let v of mat[u])if(!(seen>>v&1)){seen|=1<<v;s.push(v)}}if(e>=2*k)return false;
 }
 return true
}
function hard(R,t,a,b,P,C,K,ng){
 let rem=ALL^(a|b);return forest(R,a,b,rem)&&forest(R,b,a,rem)
}
const permCache=new Map
function orders(n){
 if(permCache.has(n))return permCache.get(n)
 let V=[];
 for(let q of [[0,1],[1,0]])for(let x of prs(Array.from({length:n-2},(_,i)=>i+2))){
  let v=q.concat(x),lut=Array.from({length:1<<n},(_,k)=>v.reduce((s,b,j)=>s|(((k>>b)&1)<<j),0)); V.push([v,lut]);
 }
 permCache.set(n,V);return V
}
const ocache=new Map;
function Pords(n,q){
 let key=n+':'+q;if(ocache.has(key))return ocache.get(key);
 let rr=[...Array(n)].map((_,i)=>i),c=rr.filter(i=>i<2),a=rr.filter(i=>i>=2&&i<q+2),b=rr.filter(i=>i>=q+2);
 let V=[];for(let x of prs(c))for(let y of prs(a))for(let z of prs(b)){
  let p=x.concat(y,z);V.push([p,Array.from({length:1<<n},(_,k)=>p.reduce((s,b,j)=>s|(((k>>b)&1)<<j),0))])};ocache.set(key,V);return V
}
function pcan(R,t,a,b,P,n,K,ng,G){
 let pl=bv(K).concat(bv(a),bv((127^a)^K)),N=bv(ALL^127),
 masks=N.map(v=>pl.reduce((u,j,k)=>u|(((R[v]>>j)&1)<<k),0)),q=N.map(i=>b>>i&1),g=pl.map(i=>pl.reduce((u,j,k)=>u|(((R[i]>>j)&1)<<k),0)),E=[],S=[];
 for(let k=0;k<N.length;k++){let adj=R[N[k]]&(ALL^127);if(!adj)S.push(k);else{let j=31-Math.clz32(adj)-7;if(j>k)E.push([k,j])}}
 let tags=pl.map(u=>bc(R[u]&(ALL^127))+20*bc(R[u]&b)+128*bc(R[u]&127));let opt=null;
 for(let [p,lut] of Pords(7,t)){
  if(p.some((x,i)=>i&&i!=2&&i!=t+2&&tags[p[i-1]]>tags[x]))continue;
  let ed=0;for(let c=0;c<7;c++)for(let d=0;d<c;d++)ed=2*ed+(g[p[c]]>>p[d]&1);
  let nm=masks.map((m,i)=>lut[m]+128*q[i]);let ps=E.map(([i,j])=>[Math.min(nm[i],nm[j]),Math.max(nm[i],nm[j])]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
  let vv=[ed>>10,ed&1023,...S.map(i=>nm[i]).sort((a,b)=>a-b),511,...ps.flat()];
  let s=String.fromCharCode(...vv);if(opt===null||s<opt)opt=s
 }
 return opt
}
function halls(R,t,a,b,P,C,K,ng,ea,ag,no26=true){
 let N=bv(C),ac=R.map(r=>bc(r&a)),bv0=R.map(r=>bc(r&b)),M=0,forced=0,d2=0,Pset=127^a;
 let old=0,freeP=0;for(let i of P){let cc=bc(R[i]&Pset);old+=cc;if(!cc&&bv0[i]<2)freeP|=1<<i}
 if(ag<old/2||ag-old/2>t)return [];
 for(let i of N){let cc=bc(R[i]&C);
  if(ag>0&&(ng>>i&1)&&cc)return [];
  if(!cc&&!(ag>0&&(ng>>i&1)))M|=1<<i;else if(cc)d2++;
  if(bv0[i]>ac[i])forced|=1<<i
 }
 let free=3+ag-d2/2-bc(forced);if(free<0||forced&~M||free>bc(M^forced))return [];
 let outs=[];
 function Tvalid(pivot,Q,minus,extraP,extraM,isol){
  let p=0,m=0;
  for(let i=0;i<25;i++){let s=3*Number(i==pivot)-(R[pivot]>>i&1)+(minus?-Q[i]:Q[i]);if(s>1||s< -1)return false;if(s>0)p|=1<<i;else if(s<0)m|=1<<i}
  if(bc(p)+extraP>5||bc(m)+extraM>16||isol&&(R[pivot]&p))return false;
  let edges=0;for(let i of bv(p)){let k=bc(R[i]&p);if(k>1)return false;edges+=k}if(edges>2)return false;
  for(let i of bv(m))if((R[i]&m)||bc(R[i]&p)>2)return false;
  return true
 }

 for(let J of cm(freeP,ag-old/2)){
  if(ag&&bv(K).reduce((s,i)=>s+bc(R[i]&Pset)+(J>>i&1),0)!=ag)continue;
  let HP=new Map,zero=[];for(let i of P){let h=bv0[i]+(J>>i&1);if(h<ac[i]||h>2)break;HP.set(i,h);if(!h)zero.push(i)}
  if(HP.size!=P.length||zero.length>1||zero.length&&ea!=8)continue;
  let z=zero[0],p2=P.reduce((s,i)=>s+Number(HP.get(i)==2),0);
  for(let rest of cm(M^forced,free)){
   let H=rest|forced,hm=Array(25).fill(0),num0=zero.length,num2=p2,ws=[],ok=true;
   if(!bv(ng).some(i=>!(R[i]&C)&&!(H>>i&1)))continue;
   for(let i of P)hm[i]=HP.get(i);
   for(let i of N){let h=ac[i]+(H>>i&1);if(h>2||h<bv0[i]){ok=false;break}hm[i]=h;if(!h)num0++; if(h==2){ws.push(i);num2++}}
   if(!ok||num0>11||num2>8||ws.length>1||zero.length||ws.length)continue;
   if(ws.length&&zero.length&&!(R[ws[0]]>>z&1))continue;
   let Q=hm.map((h,i)=>a>>i&1?1:b>>i&1?0:i<7?2-h:-h);
   if(zero.length&&!Tvalid(z,Q,true,0,2,false))continue;
   if(ws.length&&!Tvalid(ws[0],Q,false,bv0[ws[0]],2-ac[ws[0]],!zero.length))continue;
   outs.push([H,J,hm])
  }
 }
 return outs
}
function sg2(R,t,a,b,P,C,ea,H,J,hm,rev){
 let N=bv(C),n=P.length,M=N.map(u=>P.reduce((s,i,j)=>s|(((R[u]>>i)&1)<<j),0)),e=P.map(u=>P.reduce((s,i,j)=>s|(((R[u]>>i)&1)<<j),0)),edges=[],one=[],hc=N.map(i=>{let x=bc(R[i]&b),y=H>>i&1;return 4*hm[i]+(rev?2*y+x:2*x+y)});
 for(let k=0;k<N.length;k++){let adj=R[N[k]]&C;if(!adj)one.push(k);else{let j=N.indexOf(31-Math.clz32(adj));if(j>k)edges.push([k,j])}}
 let pc=P.map(u=>{let x=bc(R[u]&a),y=J>>u&1;return 4*hm[u]+(rev?2*y+x:2*x+y)}),tags=P.map((u,i)=>128*pc[i]+bc(R[u]&C));let opt='';
 for(let [p,lut] of orders(n)){
  if(tags[p[0]]>tags[p[1]]||p.slice(2).some((x,i,z)=>i&&tags[z[i-1]]>tags[x]))continue;
  let ed=0;for(let c=0;c<n;c++)for(let d=0;d<c;d++)ed=2*ed+((e[p[c]]>>p[d])&1);
  let z=M.map((m,i)=>32*hc[i]+lut[m]),uv=one.map(i=>z[i]).sort((a,b)=>a-b),
  ee=edges.map(([i,j])=>[Math.min(z[i],z[j]),Math.max(z[i],z[j])]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
  let val=String.fromCharCode(40+t,40+ea,40+ed,...p.map(i=>40+pc[i]),...uv.map(i=>40+i),2047,...ee.flat().map(x=>40+x));if(!opt||val<opt)opt=val
 }
 return opt
}
let sources=new Map,hit=new Map,c=[0,0,0,0],pieces=[0,0];function scanG(id,fl,tg){let G=base[id],seen=new Set,ag=(G[0].length-6)/2;for(let kk of[1,2])lift(G,kk,0,0,0,0,(R,t,a,b,P,n,K,ng,k,G)=>{
 if(!hard(R,t,a,b,P,n,K,ng))return; let ckey=pcan(R,t,a,b,P,n,K,ng,G);if(seen.has(ckey))return;seen.add(ckey);if(!probe(R,t,a,b,G))return;
 let ea=bv(a).reduce((s,v)=>s+bc(R[v]&b),0);
 for(let dest of tg){let hs=halls(R,t,a,b,P,n,K,ng,ea,dest);if(!hs.length)continue;pieces[fl?0:1]++; for(let[H,J,hm]of hs){
  let s=(fl?ag+':'+dest:dest+':'+ag)+sg2(R,t,a,b,P,n,ea,H,J,hm,!fl);
  if(fl){(sources.get(s)??(sources.set(s,[]),sources.get(s))).push([id,k,t,a,b,H,J]);c[0]++}
  else{c[1]++;if(!sources.has(s))continue;c[2]++;c[3]+=sources.get(s).length;(hit.get(s)??(hit.set(s,[]),hit.get(s))).push([id,k,t,a,b,H,J]);}
 }}
 });boardstate.delete(G)
}
function dat(r){
 let [id,k,t,a,b]=r,[tt,k1,k2,M,A]=base[id],R=A.map(row=>row.reduce((s,v,i)=>s|(v<<i),0)),P=127^a,N=(ALL^127)^b,C=P|N,K=ps[k==1?k1:k2],qp=bv(K),Q=K|(R[qp[0]]&R[qp[1]]&N),E=a|b,L=bv(C);
 let col=L.map(i=>(i<7?1:0)+4*((Q>>i)&1)),B=L.map(u=>L.map(v=>A[u][v])),src=L.map(x=>bc(R[x]&a)),sn=L.map(x=>bc(R[x]&b));
 for(let s=0;s<3;s++){let ncol=B.map((r,i)=>col[i]+'|'+r.map((e,j)=>e?col[j]:'!').filter(x=>x!=='!').sort().join('.'));let sort=[...new Set(ncol)].sort();col=ncol.map(x=>sort.indexOf(x));}
 let label=L.map(i=>(i<7?1:0)+4*((Q>>i)&1));let ec=L.map(i=>L.map(j=>bc(R[i]&R[j]&E))),tot=L.map(i=>L.map(j=>bc(R[i]&R[j]&(E|C))));
 let pred=L.map(u=>u<7?bc(R[u]&b)+(r[6]>>u&1):bc(R[u]&a)+(r[5]>>u&1));let ca=L.map(x=>L.map(y=>Boolean(R[x]&R[y]&a))), cb=L.map(x=>L.map(y=>Boolean(R[x]&R[y]&b)));
 return {R,L,C,Q,E,a,b,P,N,B,col,label,src,sn,ec,tot,t,ca,cb,pred}
}
function lift2(f,g,fn){
 let n=f.L.length,opt=f.L.map((u,i)=>g.L.map((v,j)=>j).filter(j=>f.pred[i]==g.pred[j]&&f.label[i]==g.label[j]&&f.col[i]==g.col[j]&&f.src[i]+g.sn[j]==f.sn[i]+g.src[j]&&f.src[i]+g.sn[j]<=2));
 if(opt.some(x=>x.length==0))return 0;
 let ord=opt.map((v,i)=>i).sort((a,b)=>opt[a].length-opt[b].length||bc(f.R[f.L[b]]&f.C)-bc(f.R[f.L[a]]&f.C)),mp=Array(n).fill(-1);
 let ct=0;
 function rec(s,us,n0,n2){if(s>=n){ct++;fn(f,g,mp);return}let i=ord[s];
  for(let j of opt[i]){
   if((us>>j)&1)continue;let h=f.src[i]+g.sn[j];
   if((h==0&&n0>=11)||(h==2&&n2>=8))continue;
   let ok=true;
   for(let u=0;u<s;u++){let k=ord[u],m=mp[k],ad=f.B[i][k];
    if(ad!=g.B[j][m]||f.tot[i][k]+g.ec[j][m]>2-ad||f.ca[i][k]&&g.cb[j][m]||f.cb[i][k]&&g.ca[j][m]){ok=false;break}
   }
   if(ok){mp[i]=j;rec(s+1,us|1<<j,n0+Number(h==0),n2+Number(h==2));mp[i]=-1}
  }
 }
 rec(0,0,0,0);return ct
}
function onface(f,g,mp){
 let axes=bv(f.a).map(x=>[0,x]).concat(bv(g.b).map(x=>[1,x]),bv(f.b).map(x=>[0,x]),bv(g.a).map(x=>[1,x]));
 let ex=axes.map(([s,x])=>mp.reduce((z,j,i)=>z|(((s?g.R[x]>>g.L[j]:f.R[x]>>f.L[i])&1)<<i),0));
 let heads=axes.map(([s,x],i)=>axes.map(([t,y],j)=>s==t?(s?g.R[x]:f.R[x])>>y&1:(i>>3)==(j>>3)?0:-1));
 // same-shore old and new common neighbors can only claim the eight deficient pairs of that shore.
 for(let i=0;i<16;i++)for(let j=0;j<i;j++){
  let cnt=bc(ex[i]&ex[j]),s=(i>>3)==(j>>3);
  if((s&&cnt>1)||cnt>2||(!s&&heads[i][j]==1&&cnt>1))return null
 }
 for(let k=0;k<2;k++){let done=0,nb=Array(8).fill(0);for(let i=0;i<8;i++)for(let j=0;j<i;j++)if(ex[8*k+i]&ex[8*k+j]){nb[i]|=1<<j;nb[j]|=1<<i}
  if(nb.some(x=>bc(x)>2))return null;
  for(let i=0;i<8;i++)if(!(done>>i&1)){let q=[i],tw=0;done|=1<<i;for(let j=0;j<q.length;j++){let s=q[j];tw+=bc(nb[s]);for(let m of bv(nb[s]&~done)){done|=1<<m;q.push(m)}}if(tw==2*q.length&&q.length<8)return null;}
 }
 return [ex,heads]
}
function boards(f,g,mp,ex,H,fn){
 const n=f.L.length,M0=f.L.map((u,i)=>f.L.reduce((s,v,j)=>s|(f.B[i][j]<<j),0));const near=f.L.map((x,k)=>ex.reduce((u,v,i)=>u|((v>>k&1)<<i),0));
 let opt=[],demand=[];
 for(let i=0;i<16;i++){
  let k=i<8?8:0,force=0,ban=0;
  for(let j=0;j<8;j++){let h=H[i][k+j],com=bc(ex[i]&ex[k+j]);if(h==1)force|=1<<j;if(h==0||com>=2)ban|=1<<j}
  if(force&ban)return 0;
  let demands=M0.map((m,j)=>[near[j]>>k&255,2-(ex[i]>>j&1)-bc(m&ex[i])]);demand.push(demands)
  let poss=cm(255,4).filter(r=>(r&force)==force&&!(r&ban)&&demands.every(([m,c])=>bc(r&m)<=c));if(!poss.length)return 0;opt.push(poss)
 }
 let ord=Array.from({length:8},(_,i)=>i).sort((i,j)=>opt[i].length-opt[j].length),arr=Array(8).fill(0);let total=0;
 function rec(s,colAvail){
  if(s==8){for(let j=0;j<8;j++)for(let k=0;k<j;k++){
   let n=bc(colAvail[j][0]&colAvail[k][0]);if(n<1||n>2-bc(ex[8+j]&ex[8+k]))return
   }total++;fn(arr.slice(),near,M0);return
  }
  let i=ord[s];
  for(let r of opt[i]){
   let ok=true;for(let h=0;h<s;h++){let j=ord[h],nc=bc(r&arr[j]);if(nc<1||nc>2-bc(ex[i]&ex[j])){ok=false;break}}
   if(!ok)continue;
   let cs=colAvail.map((ls,j)=>ls.filter(v=>((v>>i^r>>j)&1)==0));if(cs.some(x=>!x.length))continue;
   arr[i]=r;rec(s+1,cs);
  }
 }
 rec(0,opt.slice(8));return total;
}
const isoD=new Set;for(let p of prs([0,1,2,3,4,5,6,7]))isoD.add(dx.map(r=>p.reduce((s,u,i)=>s|(((r>>u)&1)<<i),0)).sort((a,b)=>a-b).join('.'));
function gm33(F,G,mp,rows,near,M0){
 let n=F.L.length,k=8-F.t,cM=M0.slice(),dM=near.slice();
 for(let i=0;i<16;i++){cM.push(mp.reduce((s,j,u)=>s|(((near[u]>>i)&1)<<u),0));dM.push(i<8?rows[i]<<8:rows.reduce((v,r,j)=>v|(((r>>(i-8))&1)<<j),0))}
 let mat=cM.map((c,i)=>dM.reduce((s,_,j)=>(s.push(j<n?(c>>j)&1:(dM[i]>>(j-n))&1),s),[]));
 return [cM,dM,mat]
}
function quickPSD(mat){return [0,1].every(h=>{let v=mat.map((r,i)=>r.map((a,j)=>BigInt(h?44*Number(i==j)+11*a-2:27*Number(i==j)-9*a+1))),prev=1n;for(let k=0;k<mat.length;k++){let p=v[k][k];if(p<0n)return false;if(!p){for(let j=k+1;j<mat.length;j++)if(v[k][j]!==0n)return false;continue}for(let i=k+1;i<mat.length;i++)for(let j=i;j<mat.length;j++){let num=p*v[i][j]-v[i][k]*v[k][j];assert.equal(num%prev,0n);let u=num/prev;if(i==j&&u<0n)return false;v[i][j]=v[j][i]=u}prev=p}return true})}
let dc=new Map;function get(r){let z=r.join('/');if(!dc.has(z))dc.set(z,dat(r));return dc.get(z)}
let count=[0,0,0,0,0,0,0],outputs=[];function evals(m,keep){
 for(let [s,gs]of m)for(let g of gs)for(let f of sources.get(s)){
  if(!keep(f,g))continue;let ff=get(f),gg=get(g);count[0]++;count[1]+=lift2(ff,gg,(F,G,p)=>{
   let zz=onface(F,G,p);if(!zz)return;count[2]++;
   let bx=boards(F,G,p,zz[0],zz[1],(arr,near,M0)=>{count[4]++;if(!isoD.has(arr.slice().sort((a,b)=>a-b).join('.')))return;count[5]++;let geom=gm33(F,G,p,arr,near,M0);if(!quickPSD(geom[2]))return;count[6]++;outputs.push([f,g,p.slice(),arr]);});if(bx)count[3]++;
  });
 }
 m.clear();if(dc.size>1200)dc.clear();
}
function outerm(F,G,p,arr){
 let e=onface(F,G,p);if(!e)throw Error('no onface');let ex=e[0];let near=F.L.map((x,k)=>ex.reduce((u,v,i)=>u|(((v>>k)&1)<<i),0)),M0=F.L.map((u,i)=>F.L.reduce((s,v,j)=>s|(F.B[i][j]<<j),0));
 return gm33(F,G,p,arr,near,M0);
}
const zeroCache=new Map;
function outrows(f,g,mp,bd,id){
 let [cc,dd,mat]=outerm(f,g,mp,bd),n=17,t=f.t,k=8-t, cp=cc.map(bc),failC=Array(33).fill(0),failD=Array(33).fill(0);
 let dem=[66,...mat.map(r=>14-r.reduce((s,v)=>s+v,0))];for(let i=0;i<33;i++)for(let j=0;j<i;j++){
  let v=2-mat[i][j]-bc(cc[i]&cc[j])-bc(dd[i]&dd[j]);dem.push(v);if(!v){if(i<17)failC[j]|=1<<i;else failD[j]|=1<<(i-17);if(j<17)failC[i]|=1<<j;else failD[i]|=1<<(j-17)}
 }
 let M=4*0+dem.length,cover=Array(M).fill(0),cells=[],rep=[],hcnt=[11,64,8];for(let i=0;i<17;i++)hcnt[bc(dd[i]&255)]--;
 let opts=new Map,aa=bv(f.a),bb=bv(f.b);if(!zeroCache.has(id))zeroCache.set(id,zeroRows(base[id][4]).rows);
 for(let row of zeroCache.get(id)){
  let a=aa.reduce((s,v,i)=>s|((row>>v&1)<<i),0),b=bb.reduce((s,v,i)=>s|((row>>v&1)<<i),0);
  let ac=bc(a),bn=bc(b);if(ac>2||bn>2)continue;
  let key=ac*4+bn;if(!opts.has(key)){let v=[];for(let h=Math.max(ac,bn);h<=2;h++)if(hcnt[h]>0)for(let i of cm((1<<k)-1,h-ac))for(let j of cm((1<<t)-1,h-bn))v.push((i<<t)|(j<<(8+k)));opts.set(key,v)}
  let c=f.L.reduce((s,i,j)=>s|((row>>i&1)<<j),0);let s0=bv(c);
  for(let o of opts.get(key)){let d=o|a|(b<<8),s=s0.concat(bv(d).map(j=>j+17));if(s.some(i=>(c&failC[i])||(d&failD[i])))continue;
   let ok=true;for(let i=0;i<33;i++)if(bc(c&cc[i])+bc(d&dd[i])>2-(i<17?(c>>i&1):(d>>(i-17)&1))){ok=false;break}if(!ok)continue;
   let js=[0,...s.map(i=>1+i)];for(let v=0;v<s.length;v++)for(let w=0;w<v;w++)js.push(34+(s[v]*(s[v]-1))/2+s[w]);
   for(let ix of js)cover[ix]++;cells.push(js);rep.push([c,d])
  }
 }
 return [dem,cells,rep,cover,mat]
}


function canon33(mat,init) {
 const n=mat.length, adj=mat.map(r=>r.map((v,i)=>v?i:-1).filter(i=>i>=0)), idx=Array.from({length:n},(_,i)=>i);
 function iterate(c){while(true){let ss=idx.map(i=>('0'+c[i]).slice(-2)+'|'+adj[i].map(j=>('0'+c[j]).slice(-2)).sort().join('.'));let un=[...new Set(ss)].sort(),nc=ss.map(s=>un.indexOf(s));if(nc.every((x,i)=>x==c[i]))return nc;c=nc;}}
 let best=null,perm=null;
 function rec(c){c=iterate(c);let cl=Math.max(...c)+1;if(cl==n){let ord=idx.slice().sort((a,b)=>c[a]-c[b]);let key=ord.map(v=>init[v]).join('')+'|'+ord.map(i=>ord.map(j=>mat[i][j]).join('')).join('/'); if(best==null||key<best){best=key;perm=ord}return}
 let gs=Array.from({length:cl},()=>[]);idx.forEach(i=>gs[c[i]].push(i));let group=gs.filter(x=>x.length>1).sort((a,b)=>a.length-b.length||c[a[0]]-c[b[0]])[0];
 for(let i of group){let d=c.slice();d[i]=cl;rec(d)}
 }rec(init);return [best,perm];
}
function geomkey(rec){let [x,y,p,b]=rec,F=dat(x),G=dat(y),m=outerm(F,G,p,b)[2],t=F.t;return canon33(m,F.L.map(i=>i<7?0:1).concat(Array(t).fill(2),Array(8-t).fill(3),Array(8-t).fill(4),Array(t).fill(5)));}
for(let id=0;id<371;id++)scanG(id,1,[0,1,2]);console.log('SOURCE',c);
for(let id=0;id<371;id++){scanG(id,0,[0,1,2]);evals(hit,(f,g)=>f.join('/')<=g.join('/'));if(id%60===59)console.log('STEP',id,count);}
console.log('DONE',c,count);
const seenU=new Map;let repsU=[];for(let r of outputs){let [key]=geomkey(r);if(!seenU.has(key)){seenU.set(key,repsU.length);repsU.push(r)}}assert.equal(outputs.length,980);assert.equal(repsU.length,425);
const rawU=require('fs').readFileSync(require('path').join(__dirname,'prices.tsv'),'utf8').trim().split(/\r?\n/);const cpU=[];for(let q of rawU){let [a,b,bb]=q.split(/\s+/);a=+a;b=+b;assert(b===4&&a>=0&&a<4);let w=JSON.parse(require('zlib').inflateSync(Buffer.from(bb,'base64')));for(let i=0;i<w.length;i++){assert(!cpU[a+b*i]);cpU[a+b*i]=w[i]}}
assert.equal(cpU.length,425);let totalRowsU=0,mR=0,MR=-Infinity,maids=0;for(let i=0;i<425;i++){let [f,g,p,b]=repsU[i],[d,rr]=outrows(dat(f),dat(g),p,b,f[0]),ww=Array(d.length).fill(0),ta=0;
assert(Array.isArray(cpU[i]));for(let[j,k]of cpU[i]){assert(Number.isSafeInteger(k)&&k&&j>=0&&j<d.length&&!ww[j]);ta+=Math.abs(k);ww[j]=k}assert(Number.isSafeInteger(ta)&&ta<Number.MAX_SAFE_INTEGER/100);assert(d.every(x=>x>=0&&x<=66));
let cost=d.reduce((s,a,j)=>s+a*ww[j],0);assert(cost<0,'not strict on '+i);mR=Math.min(mR,cost);MR=Math.max(MR,cost);for(let row of rr){let v=0;for(let j of row)v+=ww[j];assert(v>=0,'invalid row '+i)}totalRowsU+=rr.length;maids=Math.max(maids,ta);}
console.log('PASS, unit 026:',outputs.length,repsU.length,totalRowsU,mR,MR,maids);
