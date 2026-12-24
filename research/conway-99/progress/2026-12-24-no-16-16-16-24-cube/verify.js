'use strict';
// node verify.js, only the standard library
const assert=require('node:assert/strict');
const col=[53,77,83,106,154,166,169,212], U=Array.from({length:8},(_,i)=>i);
const row=U.map(i=>U.reduce((a,j)=>a+((col[j]>>i&1)<<j),0));
const pop=Array.from({length:256},(_,x)=>x.toString(2).replace(/0/g,'').length);
function deficit(B){const E=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++){const d=2-pop[B[i]&B[j]];assert(d===0||d===1);if(d)E.push([i,j]);}assert.equal(E.length,8);return Array.from({length:256},(_,x)=>E.filter(([i,j])=>(x>>i&1)&&(x>>j&1)).length)}
const div=[deficit(row),deficit(col)],B=[row,col],side=[[],[]];
for(let b=0;b<2;b++)for(let p=0;p<256;p++)for(let n=0;n<256;n++)if(!(p&n)){
 const mask=p|n, v=U.map(i=>((p>>i)&1)-((n>>i)&1)),opp=B[1-b].map(z=>pop[z&p]-pop[z&n]);
 side[b].push({p,n,v,opp,bal:pop[p]-pop[n],m:pop[mask],e:[div[b][p],div[b][n]]});
}

const src=[];for(let P=0;P<256;P++)for(let N=0;N<256;N++){const c=pop[P];if(c!==pop[N])continue;let good=true;
 const defs=[],sides=[P,N];for(let sign=0;sign<2;sign++){let zr=[],mass=0;
 for(let b=0;b<2;b++){
 const T=sign?(255^sides[b]):sides[b], O=sign?(255^sides[1-b]):sides[1-b], K=sign?9-c:c+1;
 let load=U.map(i=>pop[B[b][i]&O]);for(let t=T;t;t=(t-1)&T){let sm=0;for(let i=0;i<8;i++)if(t>>i&1)sm+=load[i];if(sm>Math.min(2*K,K+div[b][t],pop[t]===1?K:2*K)){good=false;break;}}
 zr.push(load.map((x,i)=>T>>i&1?x:0));if(b===0)mass=zr[0].reduce((a,b)=>a+b,0);
 }
 defs.push({T:sign?255^P:P,O:sign?255^N:N,d:zr,tot:mass,K:sign?9-c:c+1});
 }
 if(good)src.push({P,N,defs});
}
assert.equal(src.length,602);
function defedges(B){let E=[];for(let i=0;i<8;i++)for(let j=i+1;j<8;j++)if(2-pop[B[i]&B[j]])E.push((1<<i)+(1<<j));return E;}
const ed=[defedges(row),defedges(col)],hiPe=Array.from({length:256},(_,t)=>ed[0].reduce((x,d,i)=>x+(((d&t)===d?1:0)<<i),0)),hiNe=Array.from({length:256},(_,t)=>ed[1].reduce((x,d,i)=>x+(((d&t)===d?1:0)<<i),0));
function perms(a){return a.length?a.flatMap(v=>perms(a.filter(x=>x!==v)).map(p=>[v,...p])):[[]];}
const cand=src.filter(x=>!(x.P&1));assert.equal(cand.length,301);
for(const x of cand)for(const c of x.defs){c.Pedge=hiPe[c.T];c.Nedge=hiNe[c.O];c.min=Math.max(0,c.tot-c.K)}
const perm=perms(U);let valid=0,hist={},pmax=0;let Pistar=[],allres=[];const fcols=Array.from({length:8},(_,i)=>U.filter(j=>ed[0][i]>>j&1)),scols=Array.from({length:8},(_,i)=>U.filter(j=>ed[1][i]>>j&1));
for(const p of perm){
 let cap=U.map(i=>U.map(j=>2-((row[i]>>j)&1))),ok=true;
 for(let i=0;i<8;i++)for(const a of fcols[i])for(const b of scols[p[i]])if(--cap[a][b]<0)ok=false;
 if(!ok)continue;valid++;
 const mm=Array.from({length:256},(_,t)=>p.reduce((m,j,i)=>m+(((t>>j)&1)<<i),0));
 let live=[];
 for(let u=0;u<cand.length;u++){
  const x=cand[u];if(x.defs.some(c=>pop[c.Pedge&mm[c.Nedge]]<c.min))continue;
  live.push(u);
 }
 hist[live.length]=(hist[live.length]||0)+1;pmax=Math.max(pmax,live.length);
 Pistar.push(p);allres.push(live);
}
console.log('valid',valid,'max',pmax,'hist',JSON.stringify(hist));

