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
let proj20=new Map;
function pay20(f,A,D){let L=proj20.get(f);if(!L){let [ix,den,Q]=makeSchur(base[f][4])[0];L=[BigInt(den),Q.map(r=>r.map(BigInt))];proj20.set(f,L)}const [den,Q]=L,xs=ix(A|D);let x=0n;for(let i of xs)for(let j of xs)x+=((A>>i&1)==(A>>j&1)?1n:-1n)*Q[i][j];return 63n*x<=20n*den}

let ZP=new Map;function unaryProj(f,ss,tt,h,C,floorOnly=false){let z=ZP.get(f);if(!z){try{z=makeSchur(base[f][4]).map(([ids,den,T])=>{let dd=BigInt(den),Q=T.map(r=>r.map(BigInt));let mx=Q.flat().reduce((s,x)=>s+(x<0n?-x:x),0n);if((ids.length==24?2304n:3969n)*mx+2500n*dd>=2n**53n)throw Error('need exact arbitrary');return[ids,Number(den),T.map(r=>r.map(Number))]});}catch(ex){z='exact'}ZP.set(f,z)}if(z=='exact')return exact20(f,ss,tt,h,C);
 let K1=(ss|tt),sg=Array.from({length:25},(_,i)=>63*((ss>>i&1)-(tt>>i&1))),height=Array(25).fill(0);C.forEach((x,k)=>height[x]=h[k]);let delta=[];
 for(let b=0;b<2;b++){let [ids,den,T]=z[b],v=ids.map(i=>((K1>>i&1)?(b?48:11):(b?22*height[i]-40:20-18*height[i]))),Q=v.map((_,i)=>T[i].reduce((s,w,j)=>s+w*v[j],0)),rem=(b?960:220)*den-v.reduce((s,w,j)=>s+w*Q[j],0);if(!Number.isSafeInteger(rem))throw 'bad';if(rem<0)return false;
 if(!b){let Sf=ids.reduce((s,i)=>s+sg[i]*T[i].reduce((t,w,j)=>t+w*sg[j],0),0),F=1260*den-Sf,cross=ids.reduce((s,i)=>s+sg[i]*Q[i],0);if(F<0||BigInt(F)*BigInt(rem)<BigInt(cross)*BigInt(cross))return false}}return true}

