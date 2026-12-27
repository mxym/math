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
let S=new Map;for(let[t,k,n,B]of tightHighList(tightHighDecks().orbits))for(let b of B){let c=sourceCanon(b[4]);if(!S.has(c))S.set(c,b)}let base=[...S.values()].concat([0,1,5,6,8,9,10,11,13,14,16,17,18,24,25,28,29,31].map(i=>allBoards[i]));assert.equal(base.length,371);let classes=base.reduce((s,b)=>(s[b[0].length]=(s[b[0].length]||0)+1,s),{});assert.deepEqual(classes,{6:18,8:45,10:308});console.log('PASS',classes);if(process.argv.includes('--json'))console.log(JSON.stringify(base));
const P=127,N=33554304,FULL=P|N,pairs=[];
for(let x=0;x<7;x++)for(let y=x+1;y<7;y++)pairs.push([x,y]);
const B=base.map(([t,u,v,m,A])=>[u,v,A.map(r=>r.reduce((a,q,j)=>a+(q<<j),0))]);
function pop(x){x-=x>>>1&1431655765;x=(x&858993459)+(x>>>2&858993459);return((x+(x>>>4)&252645135)*16843009)>>>24}
function ix(x){let a=[];while(x){let t=x&-x;a.push(31-Math.clz32(t));x^=t}return a}
function nativeCheck(){let ct=[0,0,0];for(let [j,k,nb]of B){let E=pairs.filter(([x,y])=>nb[x]>>y&1);ct[E.length]++;for(let q of [j,k]){let [a,b]=pairs[q];for(let [x,y]of E)assert.equal([x,y].filter(t=>t==a||t==b).length,1);if(E.length)for(let m of ix(nb[a]&nb[b]&N))assert.equal(pop(nb[m]&N),0)}
if(E.length==2)assert.ok(pairs[j].every(x=>!pairs[k].includes(x)))}assert.deepEqual(ct,[18,45,308])}

function makeSchur(A){
 function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){let v=a%b;a=b;b=v}return a}
 return [0,1].map(h=>{let n=25-h,ix=Array.from({length:n},(_,i)=>i),C=ix.map((i)=>ix.map(j=>BigInt(h?(44*(i==j)+11*A[i][j]-2):(27*(i==j)-9*A[i][j]+1))).concat(ix.map(j=>BigInt(+(i==j)))));let prev=1n;
 for(let k=0;k<n;k++){let d=C[k][k];if(d<=0n)throw Error('basis not positive definite');for(let i=0;i<n;i++)if(i!=k){let b=C[i][k];for(let j=0;j<2*n;j++)if(j!=k){let q=d*C[i][j]-b*C[k][j];if(q%prev)throw Error('nonexact adjugate');C[i][j]=q/prev}C[i][k]=0n}prev=d}
 let num=C.map(v=>v.slice(n)),f=num.flat().reduce(gcd,prev),den=prev/f,Q=num.map(r=>r.map(t=>t/f));if(den>2n**51n||Q.flat().some(t=>t>2n**47n||t< -(2n**47n)))throw Error('unsafe Schur numerator');
 return [ix,String(den),Q.map(r=>r.map(String))]})
}
const C24=[],stats24=Array(9).fill(0),SH=new Map;
function rigid24(f,u,D,V,Hh,mode){
 let S=SH.get(f);if(!S){S=makeSchur(base[f][4]).map(([ix,dd,t])=>[ix,BigInt(dd),t.map(r=>r.map(BigInt))]);SH.set(f,S)}
 let pp=(1<<u)|D;
 for(let b=0;b<2;b++){let [ix,den,T]=S[b],z=ix.map(i=>BigInt(b?((pp>>i&1)?40:22*Hh[i]-48):((pp>>i&1)?15:24-18*Hh[i]))),v=ix.map(i=>BigInt((b?-2:1)+(b?11:-9)*(V>>i&1))),a=ix.map(i=>BigInt(i==u?63:(D>>i&1)?-63:0));
 let M=b?[z,v]:[a,z,v],std=b?[[960,40],[40,42]]:[[1512,0,-63],[0,360,15],[-63,15,28]],QQ=M.map(vec=>T.map(r=>r.reduce((s,h,j)=>s+h*vec[j],0n))),R=std.map((r,i)=>r.map((y,j)=>BigInt(y)*den-M[i].reduce((s,w,l)=>s+w*QQ[j][l],0n)));
 for(let i=0;i<R.length;i++){if(R[i][i]<0n)return false;for(let j=0;j<i;j++)if(R[i][i]*R[j][j]<R[i][j]*R[i][j])return false}
 if(!b&&R[0][0]*R[1][1]*R[2][2]+2n*R[0][1]*R[0][2]*R[1][2]<R[0][0]*R[1][2]**2n+R[1][1]*R[0][2]**2n+R[2][2]*R[0][1]**2n)return false;}return true}
