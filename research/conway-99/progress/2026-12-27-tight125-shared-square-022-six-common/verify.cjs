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
function zeroRows(A){let n=A.length, masks=A.map(r=>r.reduce((t,x,j)=>t+x*2**j,0)),pc=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24},rem=A.map((r,i)=>r.map((a,j)=>2-a-pc(masks[i]&masks[j]))),forbid=A.map((r,i)=>r.reduce((s,a,j)=>s+(((j!=i)&&!rem[i][j])?2**j:0),0)),N=[...Array(10)].map(()=>[]);for(let m=0;m<1<<18;m++){let k=pc(m);if(k<=9)N[k].push(m<<7)}let rows=[];for(let U=0;U<128;U++){let k=pc(U);for(let V of N[k+2]){let mask=U|V,ok=true;for(let i=0;i<n;i++){if(((mask>>i)&1)&&((mask&forbid[i])||pc(mask&masks[i])>1)||!((mask>>i)&1)&&pc(mask&masks[i])>2){ok=false;break}}if(ok)rows.push(mask)}}return {rows,rem}}
const N=((1<<25)-1)^127, ALL=(1<<25)-1;
function t1base(id,opt={}){
 let G=base[id],gr=G[4], R=gr.map(r=>r.reduce((a,v,i)=>a|(v<<i),0)),Z=zeroRows(gr).rows,alpha=(G[0].length-6)/2,c=Array(9).fill(0),rec=[];
 for(let kn of [1,2]){let K=ps[G[kn]],pp=bv(K),ng=R[pp[0]]&R[pp[1]]&N;for(let z of bv(127^K)){
 let S=127^(1<<z),s=R.map(x=>bc(x&S)),pE=bv(S).reduce((a,i)=>a+s[i],0)/2;if(pE)continue;
 let V=Z.filter(h=>bc(h&S)<=1&&((h&K)==(h&S)));
 let ds=R.map(x=>bc(x&N));let candidates=new Map,forced=0;
 for(let a of bv(N))if(s[a]<1||s[a]>3)throw Error('base');
 for(let B of cm(N^ng,10)){
  if(bv(B).some(i=>R[i]&B))continue;
  let e=bc(R[z]&B);if(e!==3&&e!==4)continue;
  let M=N^B,bm=bv(M),em=bm.reduce((a,i)=>a+bc(R[i]&M),0)/2;
  let p1=M&bm.reduce((a,i)=>a|(Number(s[i]===1)<<i),0),p2=bm.reduce((a,i)=>a|(Number(s[i]===2)<<i),0),p3=bm.reduce((a,i)=>a|(Number(s[i]===3)<<i),0),mM=bm.reduce((a,i)=>a|(Number(!!(R[i]&M))<<i),0);
  if(p1&mM)continue;
  let rowreq=p1|(mM&p2),rowfor=B|p3;
  // Noncrossing case: every existing match within M must persist.  Compute candidate new positive row exactly.
  c[0]++;
  for(let v of V){if((v&rowfor)||(v&rowreq)!=rowreq||((v>>z)&1)!=4-e)continue;
   let ag=bc(v&S),m3=p3|(v&p2);if(bc(m3)!=3+ag+em||(mM&~m3))continue;
   if(ag&&(ng&m3)||!(ng&~m3))continue;
   c[1]++;
   let dem=R.map((r,i)=>i==z?0:B>>i&1?4-((r>>z)&1):bc(r&B)+((v>>i)&1)-((r>>z)&1));dem.push(4-((v>>z)&1));
   if(dem.some(y=>y<0||y>10))continue;
   
{let qv=Array(26).fill(0),M=N^B,P=127^(1<<z),cost=0,h0=0,pr3=0,pr4=0,pr1=0,m2=0;for(let i of bv(M|P)){let h=bc(R[i]&B)+((v>>i)&1),q=(P>>i&1)?2-h:-h;qv[i]=q;if(q< -2||q>1){cost=2;break}if(q==1||q== -2)cost++;if(P>>i&1){pr3+=h==3;pr4+=h==4;pr1+=h==1}else{h0+=h==0;m2+=h==2}}
 if(cost>1||h0+pr3+2*pr4-pr1-m2!==10)continue;
 // A signed-unit q has three positives, the two pivots and a common or still unplaced positive.
 // A nonunit q has only the pivots positive, and the unique -2 must touch both.
 let pp=bv(M|P).filter(i=>qv[i]==1),ww=bv(M|P).filter(i=>qv[i]==-2),unit=false,non=false;
 let hm=(M|P);
 if(!ww.length&&!(v>>z&1)){unit=[R[z],v].every(nb=>bv(nb&hm).every(i=>qv[i]==-1));}
 if(!pp.length&&(!ww.length||(R[z]>>ww[0]&v>>ww[0]&1))){let a=v>>z&1,miss=1-a;non=[R[z],v].every(nb=>bv(nb&hm).filter(i=>qv[i]==0).length<=miss);
  if(ww.length&&non)non=bv(R[ww[0]]&hm).every(i=>qv[i]>=0);
 }
 if(!unit&&!non)continue;}
opt.early(id,kn,z,B,v,dem,rec,c,R);
  }
 }}
 }return [c,rec]
}
const tab=new Map;function cod(id,k,z,B,v,d,R,rev){
 let key=ps[base[id][k]],P=bv(key).concat(bv((127^(1<<z))^key)),M=bv(N^B),posList=R.map((r,i)=>P.reduce((s,j,n)=>s|(((r>>j)&1)<<n),0)),pairs=[],sing=[];
 for(let i of M){let j=bv(R[i]&(N^B));if(!j.length)sing.push(i);else if(j[0]>i)pairs.push([i,j[0]])}
 let edge=(i)=>((R[i]>>z&1)*(rev?1:2)+(v>>i&1)*(rev?2:1)),deg=(i)=>bc(R[i]&B)*(rev?1:8)+d[i]*(rev?8:1),side=P.map(i=>32*edge(i)+deg(i)),extra=M.map(i=>bc(R[i]&(N^B))),ht=R.map((_,i)=>edge(i)*64+deg(i)),best='';
 if(!tab.has(6)){let ta=[];for(let a of [[0,1],[1,0]])for(let b of prs([2,3,4,5])){let ord=a.concat(b),lu=Array.from({length:64},(_,t)=>ord.reduce((s,i,k)=>s|((t>>i&1)<<k),0));ta.push([ord,lu])}tab.set(6,ta)}
 for(let [ord,lu]of tab.get(6)){if(side[ord[0]]>side[ord[1]]||ord.slice(2).some((j,k,a)=>k&&side[a[k-1]]>side[j]))continue;
  let val=i=>ht[i]*64+lu[posList[i]],sg=sing.map(val).sort((a,b)=>a-b),ed=pairs.map(([i,j])=>{let u=val(i),v=val(j);return [Math.min(u,v),Math.max(u,v)]}).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
  let t=String.fromCharCode(v>>z&1,...ord.map(i=>side[i]),...sg,32767,...ed.flat());if(!best||t<best)best=t;
 }return best
}

