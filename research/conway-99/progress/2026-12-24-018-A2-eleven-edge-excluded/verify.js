"use strict";
const T=[[3,7,25,28],[3,13,21,26],[3,13,22,28],[7,11,21,26]];
const pc=Uint8Array.from({length:512},(_,i)=>i.toString(2).replaceAll("0","").length);
const seq=n=>Array.from({length:n},(_,j)=>j);
function perms(a){if(!a.length)return [[]];return a.flatMap((k,i)=>perms(a.filter(j=>j!==k)).map(p=>[k,...p]));}
const code=a=>a.slice().sort((i,j)=>i-j).reduce((k,z)=>32*k+z,0), family=new Map;
for(let j=0;j<4;j++)for(const p of perms(seq(5))){
  const rr=T[j].map(m=>p.reduce((v,i,k)=>v+((m>>i&1)<<k),0));family.set(code(rr),j);
}
const tr=(r,n)=>seq(n).map(j=>r.reduce((x,m,i)=>x+((m>>j&1)<<i),0));
function mats(a,b){const out=[];const cand=seq(1<<b.length).filter(m=>pc[m]<=4);
 function rec(i,tot,rows){if(i===a.length){if(!tot.some(v=>v))out.push(rows);return}
 for(const m of cand){if(pc[m]!==a[i])continue;const tt=tot.map((v,j)=>v-(m>>j&1));if(Math.min(...tt)<0||Math.max(...tt)>a.length-i-1)continue;rec(i+1,tt,[...rows,m]);}}
 rec(0,b,[]);return out}
const FOUR=seq(512).filter(s=>pc[s]===4), FIVE=FOUR.map(s=>511^s);
const el=seq(512).map(s=>seq(9).filter(j=>s>>j&1));
const comp=seq(512).map(s=>Uint8Array.from(seq(512),r=>el[s].reduce((z,j,i)=>z+((r>>j&1)<<i),0)));
const good=a=>a.every((m,i)=>a.slice(0,i).every(n=>pc[m&n]<=2));
function count(A,B){
 let n=0,n11=0,n12=0; const partitions=[];
 for(const u of FOUR){
  let must=0,can=0,ok=true;for(let j=0;j<9;j++){const d=pc[B[j]&u];if(d===0||d===4){ok=false;break}if(d===1)must|=1<<j;else if(d===2)can|=1<<j;}if(!ok)continue;
  for(let c=can;;c=(c-1)&can){const v=must|c;
   if(pc[v]===4){
    const a=family.get(code(el[u].map(k=>comp[511^v][A[k]])));
    if(a!==undefined){const b=family.get(code(el[v].map(k=>comp[511^u][B[k]])));
     if(b!==undefined && (a===3)===(b===3)){++n;if(a===3)++n12;else ++n11;partitions.push([u,v,a===3])}}
   }if(c===0)break;
  }
 }
 return [n,n11,n12,partitions]
}
function iso(A,B){
 const adj=[...A.map(m=>m<<9),...B];let best=null;
 function chosen(cells){
  for(;;){const next=[];for(const group of cells){
   const masks=cells.map(c=>c.reduce((m,i)=>m|1<<i,0)),mp=new Map;
   for(const v of group){const s=masks.map(m=>pc[adj[v]&m&511]+pc[((adj[v]&m)>>9)&511]).join(",");if(!mp.has(s))mp.set(s,[]);mp.get(s).push(v)}
   for(const s of [...mp.keys()].sort())next.push(mp.get(s));
  }if(cells.length===next.length){cells=next;break}cells=next}
  const split=cells.reduce((k,c,j)=>c.length>1 && (k<0||c.length<cells[k].length)?j:k,-1);
  if(split<0){const ord=cells.map(c=>c[0]),rr=ord.slice(0,9),cc=ord.slice(9);
   const st=rr.map(v=>cc.reduce((a,w,j)=>a+(((adj[v]>>w)&1)<<j),0)).join(",");if(best==null||st<best)best=st;return}
  for(const u of cells[split])chosen([...cells.slice(0,split),[u],cells[split].filter(v=>v!==u),...cells.slice(split+1)])
 }
 chosen([seq(9),seq(9).map(i=>i+9)]);return best;}
function boards(){
 const reps={};let totals=[];
 for(let i=0;i<4;i++)for(let j=i;j<4;j++){
  if((i===3)!=(j===3))continue;
  let U=T[i],V=T[j],Ut=tr(U,5),Vt=tr(V,5),nn=0;
  for(let X of mats(U.map(m=>4-pc[m]),V.map(m=>4-pc[m])))for(let Y of mats(Vt.map(m=>4-pc[m]),Ut.map(m=>4-pc[m]))){
   const A=[...U.map((m,k)=>m+32*X[k]),...Vt.map((m,k)=>Y[k]+32*m)],B=tr(A,9);if(!good(A)||!good(B))continue;
   const key=iso(A,B);reps[key]=1;++nn;
  }totals.push(nn);
 }
 assert.deepEqual(totals,[276,172,116,260,156,96,352]);assert.equal(Object.keys(reps).length,26);
 return Object.keys(reps).map(k=>k.split(",").map(Number));
}