function pm(t,p){return p.reduce((m,j,i)=>m+((t>>i&1)<<j),0);}
const maps=[];for(const p of perm){for(let sw=0;sw<2;sw++){
 const cols=sw?row:col,h=col.map(x=>cols.indexOf(pm(x,p)));if(h.includes(-1))continue;
 const ep=ed[0].map(x=>ed[sw].indexOf(pm(x,p))),en=ed[1].map(x=>ed[1-sw].indexOf(pm(x,h)));
 assert(!ep.includes(-1)&&!en.includes(-1));maps.push({sw,ep,en});
}}
function canon(p){
 let x=p.join('');for(const {sw,ep,en}of maps){let q=[];for(let i=0;i<8;i++)if(sw)q[en[p[i]]]=ep[i];else q[ep[i]]=en[p[i]];const k=q.join('');if(x>k)x=k;}return x;
}
const orbit=[];for(let i=0;i<Pistar.length;i++)if(Pistar[i].join('')===canon(Pistar[i]))orbit.push(i);
console.log('maps',maps.length,'orbits',orbit.length);
function mind(c,he,p,cap){
 const HP=c.Pedge&he[c.Nedge];let ret=99;
 const idxP=U.filter(i=>c.T>>i&1),idxN=U.filter(i=>c.O>>i&1);
 for(let sub=HP;;sub=(sub-1)&HP){
  const nh=pop[sub],blind=c.K-c.tot+nh;
  if(blind>=0&&blind<ret){
   const dd=c.d.map(v=>v.slice());for(let k=0;k<8;k++)if(sub>>k&1){for(const i of fcols[k])dd[0][i]--;for(const i of scols[p[k]])dd[1][i]--;}
   let ok=dd[0].every(x=>x>=0)&&dd[1].every(x=>x>=0);
   if(ok)for(let set=c.T;set;set=(set-1)&c.T){
    let dem=0,sup=0;for(const i of idxP)if(set>>i&1)dem+=dd[0][i];
    for(const j of idxN){let h=0;for(const i of idxP)if(set>>i&1)h+=cap[i][j];sup+=Math.min(h,dd[1][j]);}
    if(dem>sup){ok=false;break;}
   }
   if(ok)ret=blind;
  }
  if(!sub)break;
 }
 return ret;
}
let exact=[];let mx=0,hs={};
for(const i of orbit){
 const p=Pistar[i],lv=allres[i], cap=U.map(x=>U.map(y=>2-(row[x]>>y&1)));for(let k=0;k<8;k++)for(const x of fcols[k])for(const y of scols[p[k]])cap[x][y]--;
 const he=Array.from({length:256},(_,t)=>p.reduce((m,j,i)=>m+(((t>>j)&1)<<i),0));
 const ends=[];for(const u of lv){let [ap,am]=cand[u].defs.map(c=>mind(c,he,p,cap));if(ap+am<=11)ends.push(u);}
 mx=Math.max(mx,ends.length);hs[ends.length]=(hs[ends.length]||0)+1;exact.push([p,ends]);
}
console.log('exact ownership max',mx,'profile',JSON.stringify(hs));

