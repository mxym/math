'use strict';

const assert=require('node:assert/strict');

const disjoint=(sizes=[16,20], ns=[44,46,48,50,52,54,56,58,60], maxStages=1)=>{
let out={},examples={};
const choice=(a,b)=>{if(a==16&&b==16)return [];
let v=[];
for(let d=14;
d<=2*(a+b)-50;
d+=2)if(d!=18)v.push((a+b-d)/2);
return v};
let pools=new Map;
for(let a of sizes)for(let b of sizes)pools.set(a+','+b,choice(a,b));
let P=(a,b)=>pools.get(a+','+b),has=(a,b,v)=>P(a,b).includes(v);
const tr=(n)=>{let ret=[];
for(let a of sizes)for(let b of sizes)for(let c of sizes){
if(a>b||b>c)continue;
for(let x of P(a,b))for(let y of P(a,c)){
let z=(n+52-a-b-c)/2-x-y;
if(!has(b,c,z))continue;

 if(a===b&&y>z||b===c&&x>y)continue;

 ret.push([[a,x,y],[x,b,z],[y,z,c]])}}
return ret};
for(let n of ns){
let T=tr(n),stats=[T.length,0,0,0];
let get=v=>v.reduce((a,b)=>a+b,0);
for(let ai=0;
ai<T.length;
ai++)for(let bi=ai;
bi<T.length;
bi++){
let A=T[ai],B=T[bi],val=[A[0][0],A[1][1],A[2][2],B[0][0],B[1][1],B[2][2]],ok=true;
if(val.filter(x=>x==16).length>1)continue;

 let G=Array.from({length:6},()=>Array(6).fill(0));
for(let i=0;
i<3;
i++)for(let j=0;
j<3;
j++){
G[i][j]=A[i][j];
G[3+i][3+j]=B[i][j]}let a=A.map(get),b=B.map(get),rows=[];
 for(let i=0;
i<3;
i++){
let ri=[];
for(let u of P(val[i],val[3]))for(let v of P(val[i],val[4])){
let w=a[i]-u-v;
if(has(val[i],val[5],w))ri.push([u,v,w])}rows.push(ri)}let rs=new Set(rows[2].map(r=>r.join(',')));
for(let r of rows[0])for(let s of rows[1]){
let t=[0,1,2].map(i=>b[i]-r[i]-s[i]);
if(!rs.has(t.join(',')))continue;
let R=[r,s,t];
for(let i=0;
i<3;
i++)for(let j=0;
j<3;
j++)G[i][j+3]=G[j+3][i]=R[i][j];
stats[1]++;
let sh=[];
for(let i=0;
i<6;
i++)for(let j=0;
j<i;
j++){
let d=val[i]+val[j]-2*G[i][j];
if(d<=16)sh.push([i,j,d])}let ok=true;
for(let i=0;
i<sh.length&&ok;
i++)for(let j=0;
j<i;
j++){
let [u,v,h]=sh[i],[p,q,k]=sh[j],dp=Math.abs(G[u][p]+G[v][q]-G[u][q]-G[v][p]);
if(h==k&&dp===h)continue;
if(h==k?(h==14?dp!=2:dp>4||dp===3):dp>6){
ok=false;
break}}if(!ok)continue;
stats[2]++;
 (examples[n]??=[]).push([val,G.map(r=>[...r])]);
}}out[n]=stats}
return {out,examples}};

const shared=(allowed,hard=true,min=82)=>{const I=allowed,sizes={},got={},ex={};
const key=(a,b)=>a+','+b;
for(let a of I)for(let b of I){
sizes[key(a,b)]=[];
for(let d=14;
d<=2*(a+b)-50;
d+=2)if(d!==18&&!(a==16&&b==16))sizes[key(a,b)].push(d)}let checked=0;
for(const f of I)for(const a of I)for(const b of I)for(const c of I)for(const e of I){
if(a>b||c>e||a+b<c+e||a+b==c+e&&a>c)continue;
const val=[f,a,b,c,e],D=val.map(()=>[0,0,0,0,0]);
const opt=(i,j)=>sizes[key(val[i],val[j])],sets=val.map((_,i)=>val.map((_,j)=>new Set(opt(i,j))));
const put=(i,j,d)=>{D[i][j]=d;
D[j][i]=d};
 for(let u of opt(1,3))for(let v of opt(1,4)){
if(!sets[2][4].has(u)||!sets[2][3].has(v))continue;
let s=a+b+c+e-u-v,ab=2*(a+b)-s,ce=2*(c+e)-s;
if(!sets[1][2].has(ab)||!sets[3][4].has(ce))continue;
put(1,2,ab);
put(3,4,ce);
put(1,3,u);
put(1,4,v);
put(2,3,v);
put(2,4,u);
for(let da of opt(0,1))for(let db of opt(0,2)){
let n=3*f+a+b+s-da-db-52;
if(n<min)continue;
put(0,1,da);
put(0,2,db);
for(let dc of opt(0,3)){
let de=da+db-dc-a-b+c+e;
if(!sets[0][4].has(de))continue;
put(0,3,dc);
put(0,4,de);
checked++;
let sides=[];
for(let i=0;
i<5;
i++)for(let j=0;
j<i;
j++)if(D[i][j]<=16)sides.push([i,j,D[i][j]]);
let ok=true;
for(let k=0;
k<sides.length&&ok;
k++)for(let l=0;
l<k;
l++){
let [i,j,t]=sides[l],[p,q,r]=sides[k],dot=Math.abs((D[i][q]+D[j][p]-D[i][p]-D[j][q])/2);
if(t===r&&dot===t)continue;
if(t===r?dot>4||t===14&&hard&&dot!==2||t===16&&hard&&dot===3:dot>6){
ok=false;
break}}if(!ok)continue;
got[n]=(got[n]||0)+1;
(ex[n]??=[]).push([val,Array.from(D,r=>[...r])]);
}}}} return {checked,got,ex}};