const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib');
const repInput=boards(),selected=seq(26);const cacheM=new Map;
function matcache(a,b){const k=a.join("")+":"+b.join("");if(!cacheM.has(k))cacheM.set(k,mats(a,b));return cacheM.get(k);}
function side(A,B,u,v,R,sig,patterns){
 const U=el[sig===1?u:511^u],V=el[sig===1?v:511^v],L=U.length,F=sig===1?R:tr(R,5);
 const e=F.map(m=>4-pc[m]), dU=U.map(k=>4-pc[A[k]&(sig===1?511^v:v)]), dV=V.map(k=>4-pc[B[k]&(sig===1?511^u:u)]);
 function filters(rows,cols,IDs,GG){
  return rows.filter(f=>{
   const ff=tr(f,cols.length);
   for(let i=0;i<L;i++)for(let j=0;j<i;j++){
    if(pc[F[i]&F[j]]+pc[f[i]&f[j]]>2||pc[GG[IDs[i]]&GG[IDs[j]]]+pc[ff[i]&ff[j]]>2)return false;
   }return true;
  });
 }
 const pp=filters(matcache(e,dU),dU,U,A),mm=filters(matcache(e,dV),dV,V,B);const masks=new Set, keys = new Set;let n=0;
 const raw=[];const bigMask=(m,K)=>el[m].reduce((c,i)=>c|(1<<K[i]),0);
 const MM=mm.map(m=>[m,tr(m,L),m.map(a=>bigMask(a,V))]);
 for(const p of pp){const pt=tr(p,L),P=p.map(a=>bigMask(a,U));
  for(const [m,mt,M]of MM){let good=true;
   for(let i=0;i<L &&good;i++){
    for(let j=0;j<i;j++)if(pc[F[i]&F[j]]+pc[p[i]&p[j]]+pc[m[i]&m[j]]>2){good=false;break}
    for(const r of el[P[i]])if(pc[A[r]&M[i]]>1){good=false;break}
    for(const s of el[M[i]])if(pc[B[s]&P[i]]>1){good=false;break}
   }
   if(!good)continue;
   for(let i=0;i<L&&good;i++)for(let j=0;j<L;j++)if(pc[pt[i]&mt[j]]>2-((A[U[i]]>>V[j])&1)){good=false;break}
   if(!good)continue;++n;
   const kk=P.map((p,i)=>p*512+M[i]);for(const s of kk)masks.add(s);
   if(patterns)raw.push(kk.slice());if(patterns)keys.add(kk.sort((a,b)=>a-b).join(","));
  }
 }return [n,masks,keys,raw];
}
function permsQ(A){const B=tr(A,9),bmap=new Map(B.map((m,i)=>[m,i])),out=[];
 function rec(q){if(q.length==9){const ap=seq(512).map(m=>el[m].reduce((s,j)=>s+(1<<q[j]),0)),vv=B.map(v=>bmap.get(ap[v]));if(vv.every(h=>h!==undefined)){
 const am=seq(512).map(m=>el[m].reduce((s,j)=>s+(1<<vv[j]),0));out.push([ap,am]);}return}
 const i=q.length;for(let j=0;j<9;j++)if(!q.includes(j)&&q.every((v,k)=>pc[A[i]&A[k]]===pc[A[j]&A[v]]))rec([...q,j]);}
 rec([]);return out;}
const rAut=new Map();function rperms(R){const key=R.join(",");if(rAut.has(key))return rAut.get(key);
let out=[];for(const p of perms(seq(4)))for(const k of perms(seq(5))){if(!p.every((q,i)=>k.reduce((s,j,t)=>s+((R[i]>>t&1)<<j),0)==R[q]))continue;out.push([p,k]);}rAut.set(key,out);return out;}
function graph27(A,u,v,R,zk,tk){
 const G=Array(27).fill(0);const add=(i,j)=>{G[i]|=1<<j;G[j]|=1<<i};
 const cp=el[u].concat(el[511^u]),cm=el[511^v].concat(el[v]);
 const PP=(i)=>{const k=cp.indexOf(i);return k<4?k:9+4+k-4},MM=(j)=>{const k=cm.indexOf(j);return k<5?k+4:9+k-5};
 for(let i=0;i<9;i++)for(let j=0;j<9;j++)if(A[i]>>j&1)add(PP(i),MM(j));
 for(let h=0;h<4;h++)for(let k=0;k<5;k++)if(R[h]>>k&1)add(18+h,22+k);
 function wire(K,shift){for(let i=0;i<K.length;i++){for(let p of el[K[i]>>9])add(shift+i,PP(p));for(let m of el[K[i]&511])add(shift+i,MM(m));}}
 wire(zk.K,22);wire(tk.K,18);
 return G;}