function look(uu,b){
 const V=uu.slice(0,8),W=uu.slice(8),aa=[V,W],nplus=uu.filter(s=>s===1).length,nminus=uu.filter(s=>s===-1).length;
 let dfit=0;
 for(let side=0;side<2;side++)for(let sg of [-1,1]){
  let own=aa[side],other=aa[1-side], K=b/2-(sg>0?nminus:nplus),mask=0,dg=0;
  if(K<0)return null;
  for(let i=0;i<8;i++)if(own[i]===sg){
   mask+=1<<i;let t=0;for(let j=0;j<8;j++)if(B[side][i]>>j&1){t+=other[j];if(b===16&&other[j]===sg)return null;}
   let d=4+sg*t;if(d>K)return null;dg+=d;
   const dd=-sg*t;dfit+=(dd-1)*(7-dd);
  }
  if(dg>Math.min(2*K,K+div[side][mask]))return null;
 }
 return dfit;
}
const cs=[3,5,9], mask16=cand.map(x=>x.P+(x.N<<8)),im=Object.fromEntries(mask16.map((m,i)=>[m,i]));let cfg=[],stats=[0,0,0,0], hsA={};
for(let [hindex,ar] of exact.entries()){
 const [permute,live]=ar,seen=new Set(live);
 for(let z=2;z<live.length;z++)for(let y=1;y<z;y++)for(let x=0;x<y;x++){
  let a=live[x],b=live[y],c=live[z],d=im[mask16[a]^mask16[b]^mask16[c]];
  if(d===undefined||d<=c||!seen.has(d))continue;stats[0]++;
  let bs=[a,b,c,d].map(i=>mask16[i]);for(const signs of cs){
   let vals=[[],[],[]],v=[];
   for(let i=0;i<16;i++){let sig=bs.reduce((m,t,k)=>m+((t>>i&1)<<k),0)^signs;let group=cs.indexOf(sig),sg=1;if(group<0){group=cs.indexOf(15^sig);sg=-1;}if(group<0){v=null;break;}for(let j=0;j<3;j++)vals[j].push(j===group?sg:0);v.push((group+1)*sg);}
   if(!v)continue;stats[1]++;
   let sz=vals.map(z=>z.filter(Boolean).length);if(sz.slice().sort().join('')!=='448')continue;stats[2]++;
   let flags=vals.map((v,j)=>look(v,sz[j]===8?24:16));if(flags.some(x=>x===null))continue;stats[3]++;
   const merit=flags.reduce((m,x,i)=>m+(sz[i]===8?2:1)*x,0);hsA[merit]=(hsA[merit]||0)+1;
   cfg.push({hi:hindex,sz,v,merit});
  }
 }
}
console.log('A4 same physical pi',stats,'positive',cfg.filter(r=>r.merit>=0).length,'merit max',Math.max(...Object.keys(hsA).map(Number)), 'H2 layouts',new Set(cfg.map(v=>v.hi)).size);
function badj(v,x){return(x<8?U.map(i=>i+8).filter(j=>row[x]>>(j-8)&1):U.filter(i=>col[x-8]>>i&1));}

const per4=perms([0,1,2,3]);const mat=[...row,...col];
function canonvec(b) {
 // b label j=1,2 small and j=3 cost24. Up to three partner orientations, swap two equal partners, and all root 016 C8 isomorphisms incl shore swap.
 let best=null;for(const {sw,ep,en}of maps){ // map on edge indices, recover site map by their incident pair
  const ir=U.map(i=>U.find(j=>ed[0].every((edg,l)=>Boolean(edg>>i&1)===Boolean(ed[sw][ep[l]]>>j&1))));
  const ic=U.map(i=>U.find(j=>ed[1].every((edg,l)=>Boolean(edg>>i&1)===Boolean(ed[1-sw][en[l]]>>j&1))));
  assert(ir.every(k=>k!==undefined)&&ic.every(k=>k!==undefined));
  let tmp=Array(16);for(let i=0;i<8;i++){tmp[ir[i]+(sw?8:0)]=b[i];tmp[ic[i]+(sw?0:8)]=b[i+8];}
  for(let ss=0;ss<2;ss++){
   let sgn={},q=tmp.map(v=>{let j=Math.abs(v);if(!(j in sgn))sgn[j]=Math.sign(v);const c=(ss&&j!==3?3-j:j);return c*(sgn[j]*Math.sign(v));});
   let k=q.map(x=>x+3).join('');if(best===null||k<best)best=k;
  }
 }
 return best;
}
const ptypes=new Map();
for(const u of cfg){
 const ids=u.sz.map((n,j)=>[n,j]);ids.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let b=u.v.map(v=>(ids.findIndex(x=>x[1]===Math.abs(v)-1)+1)*Math.sign(v));
 let k=canonvec(b);if(!ptypes.has(k))ptypes.set(k,[b,u.merit]);
}
const edinfo=(v,j)=>{const other=3-j,S=Array.from({length:16},(_,i)=>i).filter(i=>Math.abs(v[i])===j);
 const rows=S.map(i=>[i<8?1:-1,Math.sign(v[i]),...([other,3].map(k=>badj(v,i).reduce((s,l)=>s+(Math.abs(v[l])===k?Math.sign(v[l]):0),0)))]);
 const bit=Array.from({length:4},(_,i)=>Array.from({length:4},(_,k)=>badj(v,S[i]).includes(S[k])?1:0));
 return {S,rows,bit};
};
const bkcache=new Map();
function basekey(v,j,rev=false){let {rows,bit}=edinfo(v,j);if(rev)rows=rows.map(([a,b,c,d])=>[b,a,c,d]);
 const raw=JSON.stringify([rows,bit]);if(bkcache.has(raw))return bkcache.get(raw);
 let best=null;for(const p of per4){
  let sign=[0,0,0,0];const bl=p.flatMap(i=>p.map(k=>bit[i][k])).join('');let s=bl+':';
  for(let k=0;k<4;k++){for(let i of p){let z=rows[i][k];if(!sign[k]&&z)sign[k]=Math.sign(z);s+=String(4+z*sign[k]);}s+=':';}
  if(best===null||s<best)best=s;
 }bkcache.set(raw,best);return best;
}
const tr=[...ptypes.values()].map(([v,val],i)=>({i,v,val,key:[basekey(v,1),basekey(v,2)],rev:[basekey(v,1,true),basekey(v,2,true)]}));
let t3=0,goodTr=new Set();let tc={};
for(const a of tr)for(const b of tr)for(let i=0;i<2;i++)if(a.key[0]===b.rev[i])for(const c of tr)for(let j=0;j<2;j++)if(a.key[1]===c.rev[j]&&b.key[1-i]===c.rev[1-j]&&a.val+b.val+c.val>=0){t3++;goodTr.add(a.i);goodTr.add(b.i);goodTr.add(c.i);let k=[a.i,b.i,c.i].sort((x,y)=>x-y).join(',');tc[k]=1;}
console.log('true pi-root patterns',ptypes.size,'signed invariant glued triple countraw',t3,'unlabelled',Object.keys(tc).length,'participating layouts',goodTr.size);