let EX20=new Map;function exact20(f,ss,tt,h,C){if(!EX20.has(f))EX20.set(f,makeSchur(base[f][4]).map(([ids,de,Q])=>[ids,BigInt(de),Q.map(r=>r.map(BigInt))]));let q=EX20.get(f),u=ss|tt;for(let k=0;k<2;k++){let [ids,de,T]=q[k],v=ids.map(i=>BigInt(u>>i&1?(k?48:11):(k?22*h[C.indexOf(i)]-40:20-18*h[C.indexOf(i)]))),sg=ids.map(i=>63n*BigInt((ss>>i&1)-(tt>>i&1))),qt=(x,y)=>x.reduce((m,a,i)=>m+a*T[i].reduce((b,t,j)=>b+t*y[j],0n),0n),vw=BigInt(k?960:220)*de-qt(v,v);if(vw<0n)return false;if(!k){let s1=1260n*de-qt(sg,sg),cr=qt(sg,v);if(s1<0n||s1*vw<cr*cr)return false}}return true}
let profiles=[[6,49,21,3,0],[6,48,24,0,1],[7,46,24,2,0],[8,43,27,1,0],[9,40,30,0,0]],sel=[],ctr={};
for(let f=0;f<B.length;f++){let[u,v,n]=B[f],a=(base[f][0].length-6)/2;if(a>1)continue;for(let q of[u,v])for(let p of pairs[q]){let x=pairs[q].find(z=>z!=p),K=(1<<p)|(1<<x),A=P^K,Q=K|(n[p]&n[x]),gates=ix(Q&N);if(pop(n[p]&A)!=a||pop(n[x]&A))continue;
for(let b=a?0:1;b<=1;b++){let ss=ctr[[a,b]]??(ctr[[a,b]]=[0,0,0,0]),hh=[...ix(K).map(i=>+(i==p))];
for(let mask=0;mask<1<<18;mask++){if(pop(mask)!=5)continue;let D=mask<<7;if(D&Q||pop(n[p]&D)+b!=1||n[x]&D)continue;ss[0]++;if(ix(D).some(i=>n[i]&D))continue;let ms=ix(N^D),L=b+3-ms.reduce((s,i)=>s+pop(n[i]&(N^D)),0)/2,oo=ms.map(i=>[0,1].filter(z=>pop(n[i]&(N^D))+z<=1&&pop(n[i]&A)+z<=4&&pop(n[i]&A)+z>=pop(n[i]&D)&&(!(b&&gates.includes(i))||!z&&!pop(n[i]&(N^D)))));if(L<0||oo.some(x=>!x.length)||ix(A).some(i=>pop(n[i]&D)>4))continue;ss[1]++;
if(!pay20(f,A,D))continue;ss[2]++;let zs=[],ok=false;function rec(j,sum){if(sum>L||sum+13-j<L)return;if(j==13){if(sum!=L||gates.every(i=>pop(n[i]&(N^D))+zs[ms.indexOf(i)]))return;let h=hh.concat(ms.map((i,j)=>pop(n[i]&A)+zs[j]));if(h.slice(2).reduce((s,z)=>s+z,0)!=21)return;let cs=[0,0,0,0,0];h.forEach(v=>cs[v]++);if(!profiles.some(l=>l.every((u,j)=>u>=cs[j])))return;if(!unaryProj(f,A,D,h,ix(K).concat(ms)))return;ok=true;return}for(let z of oo[j]){zs[j]=z;rec(j+1,sum+z);if(ok)return}}rec(0,0);if(ok){ss[3]++;sel.push([f,K,D,Q,1,a,b,p])}}}}}
console.log('H1 cuts',ctr);
function colorCut(r){let [f,K,D,Q,H]=r,n=B[f][2],M=N^D,A=P^K,S=K|M,l=ix(S),cmb=[];let val=l.map(i=>[i<7?0:1,+!!(Q>>i&1),pop(n[i]&K),pop(n[i]&M),pop(n[i]&A)-pop(n[i]&D)].join('/'));
for(let k=0;k<3;k++){val=l.map((x,i)=>val[i]+'('+l.flatMap((y,j)=>n[x]>>y&1?[val[j]]:[]).sort().join('.')+')');let uniq=[...new Set(val)].sort();cmb.push(uniq.map(u=>[u,val.filter(y=>y==u).length]));val=val.map(v=>String(uniq.indexOf(v)))}
return JSON.stringify(cmb)}
let ints=new Map,nextId=1;
function sig(r){let [f,K,D,Q,H]=r,n=B[f][2],M=N^D,A=P^K,S=K|M,l=ix(S);let id=s=>{let k=ints.get(s);if(k==undefined)ints.set(s,k=nextId++);return k},v=l.map(i=>id(['x',+(i<7),+(!!(Q>>i&1)),+(r[7]==i),pop(n[i]&K),pop(n[i]&M),pop(n[i]&A)-pop(n[i]&D)].join('/')));for(let h=0;h<4;h++)v=l.map((x,i)=>id([h,v[i],...l.flatMap((y,j)=>n[x]>>y&1?[v[j]]:[]).sort((a,b)=>a-b)].join(':')));return v}

const AUT=new Map;function autos25(f){if(AUT.has(f))return AUT.get(f);let n=B[f][2],pieces=ix(N).filter(i=>!ix(n[i]&N).length||ix(n[i]&N)[0]>i).map(i=>[i,...ix(n[i]&N)]);let out=[],q=[];function rec(mask){if(mask){for(let j of ix(mask)){q.push(j);rec(mask^(1<<j));q.pop()}return}
 let tr=t=>ix(t).reduce((s,i)=>s|1<<q[i],0),li=pieces.map(U=>[U,U.map(i=>tr(n[i]&P))]),dest=pieces.map(U=>[U,U.map(i=>n[i]&P)]);let code=t=>t.slice().sort((a,b)=>a-b).join('.');let tg=new Map;for(let [U,t]of dest){let k=code(t);if(!tg.has(k))tg.set(k,[]);tg.get(k).push([U,t])}let mp=q.slice();for(let [U,t]of li){let a=tg.get(code(t));if(!a||!a.length)return;let [V,k]=a.pop();if(t[0]!=k[0]&&V.length==2)V=V.slice().reverse();U.forEach((x,j)=>mp[x]=V[j])}if(!n.every((r,i)=>ix(r).every(j=>n[mp[i]]>>mp[j]&1)))throw Error('bad automorphism');out.push(mp)}rec(P);if(!out.some(p=>p.every((q,i)=>q==i)))out.push(Array.from({length:25},(_,i)=>i));AUT.set(f,out);return out}

