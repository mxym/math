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

// Input "base": the 371 signed tight supports from the all-tight Fano theorem.
// Fields are represented by integer 25-neighbourhood masks until the final rectangle.
const P=127,N=33554304,FULL=P|N,pairs=[];
for(let x=0;x<7;x++)for(let y=x+1;y<7;y++)pairs.push([x,y]);
const B=base.map(([t,u,v,m,A])=>[u,v,A.map(r=>r.reduce((a,q,j)=>a+(q<<j),0))]);
function pop(x){x-=x>>>1&1431655765;x=(x&858993459)+(x>>>2&858993459);return((x+(x>>>4)&252645135)*16843009)>>>24}
function ix(x){let a=[];while(x){let t=x&-x;a.push(31-Math.clz32(t));x^=t}return a}
function nativeCheck(){let ct=[0,0,0];for(let [j,k,nb]of B){let E=pairs.filter(([x,y])=>nb[x]>>y&1);ct[E.length]++;for(let q of [j,k]){let [a,b]=pairs[q];for(let [x,y]of E)assert.equal([x,y].filter(t=>t==a||t==b).length,1);if(E.length)for(let m of ix(nb[a]&nb[b]&N))assert.equal(pop(nb[m]&N),0)}
if(E.length==2)assert.ok(pairs[j].every(x=>!pairs[k].includes(x)))}assert.deepEqual(ct,[18,45,308])}
function cuts(mode){let out=[];for(let f=0;f<B.length;f++){let [u,v,n]=B[f],keys=[u,v].map(t=>{let[p,x]=pairs[t];return (1<<p)|(1<<x)|(n[p]&n[x]&N)});for(let a=0;a<128;a++){if(pop(a)!=2)continue;let K=P^a,ki=ix(K),ai=ix(a),ek=ki.reduce((s,i)=>s+pop(n[i]&K),0)/2,q=ki.reduce((s,i)=>s+pop(n[i]&a),0),ea=pop(n[ai[0]]&a),qs=keys.filter(Q=>!(Q&a));if(!qs.length)continue;
if(mode=='edge'?(ek!=1||q>1):mode=='21'?(ek!=0||q<1):(ek!=0||q==1))continue;
let h=n.map(r=>pop(r&K)),smax=mode=='edge'?1-q:mode=='21'?(q==2?3:1):(q==2?4:3);
function gen(i,M,nm,ed,sl){if(sl>smax||nm>10||nm+25-i<10||ed>1)return;if(i==25){let D=N^M;if(mode=='20'&&q==0&&sl>2&&!ix(M).some(k=>h[k]==0))return;let keys2=qs.filter(Q=>!(Q&D));if(!keys2.length)return;
let ok=false;for(let e=Math.max(ea,ed);e<=1;e++)for(let ends=0;ends<4;ends++){if(ea?ends!=3:pop(ends)>e)continue;let m=ai.map((x,j)=>4+((ends>>j)&1)-pop(n[x]&D));if(m.some(z=>z<0||z>2))continue;for(let jd=ed?2:0;jd<=(ed?2:e);jd++)if(4+jd-pop(ends)<=12-5*e)ok=true}if(ok)for(let Q of keys2)out.push([f,a,D,Q,sl,q]);return}
let z=h[i],ch=z*(z-1)/2;gen(i+1,M|(1<<i),nm+1,ed,sl+3+ch-2*z);gen(i+1,M,nm,ed+pop(n[i]&(N^M)&((1<<i)-1)),sl+1+ch-z)}gen(7,0,0,0,0);
}}return out}
function core(r,rich){let[f,A,D,Q]=r,n=B[f][2],K=P^A,M=N^D,gs=[],pp=[[]];for(let x of ix(K)){let g=(Q>>x&1)*2+Number(!!(K&n[x]));(gs[g]??=[]).push(x)}for(let g of gs.filter(Boolean)){let next=[];function perm(l,p){if(!l.length){next.push(p);return}for(let x of l)perm(l.filter(y=>y!=x),p.concat(x))}for(let p of pp)perm(g,p);pp=next}
let cp=ix(M).map(x=>[x,ix(n[x]&M)[0]]).filter(([x,y])=>y==null||x<y),best=null,ords=[];
for(let p of pp){let m=[];for(let x of ix(M))m[x]=p.reduce((s,z,j)=>s+((n[x]>>z&1)<<j),0);let deck=cp.map(([x,y])=>y==null?[m[x],[x],0]:[32+32*Math.min(m[x],m[y])+Math.max(m[x],m[y]),m[x]<=m[y]?[x,y]:[y,x],m[x]==m[y]]).sort((a,b)=>a[0]-b[0]);
let tag=String.fromCharCode(...p.map(x=>64+2*(Q>>x&1)+Number(!!(n[x]&K))),...deck.map(z=>100+z[0]));if(best==null||tag<best){best=tag;ords=[]}if(rich&&tag==best)ords.push([p,deck])}if(!rich)return best;
let opts=[],seen=new Set;function add(o){let d=o.map(z=>pop(n[z]&(A|D))),b=new Int32Array(12),s=0;for(let i=0;i<15;i++)for(let j=0;j<i;j++){let x=o[i],y=o[j],v=pop(n[x]&n[y]&(A|D)),cap=2-(n[x]>>y&1)-pop(n[x]&n[y]&(K|M)),w=s>>5,t=1<<(s++&31);if(v)b[w]|=t;if(v&&cap==1)b[4+w]|=t;if(v==2)b[8+w]|=t}let tag=d.join('.')+'|'+b.join('.');if(!seen.has(tag)){seen.add(tag);opts.push([b,d,o])}}
for(let[p,deck]of ords){let classes=[];for(let z of deck){if(classes.length==0||classes.at(-1)[0][0]!=z[0])classes.push([]);classes.at(-1).push(z)}
function no(i,o){if(i==classes.length){add(o);return}function per(l,a){if(!l.length){no(i+1,a);return}for(let j=0;j<l.length;j++){let[_,p,fl]=l[j],m=l.filter((v,k)=>k!=j);per(m,a.concat(p));if(fl)per(m,a.concat(p.slice().reverse()))}}per(classes[i],o)}no(0,p)}return opts}
function orientedPairs(C,low,hi){let g=new Map();for(let i=0;i<C.length;i++){let r=C[i];if(low==hi?r[5]!=low:r[5]!=low&&r[5]!=hi)continue;if(low!=hi&&r[4]&&low==0&&hi==1)continue;let tag=core(r,false),t=g.get(tag);if(!t)g.set(tag,t=[[],[]]);t[r[5]==low?0:1].push(i)}
let out=[],counts=[0,0,0,0];for(let [a,b]of g.values()){if(low==hi)b=a;if(!a.length||!b.length)continue;let L=b.map(i=>core(C[i],true));for(let f=0;f<a.length;f++){let w=C[a[f]],n=B[w[0]][2],[x,d,o]=low==hi?L[f][0]:core(w,true)[0],lim=o.map(v=>14-pop(n[v]&(FULL^(w[1]|w[2]))));for(let j=low==hi?f:0;j<b.length;j++){counts[0]++;let ok=false;for(let [y,e]of L[j]){counts[1]++;let bad=false;for(let k=0;k<4;k++)if((x[k]&y[k+4])||(x[k]&y[k+8])||(x[k+8]&y[k])){bad=true;break}if(bad||e.some((v,k)=>v+d[k]>lim[k]))continue;ok=true;counts[2]++}if(ok){out.push([a[f],b[j]]);counts[3]++}}}}return [out,counts]}