function rep27(R,sta,zk,tk){
 let best=null;for(const [ap,am]of sta){const tra=v=>ap[v>>9]*512+am[v&511];
 const big=zk.K.map(tra),sml=tk.K.map(tra);for(const [s,b]of rperms(R)){
 const st=[...b.map(k=>big[k]),...s.map(k=>sml[k])].map(a=>String.fromCharCode(32+(a>>8),32+(a&255))).join("");if(best===null||st<best)best=st;}}
 return best;}
const oracle=(()=>{const pc=x=>{let n=0;for(;x;x&=x-1)++n;return n},bit=(x,i)=>x>>>i&1,assert=k=>{if(!k)throw Error('assert')};function words(A){let ok=(m)=>{for(let i=0;i<27;i++)if(pc(m&A[i])>2-bit(m,i) || (bit(m,i)&&(m&no[i])))return false;return true};let no=Array(27).fill(0);for(let i=0;i<27;i++)for(let j=0;j<i;j++)if(pc(A[i]&A[j])==2-bit(A[i],j)){no[i]|=1<<j;no[j]|=1<<i}
let half=[0,1,2].map(k=>Array.from({length:512},(_,m)=>{let a=pc(m&15),b=pc(m&496);return [m<<(9*k),a,b,a-b]}).filter(z=>z[1]<=3&&z[2]<=3&&ok(z[0])));
let out=[];
for(let x of half[0])for(let y of half[1])if(x[3]==y[3]&&x[1]+y[2]<=3&&ok(x[0]|y[0]))for(let z of half[2])if(x[3]==z[3]&&x[1]+z[2]<=3&&y[1]+z[2]<=3){let m=x[0]|y[0]|z[0];if(ok(m))out.push(m)}
return out}

function targets(a){let b=[72];for(let i=0;i<27;i++){b.push(14-pc(a[i]));for(let j=0;j<i;j++)b.push(2-bit(a[i],j)-pc(a[i]&a[j]));}return b.concat([1,1,1]);}
function column(m){let v=[1];for(let i=0;i<27;i++){v.push(bit(m,i));for(let j=0;j<i;j++)v.push(bit(m,i)*bit(m,j));}let u=[],b=[];for(let j=0;j<3;j++){u.push(pc((m>>>(9*j))&15));b.push(pc((m>>>(9*j))&496));};return v.concat([[0,1],[0,2],[1,2]].map(([i,j])=>+(u[i]+b[j]==3)));}


function budgets(G){
 let b=targets(G),pair=[[0,1],[0,2],[1,2]];
 for(let y=0;y<27;y++){
   let p=Math.floor(y/9);
   for(let k=0;k<3;k++){
     let [i,j]=pair[k];
     if(i!=p&&j!=p&&pc((G[y]>>>(9*i))&15)+pc((G[y]>>>(9*j))&496)==3)b[379+k]--;
   }
 }
 assert(b.length==382);return b
}


return {words,budgets,column};})();
function regularConstraints(G,W,b){
 const rows=Array.from({length:382},()=>[]),cols=Array.from({length:W.length},()=>[]);
 for(let j=0;j<W.length;j++){let w=W[j],v=oracle.column(w);for(let i=0;i<382;i++)if(v[i]){rows[i].push(j);cols[j].push(i);}}return [rows,cols,b,379];}
function prop(rows,cols,b,eq=379){
 const hi=Int16Array.from(cols,c=>Math.max(0,Math.min(...c.map(k=>b[k])))),lo=new Int16Array(cols.length);
 const ls=new Int32Array(rows.length),hs=Int32Array.from(rows,js=>js.reduce((n,j)=>n+hi[j],0));
 let Q=Array.from({length:rows.length},(_,i)=>i),seen=Uint8Array.from(Q,()=>1);
 for(let a=0;a<Q.length;a++){let i=Q[a];seen[i]=0;const l=b[i]-ls[i],h=hs[i]-b[i];if(l<0||(i<eq&&h<0))return false;
  for(const j of rows[i]){
    const nh=Math.min(hi[j],lo[j]+l),nl=i<eq?Math.max(lo[j],hi[j]-h):lo[j];if(nh<nl)return false;
    if(nh===hi[j]&&nl===lo[j])continue;let dl=nl-lo[j],dh=nh-hi[j];hi[j]=nh;lo[j]=nl;
    for(const k of cols[j]){ls[k]+=dl;hs[k]+=dh;if(!seen[k]){Q.push(k);seen[k]=1;}}
  }}
 return [hi,lo];}