let packed=[],seen=new Set;for(let r of sel){let[f,K,D,Q,H,a,b,p]=r,best=null;for(let mp of (a?[Array.from({length:25},(_,i)=>i)]:autos25(f))){let tr=t=>ix(t).reduce((z,i)=>z+(1<<mp[i]),0),key=[tr(K),tr(D),mp[p]].join('.');if(best==null||key<best)best=key}let k=[f,a,b,best].join(':');if(!seen.has(k)){seen.add(k);packed.push(r)}}sel=packed;let cg=sel.map(sig),gs=new Map;for(let i=0;i<sel.length;i++){let k=cg[i].slice().sort((a,b)=>a-b).join(',');if(!gs.has(k))gs.set(k,[]);gs.get(k).push(i)}let count1=0;for(let g of gs.values())for(let i=0;i<g.length;i++)for(let j=i;j<g.length;j++)if(sel[g[i]][5]==sel[g[j]][6]&&sel[g[j]][5]==sel[g[i]][6])count1++;console.log('H1 G',sel.length,gs.size,count1);function passesPSD(A){for(let z=0;z<2;z++){let d=1n,m=A.length,B=A.map((r,i)=>r.map((v,j)=>BigInt(z?44*(i==j)+11*v-2:27*(i==j)-9*v+1)));for(let k=0;k<m;k++){let u=k;while(u<m&&B[u][u]==0n){if(B[u].slice(k).some(v=>v!=0n))return false;u++}if(u==m)break;if(u!=k){[B[u],B[k]]=[B[k],B[u]];for(let r of B)[r[k],r[u]]=[r[u],r[k]]}let a=B[k][k];if(a<0n)return false;for(let i=k+1;i<m;i++)for(let j=i;j<m;j++){let p=(a*B[i][j]-B[i][k]*B[k][j])/d;if(i==j&&p<0n)return false;B[i][j]=B[j][i]=p}d=a}}return true}
let hasmat=new Map,MPAY=[];function save35(adj,old1,old2){let key=adj.map(r=>r.join('')).join('.');if(hasmat.has(key))return hasmat.get(key);let ok=passesPSD(adj);hasmat.set(key,ok);if(ok)MPAY.push([adj.map(r=>r.slice(0,27).reduce((z,v,j)=>z+(v<<j),0)+2**27*r.slice(27).reduce((z,v,j)=>z+(v<<j),0)),old1[4]]);return ok}
let nstage=Array(10).fill(0),nByH={},sum=[],setcanon=new Map;const powers=[...Array(32).keys()];

function zeroRows(A){
 const n=A.length,adj=A.map(r=>r.reduce((a,b,j)=>a+(b<<j),0)),forb=adj.map((r,i)=>adj.reduce((a,v,j)=>a+((i!=j&&pop(r&v)>=2-(r>>j&1))<<j),0));
 let rows=[];function dfs(c,mask,np,nm,ban){if(c==n){if(nm==np+2)rows.push(mask);return}if(nm>np+2&&c>=7||nm+25-c<np+2||np>6)return;
 dfs(c+1,mask,np,nm,ban);if(ban>>c&1)return;let next=mask|(1<<c);
 if(adj.some((r,i)=>pop(r&next)>2-(next>>i&1)))return;dfs(c+1,next,np+(c<7),nm+(c>=7),ban|forb[c])}
 dfs(0,0,0,0,0);return rows}

