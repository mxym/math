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
 for(let t=4;t<=4;t++){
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
function sg(R,t,a,b,P,C,K,ng,ea){
 let N=bv(C),n=P.length,M=N.map(u=>P.reduce((s,i,j)=>s|(((R[u]>>i)&1)<<j),0)),e=P.map(u=>P.reduce((s,i,j)=>s|(((R[u]>>i)&1)<<j),0)),edges=[],one=[];
 for(let k=0;k<N.length;k++){let adj=R[N[k]]&C;if(!adj)one.push(M[k]);else{let j=N.indexOf(31-Math.clz32(adj));if(j>k)edges.push([M[k],M[j]])}}
 let tags=P.map((u,i)=>20*bc(R[u]&C)+one.reduce((s,m)=>s+((m>>i)&1),0)+128*bc(R[u]&(127^a)));
 let opt='',head='',nn=n*n;
 for(let [p,lut] of orders(n)){
  if(tags[p[0]]>tags[p[1]]||p.slice(2).some((x,i,z)=>i&&tags[z[i-1]]>tags[x]))continue;
  let ed=0;for(let c=0;c<n;c++)for(let d=0;d<c;d++)ed=2*ed+((e[p[c]]>>p[d])&1);
  let ee=edges.map(([i,j])=>Math.min(lut[i],lut[j])*32+Math.max(lut[i],lut[j])+32),oo=one.map(x=>lut[x]);
  let v=[...oo,...ee].sort((a,b)=>a-b);let val=String.fromCharCode(40+t,40+ea,40+ed,...v.map(x=>40+x))
  if(!opt||val<opt)opt=val;
 }
 if(!opt)throw Error('ord')
 return opt
}
function dat(r){
 let [id,k,t,a,b]=r,[tt,k1,k2,M,A]=base[id],R=A.map(row=>row.reduce((s,v,i)=>s|(v<<i),0)),P=127^a,N=(ALL^127)^b,C=P|N,K=ps[k==1?k1:k2],qp=bv(K),Q=K|(R[qp[0]]&R[qp[1]]&N),E=a|b,L=bv(C);
 let col=L.map(i=>(i<7?1:0)+4*((Q>>i)&1)),B=L.map(u=>L.map(v=>A[u][v])),src=L.map(x=>bc(R[x]&a)),sn=L.map(x=>bc(R[x]&b));
 for(let s=0;s<3;s++){let ncol=B.map((r,i)=>col[i]+'|'+r.map((e,j)=>e?col[j]:'!').filter(x=>x!=='!').sort().join('.'));let sort=[...new Set(ncol)].sort();col=ncol.map(x=>sort.indexOf(x));}
 let label=L.map(i=>(i<7?1:0)+4*((Q>>i)&1));let ec=L.map(i=>L.map(j=>bc(R[i]&R[j]&E))),tot=L.map(i=>L.map(j=>bc(R[i]&R[j]&(E|C))));
 return {R,L,C,Q,E,a,b,P,N,B,col,label,src,sn,ec,tot,t}
}
function lift2(f,g,fn){
 let n=f.L.length,opt=f.L.map((u,i)=>g.L.map((v,j)=>j).filter(j=>f.label[i]==g.label[j]&&f.col[i]==g.col[j]&&f.src[i]+g.sn[j]==f.sn[i]+g.src[j]&&f.src[i]+g.sn[j]<=2));
 if(opt.some(x=>x.length==0))return 0;
 let ord=opt.map((v,i)=>i).sort((a,b)=>opt[a].length-opt[b].length||bc(f.R[f.L[b]]&f.C)-bc(f.R[f.L[a]]&f.C)),mp=Array(n).fill(-1);
 let ct=0;
 function rec(s,us,n0,n2){if(s>=n){ct++;fn(f,g,mp);return}let i=ord[s];
  for(let j of opt[i]){
   if((us>>j)&1)continue;let h=f.src[i]+g.sn[j];
   if((h==0&&n0>=11)||(h==2&&n2>=8))continue;
   let ok=true;
   for(let u=0;u<s;u++){let k=ord[u],m=mp[k],ad=f.B[i][k];
    if(ad!=g.B[j][m]||f.tot[i][k]+g.ec[j][m]>2-ad){ok=false;break}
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
let sources=new Map,hit=new Map,c=[0,0,0,0],nc=[0,0,0,0],pairs=[];
function scan(id,fl){
 let G=base[id];for(let k of [1,2])lift(G,k,0,0,0,0,(R,t,a,b,P,n,K,ng)=>{
  if(!hard(R,t,a,b,P,n,K,ng))return;let v=8*bv(a).reduce((u,i)=>u+bc(R[i]&b),0);
  let s=sg(R,t,a,b,P,n,K,ng,v>>3);
  if(fl){(sources.get(s)??(sources.set(s,[]),sources.get(s))).push([id,k,t,a,b]);c[0]++;}
  else{c[1]++;if(!sources.has(s))return;c[2]++;c[3]+=sources.get(s).length;
   (hit.get(s)??(hit.set(s,[]),hit.get(s))).push([id,k,t,a,b]);
  }
 });
}
for(let i=0;i<371;i++)scan(i,1);console.log('source',sources.size,c[0]);
for(let id=0;id<371;id++){scan(id,0);if(id%45==44)console.log('progress',id,c)}
console.log('DONE',sources.size,hit.size,c);

let cache=new Map,cov=[0,0,0],bins={},ext=new Map, bx=[0,0],memo=new Map;function get(r){let t=r.join('/');if(!cache.has(t))cache.set(t,dat(r));return cache.get(t)};for(let [s,vv] of hit)for(let u of sources.get(s))for(let v of vv){if(u.join('/')>v.join('/'))continue;let f=get(u),g=get(v);cov[0]++;cov[1]+=lift2(f,g,(ff,gg,mp)=>{let d=onface(ff,gg,mp);if(d){cov[2]++;let key=u.join('/')+';'+v.join('/')+';'+d[0].join('.')+';'+d[1].map(x=>x.join('')).join();if(!ext.has(key)){ext.set(key,[u,v,mp.slice()]);let q=boards(f,g,mp,d[0],d[1],(rows,n,M)=>{bx[1]++;if(memo.size<3)memo.set(key,[u,v,mp.slice(),rows])});if(q)bx[0]++;}let nam=[u[0],v[0]];bins[nam]=(bins[nam]||0)+1}})}console.log('OVERLAY',cov,ext.size,Object.keys(bins).length,'BOARDS',bx);assert.deepEqual(c,[952,952,952,12610]);assert.equal(sources.size,116);assert.deepEqual(cov,[6781,828024,10802]);assert.equal(ext.size,8306);assert.deepEqual(bx,[0,0]);console.log('PASS: all tight-to-tight common-key 016 transfers with t=4 excluded.');