const sg4=Array.from({length:16},(_,u)=>Array.from({length:4},(_,i)=>(u>>i&1)?-1:1)),memo=new Map(),mm=new Map();
function ref(t,tag,own,order,sgidx){
 const key=[t.i,own,order,sgidx].join(':');if(mm.has(key))return mm.get(key);
 const peers=[0,1,2].filter(u=>u!==own);if(order)peers.reverse();
 const v=Array.from({length:16},(_,x)=>{const w=[0,0,0,0];w[own]=(x<8?1:-1)*sg4[sgidx][own];let q=t.v[x];let k=Math.abs(q)===3?3:peers[Math.abs(q)-1];w[k]=Math.sign(q)*sg4[sgidx][k];return w;});
 const nei=v.map((_,x)=>badj(null,x));const ht=v.map((_,x)=>[0,1,2,3].map(k=>nei[x].reduce((z,l)=>z+v[l][k],0)));
 let out={v,nei,ht,own,peers,key};mm.set(key,out);return out;
}
function matches(a,b){
 let key=a.key+';'+b.key;if(memo.has(key))return memo.get(key);
 const left=U.concat(U.map(j=>j+8)).filter(x=>a.v[x][b.own]),right=U.concat(U.map(j=>j+8)).filter(x=>b.v[x][a.own]),others=[0,1,2,3].filter(i=>i!==a.own&&i!==b.own);
 const mat=left.map(x=>right.map(y=>a.v[x][a.own]===b.v[y][a.own]&&a.v[x][b.own]===b.v[y][b.own]&&others.every(k=>a.ht[x][k]+b.ht[y][k]===0)&&
  others[0]!==3&&0.5*(a.nei[x].reduce((z,l)=>z+Math.abs(a.v[l][others[0]]),0)+b.nei[y].reduce((z,l)=>z+Math.abs(b.v[l][others[0]]),0))<=2));
 const ans=[];for(const p of per4)if(left.every((x,i)=>mat[i][p[i]]&&left.every((y,j)=>a.nei[x].includes(y)===b.nei[right[p[i]]].includes(right[p[j]]))))ans.push(left.map((x,i)=>[x,right[p[i]]]));
 memo.set(key,ans);return ans;
}
let assembled=[],glue=[0,0,0],seenBoard=new Set();
function joinRoots(rt,M){
 const m=Array.from({length:48},(_,i)=>i);const root=x=>m[x]===x?x:m[x]=root(m[x]);for(let z=0;z<3;z++){const [i,j]=[[0,1],[0,2],[1,2]][z];for(const [a,b]of M[z])m[root(16*j+b)]=root(16*i+a);}
 const names=[...new Set(m.map((_,i)=>root(i)))], idx=m.map((_,i)=>names.indexOf(root(i)));assert.equal(names.length,36);
 const v=names.map(k=>rt[k>>4].v[k%16]),nei=Array.from({length:36},()=>new Set());
 for(let h=0;h<3;h++)for(let a=0;a<16;a++)for(let b of rt[h].nei[a])nei[idx[h*16+a]].add(idx[h*16+b]);
 const size=nei.map(n=>n.size);
 for(let x=0;x<36;x++)for(let y=0;y<x;y++){
  const adjacent=nei[x].has(y);let cn=0;
  for(const t of nei[x])if(nei[y].has(t)&&++cn>2-adjacent)return;
 }
 glue[1]++;
 const wv=v.map(z=>z.reduce((m,x,i)=>m+(x!==0?(1<<i):0),0));const full=[...Array(8)].map((_,i)=>sg4[i*2]);
 for(let x=0;x<36;x++){
  const incl24=v[x][3]!==0;
  if(!incl24){
   for(const s of full){const dot=(i)=>v[i].reduce((w,z,k)=>w+z*s[k],0)/2;
    if(dot(x)===0){let pos=0,neg=0;for(const i of nei[x]){const d=dot(i);pos+=d===1;neg+=d===-1;}if(pos>3||neg>3)return;}
   }
  }
 }
 glue[2]++;
 assembled.push([v,nei.map(z=>[...z].sort((a,b)=>a-b))]);
}
for(const a of tr)for(const b of tr)for(let i=0;i<2;i++)if(a.key[0]===b.rev[i])for(const c of tr)for(let j=0;j<2;j++)if(a.key[1]===c.rev[j]&&b.key[1-i]===c.rev[1-j]&&a.val+b.val+c.val>=0){
 const ra=ref(a,null,0,0,0);
 for(let si=0;si<16;si++){const rb=ref(b,null,1,i,si),ab=matches(ra,rb);if(!ab.length)continue;
  for(let sj=0;sj<16;sj++){const rc=ref(c,null,2,j,sj),ac=matches(ra,rc);if(!ac.length)continue;const bc=matches(rb,rc);if(!bc.length)continue;
   for(const u of ab)for(const v of ac)for(const w of bc){glue[0]++;joinRoots([ra,rb,rc],[u,v,w]);}
  }
 }
}
console.log('A three signed C8 core joins: all signed gluings/global codegree/018 signed original h3 = ',glue);

