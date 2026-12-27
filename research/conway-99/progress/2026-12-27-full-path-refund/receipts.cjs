'use strict';const fs=require('node:fs'),p=require('node:path'),zz=require('node:zlib'),assert=require('node:assert/strict');
const book=n=>{let f=n+'.b64',full=p.join(__dirname,f);let s=fs.existsSync(full)?fs.readFileSync(full,'utf8'):fs.readdirSync(__dirname).filter(q=>q.startsWith(f+'.part')).sort().map(q=>fs.readFileSync(p.join(__dirname,q),'utf8')).join('');return JSON.parse(zz.gunzipSync(Buffer.from(s,'base64')));};
const first=book('ordinary'),ex=book('extra'),sp=book('deep'),cache=new WeakMap;
const bits=(m,n)=>Array.from({length:n},(_,i)=>i).filter(i=>((m>>>i)&1)),pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24;};
const count=b=>{let r=0;while(b){r++;b&=b-1n;}return r;},bit=(x,i)=>Number(x>>BigInt(i)&1n),sum=(a)=>a.reduce((s,x)=>s+x,0);
const dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];assert(Number.isSafeInteger(s));return s;};
function dens(pr,target){const A=Array(target.length).fill(0),used=new Set;for(const [i,c]of pr){assert(Number.isSafeInteger(i)&&i>=0&&i<target.length&&!used.has(i));used.add(i);assert(Number.isSafeInteger(c)&&Math.abs(c)<=1e10);A[i]=c;}
 assert(sum(A.map(Math.abs))*99<Number.MAX_SAFE_INTEGER);return A;}
function indices(r,z,h){let ix=[0],ii=bits(z,32);for(const a of ii)ix.push(1+a);
 for(let i=0;i<ii.length;i++)for(let j=0;j<i;j++)ix.push(r.pi[ii[j]][ii[i]]);if(!h)for(let i of ii)if(r.bl[i]>=0)ix.push(r.bl[i]);return ix;}
function rooted(entry,old){let [id,t,d,a,w,v,b,nb]=entry;d<<=7;const F=(a|d|((((1<<(7-t))-1)<<25))|(((1<<t)-1)<<(32-t)))>>>0,G=(~(F|w))>>>0;
 let R=nb.map((x,i)=>nb.map((y,j)=>i==j?14-pc(x):2-(x>>>j&1)-pc(x&y))),f0=R.map((rr,i)=>rr.reduce((s,k,j)=>s|((j!=i&&k==0?1:0)<<j),0));assert(R.every(r=>r.every(x=>x>=0)));
 let tar=[67,...R.map((rr,i)=>rr[i])],pi=Array.from({length:32},()=>Array(32).fill(-1));for(let i=0;i<32;i++)for(let j=i+1;j<32;j++){pi[i][j]=tar.length;tar.push(R[i][j]);}
 let bl=Array(32).fill(-1);for(let i of bits(G,32)){bl[i]=tar.length;tar.push(3-pc(nb[i]&w));}
 let Z=[];for(let low of old){let P=pc(low&a),M=pc(low&d);for(let h of [0,1]){if(P>h||M>h||!h&&!!(low&w)||h&&(pc(low&w)>3||pc(low&G)>9))continue;
 let I=P==h?[0]:Array.from({length:7-t},(_,j)=>1<<(25+j)),J=M==h?[0]:Array.from({length:t},(_,j)=>1<<(32-t+j));for(let i of I)for(let j of J){let z=(low|i|j)>>>0;if(nb.some((ne,k)=>pc(ne&z)>2-(z>>>k&1)||(z>>>k&1)&&!!(z&f0[k])))continue;Z.push(z);}}}
 return {tar,pi,bl,F,G,w,Z,nb};}
function strict32(r,p){let [s,n,expected,pr]=p;assert.equal(s,'strict');let C=dens(pr,r.tar);assert.equal(dot(C,r.tar),expected);assert(expected<0&&n===r.Z.length);let md=Infinity;
 for(const z of r.Z){let v=0;for(const i of indices(r,z,!!(r.F&z)))v+=C[i];md=Math.min(md,v);}assert(md>=0);}
