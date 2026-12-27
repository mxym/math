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
function makeSchur(A){
 function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){let v=a%b;a=b;b=v}return a}
 return [0,1].map(h=>{let n=25-h,ix=Array.from({length:n},(_,i)=>i),C=ix.map((i)=>ix.map(j=>BigInt(h?(44*(i==j)+11*A[i][j]-2):(27*(i==j)-9*A[i][j]+1))).concat(ix.map(j=>BigInt(+(i==j)))));let prev=1n;
 for(let k=0;k<n;k++){let d=C[k][k];if(d<=0n)throw Error('basis not positive definite');for(let i=0;i<n;i++)if(i!=k){let b=C[i][k];for(let j=0;j<2*n;j++)if(j!=k){let q=d*C[i][j]-b*C[k][j];if(q%prev)throw Error('nonexact adjugate');C[i][j]=q/prev}C[i][k]=0n}prev=d}
 let num=C.map(v=>v.slice(n)),f=num.flat().reduce(gcd,prev),den=prev/f,Q=num.map(r=>r.map(t=>t/f));if(den>2n**51n||Q.flat().some(t=>t>2n**47n||t< -(2n**47n)))throw Error('unsafe Schur numerator');
 return [ix,String(den),Q.map(r=>r.map(String))]})
}
function Z(A){let n=A.length, masks=A.map(r=>r.reduce((t,x,j)=>t+x*2**j,0)),pc=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24},rem=A.map((r,i)=>r.map((a,j)=>2-a-pc(masks[i]&masks[j]))),forbid=A.map((r,i)=>r.reduce((s,a,j)=>s+(((j!=i)&&!rem[i][j])?2**j:0),0)),N=[...Array(10)].map(()=>[]);for(let m=0;m<1<<18;m++){let k=pc(m);if(k<=9)N[k].push(m<<7)}let rows=[];for(let U=0;U<128;U++){let k=pc(U);for(let V of N[k+2]){let mask=U|V,ok=true;for(let i=0;i<n;i++){if(((mask>>i)&1)&&((mask&forbid[i])||pc(mask&masks[i])>1)||!((mask>>i)&1)&&pc(mask&masks[i])>2){ok=false;break}}if(ok)rows.push(mask)}}return {rows,rem}}
function Ds(board){let [tt,u,v,match,A]=board;let p=Array.from({length:7},(_,i)=>i),mm=Array.from({length:18},(_,i)=>i),pp=[];for(let a=0;a<7;a++)for(let b=a+1;b<7;b++)pp.push([a,b]);let qq=[pp[u],pp[v]].map(([a,b])=>[a,b,...mm.filter(m=>A[a][7+m]&&A[b][7+m])]);let pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24},sel=(t,m)=>t.filter(i=>m>>i&1),np=p.map(i=>mm.reduce((m,j)=>m+(A[i][j+7]<<j),0)),pn=mm.map(j=>p.reduce((m,i)=>m+(A[i][j+7]<<i),0)),nn=mm.map(i=>mm.reduce((m,j)=>m+(A[i+7][j+7]<<j),0)),fset=new Set,ans=[],dm0=(1<<18)-1;for(let t of [2,3])for(let dm=0;dm<=dm0;dm++){if(pc(dm)!=7-t||sel(mm,dm).some(i=>nn[i]&dm))continue;let deg=p.map(i=>pc(np[i]&dm)),must=p.reduce((s,i)=>s+((deg[i]>=2)<<i),0),can=p.reduce((s,i)=>s+((deg[i]>=4-t)<<i),0);for(let am=must;am<128;am++){if(pc(am)!=t||(must&~am)||(am&~can))continue;let e=4*t-sel(p,am).reduce((s,i)=>s+deg[i],0);if(t==2&&(e<1||e>2)||t==3&&(e<3||e>6))continue;let D=sel(mm,dm),Ao=sel(p,am),K=sel(p,127^am),M0=sel(mm,dm0^dm);if(M0.some(j=>pc(pn[j]&am)>1))continue;
 let cs=K.filter(i=>deg[i]==0),bl=M0.filter(j=>!(pn[j]&am)&&!(nn[j]&dm));let elig=[];
 for(let c0 of (t==2?[0]:[0,1,2])){if(t==2&&3*e+cs.length>7)continue;if(c0>cs.length||c0+(t==2?6:0)>bl.length||t==3&&3*e+c0+K.reduce((s,i)=>s+(deg[i]==0),0)-c0>20)continue;
 let Q=qq.map(([i,j,m,n])=>{if((am>>i&1)||(am>>j&1)||(dm>>m&1)||(dm>>n&1))return 0;
 let cgate=[m,n].filter(l=>nn[l]==0);
 if(cgate.some(l=>bl.includes(l))&&(c0+(t==2?6:0)>0))return 1;
 for(let l of [m,n])if(nn[l]&&(nn[l]&dm)&&pc(pn[l]&am)==1&&cgate.some(rr=>!(nn[rr]&dm)&&!(pn[rr]&am)))return 2;return 0;});
 if(Q.some(Boolean))elig.push([c0,Q]);}if(elig.length)ans.push([t,dm,am,e,elig]);}}
 return ans}