function inspect(C,ps,fill){let ct=Array(8).fill(0),stats=[0,0,0],by=[0,0];for(let [ia,ib]of ps){let f=C[ia],g=C[ib],F=B[f[0]][2],H=B[g[0]][2],K=P^f[1],K2=P^g[1],M=N^f[2],M2=N^g[2],cx=[...ix(K),...ix(M)],cy=[...ix(K2),...ix(M2)],S=K|M,S2=K2|M2,A=ix(f[1]),V=ix(g[1]),D=ix(f[2]),E=ix(g[2]),X=A.concat(D),Y=V.concat(E),mp=[],used=0;ct[0]++;
let tag=(i,b,k,m,q)=>(i>=7)*200+(q>>i&1)*64+8*pop(b[i]&k)+pop(b[i]&m);let cand=cx.map(x=>cy.filter(y=>tag(x,F,K,M,f[3])==tag(y,H,K2,M2,g[3]))),ord=cx.map((x,i)=>i).sort((i,j)=>cand[i].length-cand[j].length);
function glue(t){if(t<15){let k=ord[t],x=cx[k];for(let y of cand[k]){if(used>>y&1)continue;let ok=true;for(let z=0;z<t;z++){let j=cx[ord[z]];if((F[x]>>j&1)!=(H[y]>>mp[j]&1)){ok=false;break}}if(ok){mp[x]=y;used^=1<<y;glue(t+1);used^=1<<y}}return}ct[1]++;
for(let i=0;i<15;i++){let x=cx[i],y=mp[x];if(pop(F[x])+pop(H[y]&~S2)>14)return;for(let j=0;j<i;j++){let z=cx[j];if(pop(F[x]&F[z])+pop(H[y]&H[mp[z]]&~S2)>2-(F[x]>>z&1))return}}ct[2]++;
let hs=cx.map(x=>pop(F[x]&f[2])+pop(H[mp[x]]&g[1]));for(let j=0;j<15;j++)assert.equal(hs[j],pop(H[mp[cx[j]]]&g[2])+pop(F[cx[j]]&f[1]));let xm=X.map(x=>cx.reduce((r,i,t)=>r+((F[x]>>i&1)<<t),0)),ym=Y.map(y=>cx.reduce((r,i,t)=>r+((H[y]>>mp[i]&1)<<t),0)),wc=xm.map(x=>ym.map(y=>pop(x&y)));if(wc.some(l=>l.some(v=>v>2)))return;ct[3]++;
let de=D.reduce((s,d)=>s+pop(F[d]&f[2]),0)/2,ee=E.reduce((s,d)=>s+pop(H[d]&g[2]),0)/2,def=hs.reduce((s,z)=>s+(z==0?1:z>2?(z-1)*(z-2)/2:0),0),T=hs.reduce((s,z,k)=>s+(k<5?z:-z),0);
for(let e=Math.max(de,ee);e<=1;e++){if(def>9-5*e||T!=4+(de?2:e)-(e-ee))continue;ct[4]++;let ae=[],vd=[];if(ee==e)ae.push([-1,-1]);else for(let i=0;i<2;i++)for(let j=0;j<8;j++)if(wc[i][2+j]<2)ae.push([i,j]);if(de==e)vd.push([-1,-1]);else for(let i=0;i<2;i++)for(let j=0;j<8;j++)if(wc[2+j][i]<2)vd.push([i,j]);
for(let [a,u]of ae)for(let [v,d]of vd){let ra=A.map((x,k)=>4+(k==a)-pop(F[x]&f[2])),rv=V.map((x,k)=>4+(k==v)-pop(H[x]&g[2]));for(let r=0;r<16;r++){if(ra.some((z,k)=>z!=pop(r>>(2*k)&3))||rv.some((z,k)=>z!=(r>>k&1)+(r>>(2+k)&1))||[0,1,2,3].some(k=>(r>>k&1)&&wc[k>>1][k&1]==2))continue;ct[5]++;
let nn=F.map((m,x)=>m|V.reduce((z,y,k)=>z+(((S>>x&1)?H[y]>>mp[x]&1:x<7?(r>>(2*A.indexOf(x)+k)&1):Number(v==k&&D[d]==x))<<(25+k)),0));for(let k=0;k<2;k++)nn.push(nn.slice(0,25).reduce((m,l,i)=>m+((l>>(25+k)&1)<<i),0));let R=nn.map((r,i)=>nn.map((s,j)=>i==j?14-pop(r):2-(r>>j&1)-pop(r&s)));if(R.some(l=>l.some(v=>v<0)))continue;ct[6]++;
let L=E.map((y,w)=>cx.reduce((m,x)=>m+((H[y]>>mp[x]&1)<<x),0)|V.reduce((m,x,k)=>m+((H[y]>>x&1)<<(25+k)),0)|(u==w?1<<A[a]:0)),known=ix(S|f[1]|3<<25),bad=false;for(let x of known)for(let y of known)if(L.filter(l=>l>>x&l>>y&1).length>R[x][y])bad=true;if(bad)continue;ct[7]++;by[e]++;if(fill){assert.equal(e,0);rectangle(f,g,D,E,nn,L,R,stats)}
}}}}glue(0)}return[ct,by,stats]}
function rectangle(f,g,D,E,lo,L,R,ct){let F=B[f[0]][2],H=B[g[0]][2],base=ix((FULL^f[2])|(3<<25)),hi=lo.map((_,k)=>L.reduce((m,r,w)=>m+((r>>k&1)<<w),0)),old=lo.map(r=>D.reduce((m,p,i)=>m+((r>>p&1)<<i),0)),rs=D.map(()=>[]),cs=E.map(()=>[]);ct[0]++;
for(let i=0;i<8;i++)for(let m=0;m<256;m++){if(pop(m)==4-pop(F[D[i]]&f[1])&&!base.some(k=>pop(m&hi[k])>R[D[i]][k])&&!ix(m).some(k=>pop(lo[D[i]]&L[k])>=2))rs[i].push(m);if(pop(m)==4-pop(H[E[i]]&g[1])&&!base.some(k=>pop(m&old[k])+pop(lo[k]&L[i])>2-(L[i]>>k&1))&&!ix(m).some(k=>pop(lo[D[k]]&L[i])>=2))cs[i].push(m)}
if(rs.some(l=>!l.length)||cs.some(l=>!l.length))return;ct[1]++;
let o=[0,1,2,3,4,5,6,7].sort((i,j)=>rs[i].length-rs[j].length),cols=Array(8).fill(0),cur=Array(8);function rec(n,cc){if(n==8){ct[2]++;return}let i=o[n];for(let m of rs[i]){if(o.slice(0,n).some(j=>pop(cur[j]&m)>R[D[i]][D[j]]))continue;let pp=cc.map((l,j)=>l.filter(x=>(x>>i&1)==(m>>j&1)));if(pp.some(l=>!l.length))continue;for(let j=0;j<8;j++)cols[j]+=((m>>j)&1)<<i;let bad=false;for(let j=0;j<8;j++)for(let k=0;k<j;k++)if(pop(cols[j]&cols[k])+pop(L[j]&L[k])>2)bad=true;cur[i]=m;if(!bad)rec(n+1,pp);for(let j=0;j<8;j++)cols[j]-=((m>>j)&1)<<i;}}rec(0,cs)}

nativeCheck();let C=cuts('edge');assert.equal(C.length,484878);let [pm,cm]=orientedPairs(C,0,1);assert.equal(cm[0],3804);assert.equal(pm.length,0);let [pe,ce]=orientedPairs(C,0,0);assert.deepEqual(ce,[6294314,7521801,13447,8747]);let [d,by,co]=inspect(C,pe,true);assert.deepEqual(by,[676,0]);assert.deepEqual(co,[676,46,0]);console.log('PASS five positives with an edge',cm,ce,d,by,co);C=cuts('21');assert.equal(C.length,180578);let [p,z]=orientedPairs(C,1,2);assert.equal(z[0],4774);assert.equal(p.length,0);console.log('PASS independent five, 1/2 positive edges, all true shared cores exhausted',z);
C=cuts('20');assert.equal(C.length,902274);let [v,w]=orientedPairs(C,0,2);assert.deepEqual(w,[36459,40456,70,68]);let [t0,e0,n0]=inspect(C,v,false);assert.deepEqual(t0,[68,140,140,140,124,0,0,0]);console.log('PASS independent five 0/2',w,t0);