let dcs=[];for(let t=0;t<1<<18;t++)if(pop(t)==11)dcs.push(t<<7);
for(let f=0;f<B.length;f++){let af=(base[f][0].length-6)/2;if(af>1)continue;let [qu,qv,n]=B[f];for(let qi of[qu,qv]){let [p,x]=pairs[qi],Q=(1<<p)|(1<<x)|(n[p]&n[x]),gate=Q&N;for(let u of ix(P&~Q)){let K=P^(1<<u),kRows=ix(K),dK=n.map(r=>pop(r&K));if(kRows.some(i=>n[i]&K))continue;for(let D of dcs){if(D&Q)continue;stats24[0]++;let ds=ix(D),M=N^D,ms=ix(M);if(ds.some(d=>n[d]&D))continue;let ep=4-pop(n[u]&D);if(ep<0||ep>1)continue;stats24[1]++;let j=ms.reduce((s,i)=>s+pop(n[i]&M),0)/2,sl=ds.reduce((s,i)=>s+(dK[i]-1)*(dK[i]-2)/2,0)+ms.reduce((s,i)=>s+(dK[i]-2)*(dK[i]-3)/2,0);if(sl+af>1)continue;stats24[2]++;
 for(let a=0;a<=1-sl-af;a++)for(let gk of a?[1<<p,1<<x]:[0]){let cnt=2+ep+a;for(let mb=0;mb<128;mb++)if(pop(mb)==cnt){let vm=ms.reduce((s,i,k)=>s+((mb>>k&1)<<i),0),v=gk|ep<<u|vm;stats24[3]++;
 if(n.some((r,i)=>pop(r&v)>2-(v>>i&1)))continue;let vl=ix(v);if(vl.some((i,z)=>vl.slice(0,z).some(h=>pop(n[i]&n[h])>=2-(n[i]>>h&1))))continue;stats24[4]++;
 let heights=n.map((r,i)=>pop(r&D)+(v>>i&1));let addE=ms.map(i=>heights[i]-(n[u]>>i&1));if(addE.some((z,k)=>z<0||z>1||z+pop(n[ms[k]]&M)>1)||addE.reduce((x,y)=>x+y,0)!=3+a-j)continue;
 let deg=(m)=>pop(n[m]&M)+addE[ms.indexOf(m)];if(a?ix(gate).some(i=>deg(i)!=0):ix(gate).every(i=>deg(i)!=0))continue;stats24[5]++;
 // T=16 and total defect15 at e=0.
 let ext=kRows.concat(ms);if(ext.reduce((sum,i)=>sum+(heights[i]-1)*(heights[i]-2)/2,0)>15||ext.some(i=>heights[i]>4))continue;stats24[6]++;
 if(!rigid24(f,u,D,v,heights))continue;stats24[7]++;C24.push([f,qi,u,D,v,a,ep]);}}}}}}