function big(g){return {nb:g.nb.map(BigInt),F:BigInt(g.F),W:BigInt(g.w),tar:g.tar,rows:g.Z.map(z=>[BigInt(z),indices(g,z,!!(z&g.F))])};}
function pin(g,masked){const {nb,F,W,tar,rows}=g,n=nb.length,u=BigInt(masked),nb2=nb.map((v,i)=>v|(BigInt(bit(u,i))<<BigInt(n))).concat(u),uH=!!(u&F),W2=W|(uH?0n:1n<<BigInt(n)),G=((1n<<BigInt(n))-1n)^(F|W),G2=((1n<<BigInt(n+1))-1n)^(F|W2);
 const ent=rows.find(r=>r[0]===u);assert(ent);let tar2=tar.slice();for(const i of ent[1])tar2[i]--;
 let start=tar2.length;tar2.push(14-count(u));for(let i=0;i<n;i++)tar2.push(2-bit(u,i)-count(u&nb[i]));if(uH)tar2.push(3-count(u&W));assert(tar2.every(x=>x>=0));
 let f0=nb2.map((v,i)=>nb2.reduce((s,k,j)=>s|(i!=j&&count(v&k)==2-bit(v,j)?1n<<BigInt(j):0n),0n));let out=[];
 for(const [x,idx]of rows)for(let e of [0,1]){const z=x|(BigInt(e)<<BigInt(n)),see=!!(z&F);if((!see&&!!(z&W2))||(see&&(count(z&W2)>3||count(z&G2)>9)))continue;
 if(nb2.some((v,i)=>count(v&z)>2-bit(z,i)||bit(z,i)&&!!(z&f0[i])))continue;
 let y=idx.slice();if(e){y.push(start);for(let i=0;i<n;i++)if(bit(x,i))y.push(start+1+i);if(uH&&!see)y.push(start+n+1);}
 out.push([z,y]);}
 return {nb:nb2,F,W:W2,tar:tar2,rows:out};}