function fpats(t){let nr=7-t,full=Array.from({length:7},(_,i)=>[0,1,2,3,4,5,6].reduce((a,j)=>a+((![0,1,3].includes((j-i+7)%7))<<j),0)),seen=new Set,R=[];function fill(l,a){if(!l.length){let v=full.map(x=>a.reduce((s,i,j)=>s+((x>>i&1)<<j),0));let vv=v.slice().sort((a,b)=>(a&((1<<nr)-1))-(b&((1<<nr)-1)));let key=vv.map(x=>x&((1<<nr)-1)).join(',')+';'+Array.from({length:t},(_,j)=>vv.reduce((w,k,i)=>w+((k>>(nr+j)&1)<<i),0)).sort((a,b)=>a-b).join(',');if(!seen.has(key)){seen.add(key);R.push(v)}return}for(let i of l)fill(l.filter(j=>i!=j),a.concat(i))}
 fill([0,1,2,3,4,5,6],[]);return R}
function FanoTiles(board,heads,limit=Infinity){let [tt,u,v,match,A]=board,Q=[],pp=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)pp.push([i,j]);for(let j of [u,v]){let [i,k]=pp[j];Q.push([i,k,...A[i].map((x,n)=>x&&A[k][n]?n:-1).filter(n=>n>=7)])}
const pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24};let clip=(m)=>{let l=[];while(m){let b=m&-m;l.push(31-Math.clz32(b));m-=b}return l},sub=(S,k)=>{let rr=[];function g(i,k,m){if(!k)rr.push(m);else for(let j=i;j<=S.length-k;j++)g(j+1,k-1,m|(1<<S[j]))}g(0,k,0);return rr};let nb=A.map(r=>r.reduce((s,x,j)=>s+(x<<j),0)),rows=Z(A).rows,pat={2:fpats(2),3:fpats(3)},cands=[],Cnt=[0,0,0,0,0],zrows={},all=(1<<25)-1;
function fits(S,sets){let v=sets.map(a=>a.filter(x=>!(x&~S))).sort((a,b)=>a.length-b.length);if(v.some(a=>!a.length))return false;let mem=new Set;function rec(j,r){if(j==v.length)return !r;let k=j*2**25+r;if(mem.has(k))return false;mem.add(k);for(let x of v[j])if(!(x&~r)&&rec(j+1,r^x))return true;return false}return rec(0,S)}
for(let [t,dm,am,e,els] of heads){Cnt[0]++;let nr=7-t,D=dm<<7,As=clip(am),Ds=clip(D),W=all^(D|am),K=127^am,M=W^K,Acov=As.reduce((w,i)=>w|nb[i],0)&W,Dcov=Ds.reduce((w,i)=>w|nb[i],0)&W,mand=Acov|Dcov;
 let up={},vp={};for(let r of rows){let os=r&W;if(!(r&am)&&!(os&Acov))(up[r&D]??=[]).push(os);if(!(r&D)&&!(os&Dcov)&&pc(os&K)<=1)(vp[r&am]??=[]).push(os)}
 let cases=[];for(let P of pat[t]){let combos=P.map(row=>Ds.reduce((s,j,k)=>s+((row>>k&1)<<j),0)),ix=As.map(i=>combos.findIndex(v=>v==(nb[i]&D)));if(ix.includes(-1)||new Set(ix).size<t)continue;let ru=combos.map((k,j)=>ix.includes(j)?null:up[k]||[]).filter(x=>x!==null);let rv=[];for(let col=nr;col<7;col++){let av=As.reduce((s,i,j)=>s+((P[ix[j]]>>col&1)<<i),0);rv.push(vp[av]||[])}if(ru.some(a=>!a.length)||rv.some(a=>!a.length))continue;cases.push([ru,rv,P,ix,combos])}if(!cases.length)continue;Cnt[1]++;
 let goodG=[];for(let [c,qs] of els){for(let bk of sub(clip(K&~mand),c))for(let bm of sub(clip(M&~mand),t==2?6:c)){let G=W^(bk|bm);if(clip(bk|bm).some(i=>nb[i]&(bk|bm))||clip(G).some(i=>pc(nb[i]&(bk|bm))>3||pc(nb[i]&G)>9))continue;let ok=Q.map(([i,j,m,n])=>{if((am>>i|am>>j|D>>m|D>>n)&1)return 0;let clean=l=>pc(nb[l]&M)+(((G>>l)&1)&&!(nb[l]&am)?1:0)==0;return Number(clean(m)||clean(n))});if(!ok.some(Boolean))continue;let gg=0,ffs=[];for(let [ru,rv,P,ix,combos] of cases){if(!fits(G^Acov,ru)||!fits(G^Dcov,rv))continue;
let ir=[],ic=[];for(let j=0;j<7;j++)if(!ix.includes(j))ir.push(j);for(let j=nr;j<7;j++)ic.push(j);
let at=ir.map(j=>combos[j]).concat(ic.map(c=>As.reduce((w,ixA,k)=>w+((P[ix[k]]>>c&1)<<ixA),0)));
let Nn=ir.length+ic.length,Fedges=Array.from({length:Nn},(_,j)=>Array.from({length:Nn},(_,k)=>Number(j<ir.length&&k>=ir.length?P[ir[j]]>>ic[k-ir.length]&1:k<ir.length&&j>=ir.length?P[ir[k]]>>ic[j-ir.length]&1:0)));
let slots=ru.map((vs,j)=>[j,0,vs.filter(x=>!(x&~(G^Acov)))]).concat(rv.map((vs,j)=>[ir.length+j,1,vs.filter(x=>!(x&~(G^Dcov)))]));slots.sort((a,b)=>a[2].length-b[2].length);
let masks=Array(Nn).fill(null),stepRem=nb.map((v,i)=>nb.map((w,j)=>2-A[i][j]-pc(v&w)));
function walk(j,U,V){
 if(j==Nn){if(U||V)return;
  for(let l=0;l<Nn;l++){let m=masks[l];for(let i=0;i<25;i++){let nc=pc(nb[i]&m);for(let k=0;k<Nn;k++)if(Fedges[k][l])nc+=masks[k]>>i&1;if(nc>2-(m>>i&1))return}
  for(let k=0;k<l;k++){let nc=pc(m&masks[k]);for(let o=0;o<Nn;o++)nc+=Fedges[o][k]*Fedges[o][l];if(nc>2-Fedges[k][l])return}}
  if(!ZC.accept(masks,Fedges))return;let led=yout(A,t,am,dm,G,ok,masks,Fedges,Q);if(!led)return;gg++;;return}
 let [id,side,choices]=slots[j],req=side?V:U;
 for(let dat of choices){if(dat&~req)continue;let m=dat|at[id],ls=clip(m),pairs=[];let fail=false;
  outer:for(let h=1;h<ls.length;h++)for(let l=0;l<h;l++){if(!stepRem[ls[h]][ls[l]]){fail=true;break outer}pairs.push([ls[h],ls[l]])}
  if(fail)continue;for(let [i,k]of pairs)stepRem[i][k]--;
  masks[id]=m;walk(j+1,side?U:U^dat,side?V^dat:V);masks[id]=null;
  for(let [i,k]of pairs)stepRem[i][k]++
 }}
walk(0,G^Acov,G^Dcov)}
if(gg){goodG.push([G,ok,gg,ffs]);}}}
 if(goodG.length){Cnt[2]++;Cnt[3]+=goodG.length;cands.push([t,dm,am,e,goodG])}}return [Cnt,cands]}