const extra=(D)=>{let perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],work=[];
let idx=new Set();
for(const [I,G] of D)for(let r of perm)for(let s of perm){
let u=[...r,...s.map(j=>3+j)],t=u.map(i=>u.map(j=>G[i][j]));
let id=JSON.stringify(t);
if(!idx.has(id)){
idx.add(id);
work.push(t)}}let raw=0,crosspass=0,sh=0,examples=[];
for(const A of work)for(const B of work){
if([0,1,2].some(i=>A[i][3]!==B[i][3]))continue;
if(A[4][5]!==5||B[4][5]!==5)continue;
let old=[0,1,2,3,4,5],nu=[0,1,2,3,6,7];
let M=Array.from({length:8},()=>Array(8).fill(0));
for(let i=0;
i<6;
i++)for(let j=0;
j<6;
j++)M[i][j]=A[i][j],M[nu[i]][nu[j]]=B[i][j];
for(let c of [12,13]){
M[4][6]=M[6][4]=M[5][7]=M[7][5]=c;
M[4][7]=M[7][4]=M[5][6]=M[6][5]=25-c;
raw++;
if([0,1,2,3,4,5,6,7].some(i=>M[i][4]+M[i][5]!==M[i][6]+M[i][7]))continue;
crosspass++;
let short=[];
for(let i=0;
i<8;
i++)for(let j=0;
j<i;
j++){
let d=40-2*M[i][j];
if(d<=16)short.push([i,j,d])}let ok=true;
for(let k=0;
k<short.length&&ok;
k++)for(let l=0;
l<k;
l++){
let [i,j,t]=short[l],[p,q,r]=short[k],dot=Math.abs(M[i][p]+M[j][q]-M[i][q]-M[j][p]);
if(t==r&&dot==t)continue;
if(t==r?(t==14?dot!=2:dot>4||dot==3):dot>6){
ok=false;
break}}if(ok){
sh++;
if(!examples.length)examples.push(M.map(r=>r.slice()))}}}
return [work.length,raw,crosspass,sh,examples]};

for(const s of [20,22,24]){

 const allowed=[16,20,22,24].filter(x=>x<=s), lo=s===20?44:9*s-132,top=9*s-94,ns=[];
for(let n=lo;
n<=top;
n+=2)ns.push(n);

 const d=disjoint(allowed,ns),h=shared(allowed,true,9*s-126);

 assert.deepEqual(Object.entries(d.out).filter(([n,v])=>v[2]).map(([n,v])=>[+n,v[2]]),s===20?[[44,9]]:[[lo,2]]);

 const ht=9*s-122;
assert.equal(h.got[ht],2);
assert(!Object.keys(h.got).some(n=>n>ht));

 for(const [I,D] of h.ex[ht]){

  assert(I.every(x=>x===s));
assert.deepEqual(D[0],[0,20,20,20,20]);
assert.equal(D[1][2],30);
assert.equal(D[3][4],30);
assert.deepEqual([D[1][3],D[1][4]].sort((a,b)=>a-b),[14,16]);
assert.equal(D[1][3],D[2][4]);
assert.equal(D[1][4],D[2][3]);

 }
 if(s===20){
for(const [,M] of d.examples[44]){

   assert.deepEqual([M[1][0],M[2][0],M[2][1]],[6,6,6]);
assert.deepEqual([M[4][3],M[5][3],M[5][4]].sort((a,b)=>a-b),[5,5,8]);

  }assert.deepEqual(extra(d.examples[44]).slice(0,4),[27,120,120,0]);

 }
 console.log('PASS upper source size',s,'disjoint tests',ns.map(n=>[n,d.out[n][1],d.out[n][2]]),'extremal common-source shapes',h.got[ht]);

}