function exactSchur(nbs){
  const n=nbs.length,bitn=(v,i)=>Number(v>>BigInt(i)&1n),I=Array.from({length:n},(_,i)=>i);
  function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){let k=a%b;a=b;b=k;}return a;}
  function symRank(G){
   const C=G.map(r=>r.slice()),ix=I.slice();let prev=1n,k=0;
   while(k<n){for(let i=k;i<n;i++){if(C[i][i]<0n||C[i][i]===0n&&C[i].some((x,j)=>j>=k&&x!==0n))return null;}let v=k;while(v<n&&!C[v][v])v++;if(v===n)break;
    if(v!==k){[C[k],C[v]]=[C[v],C[k]];for(let row of C)[row[k],row[v]]=[row[v],row[k]];[ix[k],ix[v]]=[ix[v],ix[k]];}let p=C[k][k];
    for(let i=k+1;i<n;i++)for(let j=i;j<n;j++){let w=p*C[i][j]-C[i][k]*C[k][j];if(w%prev)throw Error('rank division');C[j][i]=C[i][j]=w/prev;}prev=p;k++;
   }return ix.slice(0,k);}
  function inverse(G,k){const m=k.length,C=k.map((i,ii)=>k.map(j=>G[i][j]).concat(k.map((j,jj)=>BigInt(ii===jj))));let prev=1n;
   for(let p=0;p<m;p++){let d=C[p][p];if(d<=0n)throw Error('basis positivity');for(let i=0;i<m;i++)if(i!==p){let a=C[i][p];for(let j=0;j<2*m;j++)if(j!==p){let v=d*C[i][j]-a*C[p][j];if(v%prev)throw Error('inverse division');C[i][j]=v/prev;}C[i][p]=0n;}prev=d;}
   let v=C.map(r=>r.slice(m)),g=v.flat().reduce(gcd,prev);return [prev/g,v.map(r=>r.map(t=>t/g))];}
  const L=5,S=1<<L,lg=Math.ceil(n/L),lb=Array.from({length:S},(_,m)=>31-Math.clz32(m&-m));
  // Compile subsets at up to 5-bit precision into exact arbitrary-size integers.
  function tab(l,w){let r=[0n];for(let m=1;m<S;m++){let j=lb[m];r.push(r[m^(1<<j)]+(w[l*L+j]||0n));}return r;}
  const checks=[];
  for(let pm of [0,1]){let u=pm?-2n:1n, h=pm?11n:-9n, dg=pm?42n:28n, G=I.map(i=>I.map(j=>i===j?dg:u+h*BigInt(bitn(nbs[i],j))));let B=symRank(G);if(!B)return ()=>false;let [den,Q]=inverse(G,B),col=Q.map(r=>r.reduce((a,b)=>a+b,0n)),total=col.reduce((a,b)=>a+b,0n);let orig=I.map(i=>B.indexOf(i));
   let w=orig.map(a=>a<0?0n:2n*u*h*col[a]+h*h*Q[a][a]),g=I.map((i)=>I.map(j=>i===j||orig[i]<0||orig[j]<0?0n:2n*h*h*Q[orig[i]][orig[j]]));
   const di=[],cross=[];for(let l=0;l<lg;l++){di[l]=tab(l,w);for(let m=1;m<S;m++){let z=lb[m],v=m^(1<<z);if(l*L+z<n){let b=v;while(b){let j=lb[b];di[l][m]+=(g[l*L+z][l*L+j]||0n);b^=1<<j;}di[l][m]+=di[l][v]-tabSingle(l,v,w);}} for(let k=0;k<l;k++){let q=[Array(S).fill(0n)];for(let m=1;m<S;m++){let j=lb[m],prev=q[m^(1<<j)],rr=l*L+j<n?tab(k,g[l*L+j]):q[0];q[m]=prev.map((v,i)=>v+rr[i]);}cross.push([l,k,q]);}}
   function tabSingle(l,m,w){let s=0n;for(let b=m;b;){let j=lb[b];s+=(w[l*L+j]||0n);b^=1<<j;}return s;}
   let nullfn=[];for(let j of I)if(orig[j]<0){let b=B.map((_,i)=>B.reduce((s,k,a)=>s+G[j][k]*Q[a][i],0n)),left=u*(den-b.reduce((a,b)=>a+b,0n)),w=I.map(i=>h*(i===j?den:orig[i]<0?0n:-b[orig[i]]));nullfn.push([left,di.map((_,l)=>tab(l,w))]);}
   checks.push([den*dg-u*u*total,di,cross,nullfn]);}
  return z=>{let v=BigInt(z),t=Array(lg);for(let i=0;i<lg;i++){t[i]=Number(v&31n);v>>=5n;}for(const[lim,di,cross,nu]of checks){for(const [left,nt]of nu){let s=left;for(let l=0;l<lg;l++)s+=nt[l][t[l]];if(s!==0n)return false;}let s=0n;for(let l=0;l<lg;l++)s+=di[l][t[l]];for(let [l,k,r]of cross)s+=r[t[l]][t[k]];if(s>lim)return false;}return true;};
}
function specTree(entry,tree,zeroList){const R=rooted(entry,zeroList),crow=big(R),hist={branches:0,leaves:0,ghost:0,raw:0,survive:0};function prune(g){let req=exactSchur(g.nb);hist.raw+=g.rows.length;g.rows=g.rows.filter(r=>req(r[0]));hist.survive+=g.rows.length;return g;}
function rec(g,t){const typ=t[0];if(typ==='EMPTY'){assert(!g.rows.length&&g.tar[0]>0);hist.leaves++;return;}if(typ==='L'){let w=dens(t[1],g.tar);assert(dot(w,g.tar)<0);for(let [m,ix]of g.rows){let s=0;for(let j of ix)s+=w[j];assert(s>=0,'invalid leaf '+m+':'+s);}hist.leaves++;return;}assert.equal(typ,'B');hist.branches++;let [_,k,br]=t;assert.equal(g.tar[k],1);let all=g.rows.filter(([m,i])=>i.includes(k)).map(z=>z[0].toString());let rr=new Map(br.map(([u,c])=>[String(u),c]));assert.equal(rr.size,br.length);for(let u of all){assert(rr.has(u),'missing pivot '+u);rec(prune(pin(g,u)),rr.get(u));}hist.ghost+=rr.size-all.length;}
rec(prune(crow),tree);return hist;}
exports.check=(kind,i,entry,A,zeroRows)=>{let old=cache.get(A);if(!old){old=zeroRows(A).rows;cache.set(A,old);}if(kind==='net'){assert(ex[i]);return strict32(rooted(entry,old),ex[i]);}assert.equal(kind,'path');let c=first[i];
if(c){assert(!sp[i]);let[n,v,d]=c;return strict32(rooted(entry,old),['strict',n,v,d.flatMap((x,k)=>x?[[k,x]]:[])]);}assert(sp[i]);let r=specTree(entry,sp[i],old);console.log('exact spectral tree',i,r);};