// Add ONLY the new star at x; accept it if the whole augmented partial
// adjacency has at most 2-A_ij common neighbors at every pair.
const bit=Array.from({length:36},(_,i)=>1n<<BigInt(i)),S4=sg4.filter((_,i)=>!(i&1));
function starOK(x,v,nei){
 const n=36, own=v[x].findIndex(a=>a!==0), q=v[x][3];
 const rem=v[x].map((a,k)=>-4*a-nei[x].reduce((s,y)=>s+v[y][k],0));
 const t=[];if(q)for(let y=0;y<n;y++)if(v[y][3]===-q&&!v[y][own])t.push(y);
 const k=q?-q*rem[3]:0;if(k<0||k>t.length)return false;
 const first=nei.map(z=>z.reduce((b,y)=>b|bit[y],0n));
 function rec(i,todo,z){
   if(todo){for(let j=i;j<=t.length-todo;j++)if(rec(j+1,todo-1,[...z,t[j]]))return true;return false;}
   if(rem.some((r,c)=>r!==z.reduce((s,y)=>s+v[y][c],0)))return false;
   const l=nei[x].concat(z);for(let c=0;c<3;c++)if(!v[x][c]&&l.filter(y=>v[y][c]===1).length>2)return false;
   for(const s of S4){const w=i=>s.reduce((a,t,c)=>a+t*v[i][c],0);
    if(w(x)===0&&[1,-1].some(t=>l.filter(y=>t*w(y)>0).length>3))return false;}
   const arr=first.slice();for(const y of z){arr[x]|=bit[y];arr[y]|=bit[x];}
   for(let y=0;y<n;y++)for(let u=0;u<y;u++){let h=arr[y]&arr[u];if(h)h&=h-1n;if((arr[y]&bit[u])&&h)return false;if(h&&(h&(h-1n)))return false;}
   return true;
 }
 return rec(0,k,[]);
}
let all=0;for(const [v,nei]of assembled)if(v.every((_,x)=>starOK(x,v,nei)))all++;
assert.deepEqual(stats,[15403,14550,8641,8367]);assert.equal(ptypes.size,209);assert.equal(t3,2942);assert.equal(Object.keys(tc).length,402);
assert.deepEqual(glue,[6941,2553,2553]);assert.equal(all,0);
console.log('PASS all A four-axis cubes excluded: 6941 -> 2553 ->',all);