const INT24=new Map;function idi(s){if(!INT24.has(s))INT24.set(s,INT24.size+1);return INT24.get(s)}
function twoCore(r,back){let [f,q,u,D,V,a,ep]=r,n=B[f][2],K=P^(1<<u),M=N^D,cm=ix(K).concat(ix(M)),pa=pairs[q],key=(1<<pa[0])|(1<<pa[1])|(n[pa[0]]&n[pa[1]]),ord=cm.concat(back?[25,u]:[u,25]),va=(i,j)=> i==25?(j==25?0:V>>j&1):j==25?V>>i&1:n[i]>>j&1,mat=ord.map(i=>ord.map(j=>va(i,j))),U=ix(D),words=ord.map((i,j)=>j<13?[j<6?0:1,pop(n[i]&D)+(V>>i&1),+(!!(key>>i&1))].join('.'):'site'+j),co=words.map(t=>idi('a'+t));for(let z=0;z<5;z++)co=ord.map((_,i)=>idi([z,co[i],...ord.flatMap((x,j)=>mat[i][j]?[co[j]]:[]).sort((a,b)=>a-b)].join('x')));return [co.slice().sort((a,b)=>a-b).join(':'),co,mat,ord,U]}
let aa=C24.map(r=>twoCore(r,false)),bb=C24.map(r=>twoCore(r,true)),dict=new Map,spairs=[];for(let j=0;j<bb.length;j++){let k=bb[j][0],z=dict.get(k);if(!z)dict.set(k,z=[]);z.push(j)}for(let i=0;i<aa.length;i++)for(let j of dict.get(aa[i][0])||[])if(i<=j)spairs.push([i,j]);


const PStats=Array(3).fill(0);
function finalPair(i,j){let r=C24[i],s=C24[j], f=B[r[0]][2],g=B[s[0]][2],[key,X,U,ou,D]=aa[i],[_,Y,W,ow,E]=bb[j],L=Array.from({length:15},(_,x)=>Y.flatMap((y,j)=>y==X[x]?[j]:[])),ord=[...Array(15).keys()].sort((a,b)=>L[a].length-L[b].length),mp=Array(15).fill(-1);PStats[0]++;
function pt(a,b){return a==25?(b==25?0:r[4]>>b&1):b==25?r[4]>>a&1:f[a]>>b&1}function qt(a,b){return a==25?(b==25?0:s[4]>>b&1):b==25?s[4]>>a&1:g[a]>>b&1}
function rec(k,used){if(k<15){let v=ord[k];for(let y of L[v])if(!(used>>y&1)&&ord.slice(0,k).every(t=>U[t][v]==W[mp[t]][y])){mp[v]=y;rec(k+1,used|(1<<y));mp[v]=-1}return}
PStats[1]++;let A=U.map((rr,ii)=>rr.reduce((s,x,k)=>s+(x<<k),0)),d=D.map(z=>ou.reduce((s,x,k)=>s+(pt(z,x)<<k),0)),e=E.map(z=>ou.reduce((s,x,k)=>s+(qt(z,ow[mp[k]])<<k),0)),hiD=U.map((_,i)=>d.reduce((s,x,k)=>s+((x>>i&1)<<k),0)),hiE=U.map((_,i)=>e.reduce((s,x,k)=>s+((x>>i&1)<<k),0));for(let x=0;x<15;x++)for(let z=0;z<=x;z++)if(pop(A[x]&A[z])+pop(hiD[x]&hiD[z])+pop(hiE[x]&hiE[z])>(x==z?14:2-U[x][z]))return;PStats[2]++}rec(0,0)}
assert.deepEqual(stats24.slice(0,8),[1179360,121864,44227,2004835,727600,168995,10642,169]);assert(C24.every(([f,q,u,D,v,a,ep])=>base[f][0].length==6&&a==0&&ep==0));for(let [i,j]of spairs)finalPair(i,j);assert.deepEqual(PStats,[59,69,0]);
function pack(n,k){if(k==2)return Math.floor(n/2);return Math.floor(n*pack(n-1,k-1)/k)}assert.equal(pack(10,5),36);assert.deepEqual([pack(10,5),pack(9,4),pack(8,3),Math.floor(7/2),1,1],[36,18,8,3,1,1]);
console.log('PASS: 1179360 -> 169 complete physical 26-site heads; 59 pairs / 69 marked core isomorphisms -> 0. Joint k2 parallel-020 inverse cap 36.');