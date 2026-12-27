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
let counters=Array(10).fill(0),cuts22=[],SC=new Map;
function conj22(f,A,D){if(!SC.has(f))SC.set(f,makeSchur(base[f][4])[0]);let[xi,den,T]=SC.get(f),sites=ix(A|D),v=0n;for(let i of sites)for(let j of sites)v+=BigInt(T[i][j])*(((A>>i&1)==(A>>j&1))?1n:-1n);return 63n*v<=22n*BigInt(den)}
for(let f=0;f<B.length;f++){if(base[f][0].length!=8)continue;let[u,v,n]=B[f];for(let q of[u,v]){let[p,x]=pairs[q],diag=1<<p|1<<x,gates=n[p]&n[x]&N,Q=diag|gates;for(let K=0;K<128;K++){if(pop(K)!=5||(K&diag)!=diag||ix(K).reduce((s,i)=>s+pop(n[i]&K),0)!=2)continue;let A=P^K,DK=n.map(r=>pop(r&K));if(ix(N).some(i=>DK[i]==0||DK[i]>3))continue;counters[0]++;
let rootCost=Object.fromEntries(ix(N).map(i=>[i,DK[i]]));function rec(i,D,d,ec){if(ec>1||d>9||d+25-i<9)return;if(i<25){if(DK[i]>=2)rec(i+1,D,d,ec);if(DK[i]<=2&&!(gates>>i&1))rec(i+1,D|1<<i,d+1,ec+pop(n[i]&D));return}counters[1]++;let M=N^D,ms=ix(M),lmax=4-ms.reduce((s,i)=>s+pop(n[i]&M),0)/2,ra=ix(A).map(x=>4-pop(n[x]&D)),ks=ix(K),h=ks.map(i=>pop(n[i]&D)),rr=ms.map(i=>pop(n[i]&A)),T=h.reduce((s,z)=>s+z,0)-rr.reduce((s,z)=>s+z,0);
if(ra.some(z=>z< -1||z>2)||h.some(z=>z>4))return;
let possible=[];for(let e=ec;e<=1;e++)for(let ed=0;ed<=e;ed++){let l=lmax-ed; if(l<0||l>9||T-l!=6+ec+ed)continue;let av=(ra[0]+ra[1])+e-ed;if(av<0||av>4||Math.max(0,av-2)>2-pop(n[ix(A)[0]]&n[ix(A)[1]]))continue; let hp=h.reduce((s,z)=>s+(z-1)*(z-2)/2,0);for(let ep=0;ep<512;ep++){if(pop(ep)!=l)continue;let ok=true,zz=[];for(let j=0;j<9;j++){let nm=ms[j],k=ep>>j&1,z=rr[j]+k; if(pop(n[nm]&M)+k>1||(gates>>nm&1)&&k>0||z-pop(n[nm]&D)<0||z-pop(n[nm]&D)>2){ok=false;break}zz.push(z)}if(!ok||hp+zz.reduce((s,z)=>s+(z-1)*(z-2)/2,0)>11-5*e)continue;possible.push([e,ed,ep]);}}if(!possible.length)return;counters[2]++;if(!conj22(f,A,D))return;counters[3]++;cuts22.push([f,K,D,Q,possible]);}
rec(7,0,0,0)}}}
console.log('CUTS',counters,cuts22.length,cuts22.reduce((s,x)=>s+x[4].length,0));