function station(A,sh){
 let memo=new Map,pr=new Map,nn=A.map(r=>r.reduce((s,x,j)=>s+x*2**j,0));const pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24}
 const spec=sh.map(([ix,den,T],j)=>[ix,+den,T.map(r=>r.map(Number)),j?-2:1,j?11:-9,j?42:28]); for(const [ix,den,T] of spec) if(Math.max(...T.flat().map(Math.abs))*300>=2**53) throw Error('unsafe intermediate');function data(m){if(memo.has(m))return memo.get(m);let v=spec.map(([ix,de,T,h,k,d])=>{let u=ix.map(i=>h+k*(m>>i&1)),Q=T.map(row=>row.reduce((s,a,i)=>s+a*u[i],0));return [u,Q]});memo.set(m,v);return v}
 function gram(m,n,ad,same=false){let k=(m<n?m:n)*2**26+(m<n?n:m)*2+ad;
 let h=pr.get(k);if(!h){let u=data(m),v=data(n);h=spec.map(([,den,T,d,k,diag],j)=>{let p=u[j][0].reduce((s,x,i)=>s+x*v[j][1][i],0);if(!Number.isSafeInteger(p)||Math.max(...v[j][1].map(Math.abs))*300>=2**53)throw 'unsafe';return (d+k*ad)*den-p});pr.set(k,h)}return same?h.map((x,j)=>x+(spec[j][5]-spec[j][3])*spec[j][1]):h}
 function psd(B){let d=1n;for(let k=0;k<B.length;k++){let z=k;while(z<B.length&&B[z][z]===0n){for(let j=k;j<B.length;j++)if(B[z][j]!==0n)return false;z++}if(z==B.length)return true;if(z!=k){[B[k],B[z]]=[B[z],B[k]];for(let row of B)[row[z],row[k]]=[row[k],row[z]]}let a=B[k][k];if(a<0n)return false;for(let i=k+1;i<B.length;i++){for(let j=i;j<B.length;j++){let v=(a*B[i][j]-B[i][k]*B[k][j])/d;if(i==j&&v<0n)return false;B[i][j]=B[j][i]=v}}d=a}return true}
 let count=0;function accept(ms,E){let d=ms.length,B0=ms.map((m,i)=>ms.map((n,j)=>gram(m,n,E[i][j],i==j)));for(let h=0;h<2;h++)if(!psd(B0.map(a=>a.map(x=>BigInt(x[h])))))return false;count++;return true}
 return {accept,gram,data,psd,pc}
}
function yout(A,t,a,d,G,ok,ms,edges,Q){let n=32,ne=Array.from({length:n},()=>0n),bit=i=>1n<<BigInt(i),list=(v)=>{let L=[];while(v){let w=v&-v;L.push(w.toString(2).length-1);v^=w}return L};
function conn(i,j){ne[i]|=bit(j);ne[j]|=bit(i)}for(let i=0;i<25;i++)for(let j=0;j<i;j++)if(A[i][j])conn(i,j);for(let j=0;j<7;j++){for(let i of list(BigInt(ms[j])))conn(25+j,i);for(let i=0;i<j;i++)if(edges[j][i])conn(25+j,25+i)}
let p=BigInt(127^a),m=BigInt((((1<<25)-128)^(d<<7)));for(let j=0;j<7;j++)if(j<7-t)m|=bit(25+j);else p|=bit(25+j);
let P=list(p),N=list(m),deg=N.map(i=>list(ne[i]&m).length),pn=P.map(i=>list(ne[i]&p).length),aa=pn.reduce((s,x)=>s+x,0)/2,hh=deg.filter(v=>v==2).length;
if(pn.some(x=>x>1)||aa>2||deg.some(x=>x>2)||deg.some((x,j)=>x==2&&list(ne[N[j]]&m).some(y=>list(ne[y]&m).length!=1)))return null;
let b=0,pays=0;
for(let ii=0;ii<P.length;ii++)for(let jj=0;jj<ii;jj++){let i=P[ii],j=P[jj],cn=list(ne[i]&ne[j]&m);if(ne[i]&bit(j)){if(cn.length!=1)return null;continue}if(cn.length!=2||cn.every(k=>!!(ne[k]&m)))continue;b++;
 if(cn.some(k=>list(ne[k]&m).some(l=>!!((ne[i]|ne[j])&bit(l)))))pays++}
if(b<2+hh)return null;let fd=0n,fa=0n;for(let j=0;j<7;j++){if(j<7-t)fd|=bit(25+j);else fa|=bit(25+j)};inverse(A,ne,P,N,aa,hh,b,pays,fd,fa,Q.filter((q,j)=>ok[j]).map(z=>z.slice(0,2)));return [aa,hh,b,pays]
}
function inverse(A,ne,P,N,aa,hh,bb,pays,Fd,Fa,keys){const n=25,bit=i=>1n<<BigInt(i),adj=P.concat(N).map(i=>P.concat(N).map(j=>Number(Boolean(ne[i]&bit(j))))),C=Array(7).fill(1).concat(Array(18).fill(2));
let colors=C;for(let s=0;s<25;s++){let sig=adj.map((row,i)=>colors[i]+'|'+row.map((a,j)=>[a,colors[j]]).filter(([a])=>a).map(z=>z[1]).sort((a,b)=>a-b).join('.'));let all=[...new Set(sig)].sort(),cc=sig.map(x=>all.indexOf(x));let num=new Set(colors).size;colors=cc;if(all.length==num)break}
let splits=new Map;for(let i=0;i<7;i++){(splits.get(colors[i])??(splits.set(colors[i],[]),splits.get(colors[i]))).push(i)}
let pp=[...splits.keys()].sort((a,b)=>a-b).map(k=>splits.get(k)),per=[];function tr(i,l){if(i==pp.length){per.push(l);return}function rr(a,ord){if(!a.length){tr(i+1,l.concat(ord));return}for(let x of a)rr(a.filter(y=>y!=x),ord.concat(x))}rr(pp[i],[])}tr(0,[]);
const ixN=N.map((l,i)=>N.map((k,j)=>Number(Boolean(ne[l]&bit(k)))?j:-1).filter(x=>x>=0)),pr=P.map(i=>P.map(k=>Number(Boolean(ne[i]&bit(k)))));let cp=[];for(let j=0;j<18;j++)if(!ixN[j].length)cp.push([j]);else if(ixN[j].length==1&&ixN[ixN[j][0]].length==1&&ixN[j][0]>j)cp.push([j,ixN[j][0]]);else if(ixN[j].length==2)cp.push([j,...ixN[j]]);
let min=null,saves=[];for(let pm of per){let masks=N.map(i=>pm.reduce((s,j,k)=>s+(Number(Boolean(ne[i]&bit(P[j])))<<k),0)),E=pm.flatMap((i,j)=>pm.slice(0,j).map(k=>pr[i][k])).join('');
let ls=cp.map(cc=>{let l=cc.slice();if(l.length==2)l.sort((i,j)=>masks[i]-masks[j]);if(l.length==3&&masks[l[2]]<masks[l[1]])[l[1],l[2]]=[l[2],l[1]];return [l.length+'.'+l.map(i=>masks[i].toString(16).padStart(2,'0')).join('.'),l]}).sort((a,b)=>a[0].localeCompare(b[0],'en'));let key=E+'|'+ls.map(z=>z[0]).join(':');if(min===null||key<min){min=key;saves=[]}if(key==min)saves.push([pm,ls,masks])}
function cv(m,pm){return pm.reduce((s,j,k)=>s+(Number(Boolean(bit(P[j])&m))<<k),0)}
let ix=IM.get(min);if(!ix){ix={aa,hh,bb,pays,re:new Map};IM.set(min,ix)}
for(let [pm,ls,masks] of saves){let pos=cv(Fa,pm),wins=keys.map(([a,b])=>cv(bit(a)|bit(b),pm)),dy=[0],at=0;
for(let i=0;i<ls.length;i++){let [k,l]=ls[i];if(i+1<ls.length&&ls[i+1][0]==k){let l1=ls[i+1][1];if(l.length!=1||l1.length!=1||i+2<ls.length&&ls[i+2][0]==k)throw 'non-indist';let a=Number(Boolean(Fd&bit(N[l[0]]))),b=Number(Boolean(Fd&bit(N[l1[0]])));if(a!=b)dy=dy.flatMap(w=>[w+(1<<at),w+(2<<at)]);else if(a)dy=dy.map(w=>w+(3<<at));at+=2;i++}else{for(let j of l){if(Fd&bit(N[j]))dy=dy.map(w=>w+(1<<at));at++}}}
for(let d of dy){let id=d*128+pos;let r=ix.re.get(id);if(!r){r={d,a:pos,w:new Set};ix.re.set(id,r)}r.w.add(wins.sort((a,b)=>a-b).join('.'))}}
}
function inverseCount(){const pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24};let hist={},over={},ar=[],maxV=0,nv=0,max=[],cap={},tight=[];
for(let [key,cl]of IM){const R=[...cl.re.values()];let ds=R.map(z=>z.d),ps=R.map(z=>z.a),ww=R.map(z=>Math.max(...[...z.w].map(w=>w.split('.').length))),N=R.length,f=Array.from({length:N},()=>Array(N).fill(0));for(let i=0;i<N;i++)for(let j=0;j<i;j++)f[i][j]=f[j][i]=Number(pc(ds[i]&ds[j])<=2&&pc(ps[i]&ps[j])<=2);let best=0;function go(c,z){if(z>best)best=z;while(c.length){if(z+c.reduce((s,j)=>s+ww[j],0)<=best)return;let i=c.pop();go(c.filter(j=>f[i][j]),z+ww[i])}}go(Array.from({length:N},(_,i)=>i),0);let b=cl.bb,hot=best+2-b,coord=[b,best].join('/');hist[coord]=(hist[coord]||0)+1;if(hot>0){over[coord]=(over[coord]||0)+1;if(ar.length<12)ar.push([key,cl.aa,cl.hh,cl.pays,N,best,b])}nv+=N;maxV=Math.max(maxV,N);cap[b]=Math.max(cap[b]||0,best);if(b==2)tight.push([key,cl.aa,cl.hh,cl.pays,N,best])}return {types:IM.size,inv:nv,maxN:maxV,cap,over,hist,examples:ar,tight:tight.slice(0,10)}}

const IM=new Map;const idList=[0,5,6,9,11,14,16,18];let pres=[];for(const i of idList){let b=allBoards[i];globalThis.ZC=station(b[4],makeSchur(b[4]));let r=FanoTiles(b,Ds(b))[1],g=r.reduce((s,x)=>s+x[4].reduce((v,f)=>v+f[2],0),0);pres.push([i,r.length,g,IM.size]);console.log('source',i,'heads',r.length,'necessary named glues',g,'distinct receiving graph types so far',IM.size)}let iv=inverseCount();assert.equal(IM.size,9594);assert.equal(iv.inv,13310);assert.equal(iv.maxN,8);assert.equal(iv.tight.length,0);assert(Object.keys(iv.cap).every(k=>+k>=3));console.log('PASS unique signed receiving types',IM.size,'distinct marked (D,A) by type',iv.inv,'B minima',Math.min(...Object.keys(iv.cap).map(Number)));console.log(JSON.stringify(pres));