function pt(r,rev){let [id,k,z,B,v]=r,G=base[id],A=G[4],R=A.map((x,i)=>x.reduce((n,b,j)=>n|(b<<j),0)|(((v>>i)&1)<<25));R.push(v);
 let K=ps[G[k]],S=127^(1<<z),M=N^B,axes=bv(B),L=bv(K).concat(bv(S^K),bv(M),rev?[25,z]:[z,25]),R0=L.map(i=>L.reduce((u,j,k)=>u|(((R[i]>>j)&1)<<k),0)),U=L.map(i=>axes.reduce((u,j,k)=>u|(((R[i]>>j)&1)<<k),0)),V=axes.map(i=>L.reduce((u,j,k)=>u|(((R[i]>>j)&1)<<k),0)),tags=L.map((i,j)=>j<2?0:j<6?1:j<14?2:j-11);
 let gap=L.map((i,l)=>L.map((j,m)=>2-((R[i]>>j)&1)-bc(R0[l]&R0[m])-bc(U[l]&U[m]))),fp=U.map((u,i)=>bc(u)+8*bc(R0[i]&63)+64*bc(R0[i]&16320)+1024*((R0[i]>>>14)&3)),cl=tags.slice();for(let t=0;t<2;t++){let row=R0.map((m,i)=>[cl[i],...bv(m).map(j=>cl[j]).sort((a,b)=>a-b)].join('/'));let u=[...new Set(row)].sort();cl=row.map(x=>u.indexOf(x))}
 return {r,R,U,V,R0,L,gap,tags,cl};
}
function gl(f,g,hnd){let n=16,R=f.R0,G=g.R0,P=R.map((x,i)=>G.map((y,j)=>j).filter(j=>f.cl[i]==g.cl[j]&&f.tags[i]==g.tags[j]));if(P.some(x=>!x.length))return 0;
 let ord=[...P.keys()].sort((i,j)=>P[i].length-P[j].length||bc(R[j])-bc(R[i])),mp=Array(16).fill(0),joins=0;
 function rec(h,us){if(h==16){joins++;hnd(f,g,mp);return}
  let i=ord[h];for(let j of P[i]){if(us>>j&1)continue;let ok=true;
    for(let l=0;l<h;l++){let k=ord[l],m=mp[k];if((R[i]>>k&1)!=(G[j]>>m&1)||bc(g.U[j]&g.U[m])>f.gap[i][k]){ok=false;break}}
    if(!ok)continue;mp[i]=j;rec(h+1,us|1<<j)
  }
 }rec(0,0);return joins
}

const config=new Map(),ct=[0,0,0,0,0],by=[0,0,0,0],memo=new Map;function get(r){let key=r.join('/');if(!memo.has(key))memo.set(key,pt(r,false));return memo.get(key)}
let ids=[...Array(45).keys(),...Array.from({length:18},(_,i)=>353+i)];
function phase(rev){for(let id of ids){t1base(id,{early:(id,k,z,B,v,d,rec,ct0,R)=>{
 let alpha=(base[id][0].length-6)/2,S=127^(1<<z),beta=bc(v&S),M=N^B,sl=2-alpha-beta,spent=bv(B).filter(i=>bc(R[i]&S)==3).length+bv(M).filter(i=>bc(R[i]&S)==1).length;if(spent>sl)return;
 let key=cod(id,k,z,B,v,d,R,rev);if(!rev){(config.get(key)??(config.set(key,[]),config.get(key))).push([id,k,z,B,v]);ct[0]++;by[2*alpha+beta]++}
 else{ct[1]++;let ar=config.get(key);if(!ar)return;ct[2]++;let r=[id,k,z,B,v],G=pt(r,true);for(let x of ar)if(x.join('/')<=r.join('/')){ct[3]++;ct[4]+=gl(get(x),G,()=>{});}}
 }});}}
phase(false);phase(true);console.log('full',ct,'number of one-source boards by a,a-prime',by,'keys',config.size);assert.deepEqual(ct,[280,280,31,74,0]);assert.deepEqual(by,[280,0,0,0]);assert.equal(config.size,104);console.log('PASS: no witness at any rank');