const wh=new Map,fin=new Map;
function makePrefix(r,ord){let [f,K,D,Q,H]=r,n=B[f][2],A=P^K,cs=ix(K|(N^D)),tag=[f,K,D,ord.join('.')].join('/');if(fin.has(tag))return fin.get(tag);if(!wh.has(f))wh.set(f,zeroRows(base[f][4]));let table=Array.from({length:12},()=>Array.from({length:16},()=>new Set));for(let row of wh.get(f))for(let t=0;t<2;t++){let ban=t?A:D,go=t?D:A;if(row&ban)continue;let deg=pop(row&go);if(deg>4)continue;let key=6*t+deg,pr=0;for(let k=0;k<15;k++){pr=2*pr+(row>>cs[ord[k]]&1);table[key][k+1].add(pr)}}fin.set(tag,table);return table}
function k2join(ia,ib){
 let [f,K,D,Q,hq]=sel[ia],[g,U,E,QU]=sel[ib],F=B[f][2],G=B[g][2],Ax=ix(P^K),Dy=ix(D),Vx=ix(P^U),Ey=ix(E),cx=ix(K|(N^D)),cy=ix(U|(N^E)),xmask=cx.map(i=>cx.reduce((s,p,k)=>s+((F[i]>>p&1)<<k),0)),mp=[],co1=cg[ia],co2=cg[ib],c=cx.map((i,k)=>cy.filter((v,j)=>co1[k]==co2[j])),ord=cx.map((x,i)=>i).sort((i,j)=>c[i].length-c[j].length),iD=Ax.concat(Dy),iE=Vx.concat(Ey);nstage[0]++;
let tab=makePrefix(sel[ia],ord),typed=iE.map((v,j)=>j<5?4-pop(G[v]&E):6+4-pop(G[v]&(P^U))),p0=Array(10).fill(0);function glue(k,used,pf){if(k<15){let z=ord[k],x=cx[z];for(let y of c[z]){if(used>>y&1)continue;if(pop(F[x])+pop(G[y]&((P^U)|E))>14)continue;let ok=true;for(let j=0;j<k;j++){let v=cx[ord[j]],w=mp[ord[j]],e=F[x]>>v&1;if(e!=(G[y]>>w&1)||pop(F[x]&F[v])+pop(G[y]&G[w]&((P^U)|E))>2-e){ok=false;break}}if(ok){let vv=pf.map((a,j)=>2*a+(G[iE[j]]>>y&1));if(vv.some((a,j)=>!tab[typed[j]][k+1].has(a)))continue;mp[z]=y;glue(k+1,used|(1<<y),vv)}}return}nstage[1]++;let dx=iD.map(x=>cx.reduce((s,v,k)=>s+((F[x]>>v&1)<<k),0)),ex=iE.map(x=>mp.reduce((s,v,k)=>s+((G[x]>>v&1)<<k),0)),wc=dx.map(t=>ex.map(w=>pop(t&w)));if(wc.some(l=>l.some(q=>q>2)))return;nstage[2]++;
 let h=cx.map((x,k)=>pop(F[x]&D)+pop(G[mp[k]]&(P^U))),ct=[0,0,0,0,0];if(h.some(z=>z>4))return;h.forEach(z=>ct[z]++);if(!profiles.some(t=>t.every((v,i)=>v>=ct[i])))return;nstage[3]++;
 // Enumerate A--V only. All A--E, D--V, A--A,V--V,D--D,E--E are known zero.
 let UV=Vx.map(y=>mp.reduce((s,z,k)=>s+((G[y]>>z&1)<<cx[k]),0)),UA=Ax.map(x=>cx.reduce((s,z,k)=>s+((F[x]>>z&1)<<mp[k]),0));
 let ar=Ax.map((x,i)=>powers.filter(m=>pop(m)==4-pop(F[x]&D)&&Vx.every((y,j)=>wc[i][j]<=2-(m>>j&1)))),vr=Vx.map((y,j)=>powers.filter(m=>pop(m)==4-pop(G[y]&E)&&Ax.every((x,i)=>wc[i][j]<=2-(m>>i&1))));
 for(let j=0;j<5;j++)vr[j]=vr[j].filter(c=>{let mat=c+0,nb=UV[j]|Ax.reduce((s,x,i)=>s+((c>>i&1)<<x),0);
 return ix(nb).every((x,i,ar)=>ar.slice(0,i).every(z=>pop(F[x]&F[z])<2-(F[x]>>z&1)))&&F.every((r,i)=>pop(r&nb)<=2-(nb>>i&1))});
 for(let i=0;i<5;i++)ar[i]=ar[i].filter(c=>{let nb=UA[i]|Vx.reduce((s,y,j)=>s+((c>>j&1)<<y),0);return ix(nb).every((x,i,ar)=>ar.slice(0,i).every(z=>pop(G[x]&G[z])<2-(G[x]>>z&1)))&&G.every((r,i)=>pop(r&nb)<=2-(nb>>i&1))});if(ar.some(l=>!l.length)||vr.some(l=>!l.length))return;nstage[4]++;
 let AO=[0,1,2,3,4].sort((x,y)=>ar[x].length-ar[y].length),cur=Array(5),cols=[0,0,0,0,0];function rec(z,cl){if(z<5){let i=AO[z];for(let m of ar[i]){if(AO.slice(0,z).some(j=>pop(cur[j]&m)+pop(F[Ax[i]]&F[Ax[j]])>2))continue;let nv=cl.map((l,j)=>l.filter(w=>(w>>i&1)==(m>>j&1)));if(nv.some(t=>!t.length))continue;let v=ix(m);v.forEach(j=>cols[j]|=1<<i);let ok=v.every(j=>v.every(k=>k==j||pop(cols[j]&cols[k])+pop(G[Vx[j]]&G[Vx[k]])<=2));if(ok){cur[i]=m;rec(z+1,nv)}v.forEach(j=>cols[j]^=1<<i)}return}nstage[5]++;
 let adj=Array.from({length:35},()=>Array(35).fill(0)),int=(i,j,v)=>{adj[i][j]=adj[j][i]=v};for(let i=0;i<15;i++)for(let j=0;j<15;j++)int(i,j,xmask[i]>>j&1);for(let i=0;i<10;i++)for(let j=0;j<15;j++){int(15+i,j,dx[i]>>j&1);int(25+i,j,ex[i]>>j&1)}for(let i=0;i<10;i++)for(let j=0;j<10;j++){int(15+i,15+j,F[iD[i]]>>iD[j]&1);int(25+i,25+j,G[iE[i]]>>iE[j]&1)}for(let i=0;i<5;i++)for(let j=0;j<5;j++)int(15+i,25+j,cur[i]>>j&1);
 // unknown entries only between D=20..24 and E=30..34. R via current known zeros is an upper bound.
 let R=adj.map((r,i)=>adj.map((v,j)=>(i==j?14:2-adj[i][j])-r.reduce((t,x,m)=>t+x*v[m],0)));if(R.some(v=>v.some(x=>x<0)))return;nstage[6]++;
 let known=[...Array(35).keys()].filter(i=>i<20||i>=25&&i<30),rs=Dy.map((d,i)=>powers.filter(m=>pop(m)==4-pop(F[d]&(P^K))&&known.every(k=>ix(m).filter(j=>adj[k][30+j]).length<=R[k][20+i])&&ix(m).every(j=>R[20+i][30+j]>=1))),cs=Ey.map((e,j)=>powers.filter(m=>pop(m)==4-pop(G[e]&(P^U))&&known.every(k=>ix(m).filter(i=>adj[k][20+i]).length<=R[k][30+j])&&ix(m).every(i=>R[20+i][30+j]>=1)));if(rs.some(l=>!l.length)||cs.some(l=>!l.length))return;nstage[7]++;
 let RO=[0,1,2,3,4].sort((p,q)=>rs[p].length-rs[q].length),rw=Array(5),co=Array(5).fill(0);function finish(t,cc){if(t==5){nstage[8]++;for(let i=0;i<5;i++)for(let j=0;j<5;j++)int(20+i,30+j,rw[i]>>j&1);if(save35(adj,sel[ia],sel[ib]))nstage[9]++;for(let i=0;i<5;i++)for(let j=0;j<5;j++)int(20+i,30+j,0);return}let i=RO[t];for(let m of rs[i]){if(RO.slice(0,t).some(j=>pop(rw[j]&m)>R[20+i][20+j]))continue;let dc=cc.map((l,j)=>l.filter(w=>(w>>i&1)==(m>>j&1)));if(dc.some(v=>!v.length))continue;let ls=ix(m);ls.forEach(j=>co[j]|=1<<i);let ok=ls.every(j=>ls.every(k=>j==k||pop(co[j]&co[k])<=R[30+j][30+k]));if(ok){rw[i]=m;finish(t+1,dc)}ls.forEach(j=>co[j]^=1<<i)}}finish(0,cs)
 }rec(0,vr)
 }glue(0,0,p0)}
let it=0;for(let vs of gs.values()){for(let a=0;a<vs.length;a++)for(let b=a;b<vs.length;b++){if(sel[vs[a]][5]!=sel[vs[b]][6]||sel[vs[b]][5]!=sel[vs[a]][6])continue;k2join(vs[a],vs[b]);if(++it%100000==0)console.log('loop',it,nstage)}}
console.log('END',sel.length,it,nstage,hasmat.size,MPAY.length);assert.deepEqual([sel.length,it,nstage],[729,54635,[54635,5220,5220,5220,84,0,0,0,0,0]]);console.log('PASS H=1 all positive-edge types');