function checkEnergy22(u){if(u.length>10)return u[10];const [f,K,D,Q,cc,hc,c0,e,eD,eE]=u,A=P^K,n=B[f][2],[ids,de,raw]=SC.get(f),den=BigInt(de),T=raw.map(r=>r.map(BigInt)),signed=ids.map(i=>63n*BigInt((A>>i&1)-(D>>i&1))), aa=e&&!eE?ix(A):[-1],ds=e&&!eD?ix(D):[-1],fixed=eD?ix(D).filter(i=>n[i]&D):[];
let quad=(v,w)=>v.reduce((t,x,i)=>t+x*T[i].reduce((s,q,j)=>s+q*w[j],0n),0n),d1=1386n*den-quad(signed,signed);
for(let a of aa)for(let d of ds){let flagged=new Set(fixed.concat([a,d].filter(i=>i>=0))),w=ids.map(i=>BigInt(((A|D)>>i&1)?13-18*flagged.has(i):22-18*hc[cc.indexOf(i)])),d2=BigInt(286-72*e)*den-quad(w,w),cross=quad(w,signed);if(d1>=0n&&d2>=0n&&d1*d2>=cross*cross){u.push(true);return true}}
u.push(false);return false}
const I22=new Map,lab=v=>{if(!I22.has(v))I22.set(v,I22.size+1);return I22.get(v)};let rows22=[],g22={};for(let [f,K,D,Q,PP] of cuts22){let n=B[f][2],M=N^D,A=P^K,cc=ix(K|M),eD=ix(D).reduce((s,i)=>s+pop(n[i]&D),0)/2;
for(let [e,eE,ep]of PP){let hc=cc.map((i,j)=>j<5?pop(n[i]&D):pop(n[i]&A)+(ep>>(j-5)&1)),c0=null;c0=cc.map((i,j)=>lab(['b',j<5?0:1,+(!!(Q>>i&1)),hc[j],pop(n[i]&A)-pop(n[i]&D)].join(':')));
for(let h=0;h<5;h++)c0=cc.map(i=>lab([h,c0[cc.indexOf(i)],...cc.flatMap((j,k)=>n[i]>>j&1?[c0[k]]:[]).sort((a,b)=>a-b)].join('_')));
let ky=c0.slice().sort((a,b)=>a-b).join('.')+':'+e,root=[f,K,D,Q,cc,hc,c0,e,eD,eE];if(!g22[ky])g22[ky]=[];g22[ky].push(rows22.length);rows22.push(root)}}
let pr22=[];for(let g of Object.values(g22))for(let k=0;k<g.length;k++)for(let l=k;l<g.length;l++){let p=rows22[g[k]],q=rows22[g[l]];if(p[8]==q[9]&&p[9]==q[8])pr22.push([g[k],g[l]])}console.log('candidate',rows22.length,Object.keys(g22).length,pr22.length);
let ct=[0,0,0,0],cp=new Map;for(let[ia,ib]of pr22){let f=rows22[ia],g=rows22[ib],F=B[f[0]][2],H=B[g[0]][2],S=f[1]|(N^f[2]),L=g[1]|(N^g[2]),cx=f[4],cy=g[4],o=cx.map((x,i)=>i).sort((i,j)=>g[6].filter(q=>q==f[6][i]).length-g[6].filter(q=>q==f[6][j]).length),mp=[],used=0;ct[0]++;function rec(z){if(z==o.length){ct[1]++;for(let i=0;i<cx.length;i++){let x=cx[i],y=mp[x];if(pop(F[x])+pop(H[y]&~L)>14)return;for(let j=0;j<i;j++){let x2=cx[j],y2=mp[x2];if(pop(F[x]&F[x2])+pop(H[y]&H[y2]&~L)>2-(F[x]>>x2&1))return}}ct[2]++;if(checkEnergy22(f)&&checkEnergy22(g))ct[3]++;return}let i=o[z],x=cx[i];for(let j=0;j<cy.length;j++){let y=cy[j];if(g[6][j]!=f[6][i]||(used>>y&1)||o.slice(0,z).some(k=>(F[x]>>cx[k]&1)!=(H[y]>>mp[cx[k]]&1)))continue;mp[x]=y;used+=1<<y;rec(z+1);used-=1<<y}}rec(0)}console.log('SIM',ct);assert.deepEqual(ct,[373037,953388,812,0]);console.log('PASS all common-edge 5-positive unit-022 tight pairs impossible');