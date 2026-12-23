const seen=new Set(),reps=[];function orbit(S,H0,d){ const t=S.length,L=H0<<(d+1);const h=new Set(),v=1<<d,pc=new Uint8Array(1<<t);for(let i=1;i<pc.length;i++)pc[i]=1+pc[i&(i-1)];
function rec(o,b0,base,labs,used,P,B,tab) {
 if(B===v){
  let T=[],kb=0;
  for(let i=0;i<t;i++){const p=P[S[i]^o]; kb=(kb|1<<p)>>>0;
  if(p!==0&&(p&(p-1))!==0)T.push([p,((L>>i)&1)^b0^(pc[p&labs]&1)]);}
  T.sort((a,b)=>a[0]-b[0]);
  let H=0;for(let i=0;i<T.length;i++)H|=T[i][1]<<i;
  h.add(kb+','+H);return}
 for(let i=0;i<t;i++){if((used>>i)&1)continue;const u=S[i]^o;if(P[u]>=0)continue;
  for(let j=0;j<B;j++){tab[B+j]=tab[j]^u;P[tab[B+j]]=B+j}
  rec(o,b0,base,labs|((((L>>i)&1)^b0)*B),used|1<<i,P,B*2,tab);
  for(let j=0;j<B;j++)P[tab[B+j]]=-1;
 }
}
for(let i=0;i<t;i++){let P=new Int8Array(v).fill(-1),T=new Uint8Array(v);P[0]=0;rec(S[i],(L>>i)&1,[],0,1<<i,P,1,T);}
 return h;}
// Canonical affinely spanning t-point set containing the first affine basis.
function run(t,d,hmin){
const v=1<<d, k=t-d-1,m=1<<k;
if(k<0||m<1||v<t) return;
const basis=[0,...Array.from({length:d},(_,i)=>1<<i)],set=basis.slice(), rest=Array.from({length:v},(_,i)=>i).filter(x=>!basis.includes(x));
let singles=Array.from({length:t},(_,i)=>1<<i),dg=new Int8Array(v),pq=Array.from({length:v},()=>new Int16Array(6)),pc=Array.from({length:1<<t},(_,i)=>i?0:0);for(let i=1;i<pc.length;i++)pc[i]=pc[i>>1]+(i&1);
let L=0,pass=0,lab=0,top=0,where=null,stats={},rawMax={};
function test(){
L++;dg.fill(0);
for(let i=0;i<t;i++)for(let j=0;j<i;j++){
 const s=set[i]^set[j];pq[s][dg[s]++]=(singles[i]+singles[j])>>(d+1);
}
let bound=0;for(let s=1;s<v;s++)bound+=[0,0,1,2,4,0,0][dg[s]]||0;
rawMax[bound]=(rawMax[bound]||0)+1;
if(bound<3*hmin)return;
pass++;
 let glob=0;if(t===12){glob=(1<<t)-1;for(let b=0;b<2;b++)for(let lam=0;lam<v;lam++){
 let q=0;for(let i=0;i<t;i++)if((pc[set[i]&lam]+b)%2) q|=1<<i;
 if(pc[q]==1||pc[q]==3)glob&=q;}
 }if(glob)return;
let dirs=[];for(let s=1;s<v;s++)if(dg[s]>1)dirs.push(s);
for(let mask=1;mask<m;mask++){
 let sc=0,ok=true;
 for(let s of dirs){
 let odd=0;for(let di=0;di<dg[s];di++)odd+=pc[mask&pq[s][di]]&1;
 let even=dg[s]-odd;
 if(odd&&even&&(odd>3||even>3||odd*even>odd+even)){ok=false;break}
 sc+=odd*even; }
 if(!ok||sc<3*hmin)continue;if(sc%3)throw Error('noninteger');let h=sc/3;
 const key=set.reduce((v,x)=>(v|1<<x)>>>0,0)+','+mask;
 if(!seen.has(key)){const hh=orbit(set.slice(),mask,d);if(!hh.has(key))throw Error('orbit misses seed');
 for(let k of hh){if(seen.has(k))throw Error('bad orbit collision');seen.add(k)}
 reps.push({h,points:set.slice(),mask,n:hh.size});console.log('ORB',JSON.stringify(reps.at(-1)));}
 lab++;stats[h]=(stats[h]||0)+1;if(h>top){top=h;where=[set.slice(),mask];}
}
}
function rec(start,left){if(!left){test();return}for(let j=start;j<=rest.length-left;j++){set.push(rest[j]);rec(j+1,left-1);set.pop()}}rec(0,k);
console.log(JSON.stringify({t,d,hmin,L,pass,lab,top,stats}));if(t===10&&(L!==462||lab!==0))throw Error('bad t10');if(t===12&&(L!==230230||lab!==510480||stats[11]!==497520||stats[12]!==12960))throw Error('bad t12');
}
run(10,4,11);run(12,5,11);
const exp=[[[0,1,2,4,8,16,3,5,6,9,18,24],25,163800],[[0,1,2,4,8,16,3,5,6,9,18,24],26,163800],[[0,1,2,4,8,16,3,5,9,18,20,24],29,12960],[[0,1,2,4,8,16,3,5,9,18,20,26],11,169920]];
if(seen.size!==510480||JSON.stringify(reps.map(r=>[r.points,r.mask,r.n]))!==JSON.stringify(exp))throw Error('orbit census mismatch');console.log('PASS',reps.length,seen.size);