function oracleRun(G,W,b){
 const [rows,cols]=regularConstraints(G,W,b);const R=prop(rows,cols,b);return R!==false;
}

const allPrices=Object.assign({},...[0,1,2,3].map(i=>JSON.parse(fs.readFileSync(path.join(__dirname,'e11-prices-'+i+'.json'),'utf8'))));
function checkPrice(G,W,b,pr){
 assert(pr&&Array.isArray(pr)&&pr.length>0);
 assert(pr.every(([i,k])=>Number.isInteger(i)&&i>=0&&i<382&&Number.isSafeInteger(k)&&k!==0&&(i<379||k>=0)));
 assert.equal(new Set(pr.map(x=>x[0])).size,pr.length);
 assert(100*pr.reduce((s,r)=>s+Math.abs(r[1]),0)<Number.MAX_SAFE_INTEGER);
 const E=v=>pr.reduce((s,[i,k])=>s+k*v[i],0);assert(E(b)<0);assert(W.every(w=>E(oracle.column(w))>=0));
}
let gc=0,gp=0;
for(let bi of selected){let A=repInput[bi],B=tr(A,9);const P=count(A,B)[3];const CC=[];let possible=0, pw=0;const ag=permsQ(A);let actual=0,charged=0;const prices=JSON.parse(zlib.inflateSync(Buffer.from(allPrices[bi],"base64")));
 for(const [u,v,e12] of P){if(e12)continue;
 if(ag.some(([p,m])=>p[u]*512+m[v]<u*512+v))continue;const st=ag.filter(([ap,am])=>ap[u]===u&&am[v]===v);let ncores=0;
  const sets=[new Set,new Set],lim=[new Set,new Set];let hits=0;
  for(const R of (e12===true?[T[3]]:T.slice(0,3))){
   const a=side(A,B,u,v,R,0,true),b=side(A,B,u,v,R,1,true);
   if(!a[0]||!b[0])continue;++hits;
   const gp=[el[511^u],el[511^v]],sp=[el[u],el[v]],rt=tr(R,5);
   const make=(K,g,H)=>{
    const P=K.map(t=>t>>9),M=K.map(t=>t&511),direct=[...g[0].map(k=>P.reduce((acc,p,j)=>acc+((p>>k&1)<<j),0)),...g[1].map(k=>M.reduce((acc,p,j)=>acc+((p>>k&1)<<j),0))];
    const ht=Array.from({length:H.length},(_,i)=>Uint8Array.from([...gOther[0].map(k=>2-pc[A[k]&M[i]]),...gOther[1].map(k=>2-pc[B[k]&P[i]])]));
    const ct=Array.from({length:H[0]!==undefined?gOther[0].length+gOther[1].length:0},(_,i)=>0);
    return {K,Ksort:K.slice().sort((a,b)=>a-b).join(","),direct,ht};
   };
   let gOther=sp;const big=a[3].map(K=>make(K,gp,rt));gOther=gp;const sml=b[3].map(K=>make(K,sp,R));
   const full=new Set;
   for(const zk of big){for(const tk of sml){
    let yes=true;for(let ii=0;ii<5&&yes;ii++)for(let jj=0;jj<8;jj++)if(pc[rt[ii]&tk.direct[jj]]>zk.ht[ii][jj]){yes=false;break}
    if(!yes)continue;for(let ii=0;ii<4&&yes;ii++)for(let jj=0;jj<10;jj++)if(pc[R[ii]&zk.direct[jj]]>tk.ht[ii][jj]){yes=false;break}if(yes){const key=rep27(R,st,zk,tk);if(full.has(key))continue;full.add(key);++ncores;++actual;
 {
 const G=graph27(A,u,v,R,zk,tk),W=oracle.words(G),rhs=oracle.budgets(G);
 if(!oracleRun(G,W,rhs)){assert(!Object.hasOwn(prices,actual));continue;}
 checkPrice(G,W,rhs,prices[actual]);charged++;
 }}
   }}
   ;

  }
  ++possible;pw+=ncores;
  CC.push([u,v,...lim.map(s=>[...s].map(t=>t.split(",").map(Number)))]);
 }
 assert.equal(Object.keys(prices).length,charged);assert.equal(actual,pw);gc+=actual;gp+=charged; console.log(bi,actual,charged);
 
}

assert.equal(gc,18197);assert.equal(gp,702);console.log("PASS e11:",gc,"rooted representatives;",gc-gp,"propagation and",gp,"integer separators");