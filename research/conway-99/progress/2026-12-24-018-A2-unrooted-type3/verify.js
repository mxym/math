'use strict';const assert=require('node:assert/strict');const fs=require('node:fs'),path=require('node:path'),zl=require('node:zlib');
const pc=x=>{let z=0;for(;x;x&=x-1)z++;return z};
const bit=(x,i)=>x>>i&1;
const shape=[[[15,3,17,28],[15,3,20,25],[15,3,20,28]],[[15,17,19,22],[15,17,19,28],[15,17,22,26]]];
function bt(r,c){let out=[];function rec(i,cur){if(i==r.length){out.push(cur.slice());return} for(let m=0;m<1<<c.length;m++)if(pc(m)==r[i]&&c.every((v,j)=>v>=bit(m,j)&&v-bit(m,j)<=r.length-1-i)){c.forEach((_,j)=>c[j]-=bit(m,j));cur.push(m);rec(i+1,cur);cur.pop();c.forEach((_,j)=>c[j]+=bit(m,j));}}rec(0,[]);return out}
function add(a,i,j){a[i]|=1<<j;a[j]|=1<<i}
function rows(a,mat,left,right){for(let i=0;i<left.length;i++)for(let j=0;j<right.length;j++)if(bit(mat[i],j))add(a,left[i],right[j])}
function good(a){for(let i=0;i<27;i++)for(let j=0;j<i;j++){let x=a[i]&a[j];x&=x-1;if(x&&(bit(a[i],j)||(x&(x-1))))return false};return true}
let side=(k,t)=>Array.from({length:t?5:4},(_,j)=>9*k+(t?4:0)+j);
function params(ids,type){let R=ids.map(i=>shape[type][i]),a=Array(27).fill(0);R.forEach((mat,k)=>rows(a,mat,side(k,0),side(k,1)));let margin=(k,t)=>side(k,t).map(j=>4-pc(a[j])), pairs=[[0,1],[0,2],[1,2]];
let S=pairs.map(([i,j])=>bt(margin(i,0),margin(j,0))),L=pairs.map(([i,j])=>bt(margin(i,1),margin(j,1)));return {a,pairs,S,L}}
function walk(ids,type,lg){let {a,pairs,S,L}=params(ids,type),cnt=[0,0,0,0,0],big=0;
for(let x of S[0])for(let y of S[1])for(let z of S[2]){let C=a.slice();[x,y,z].forEach((mat,h)=>rows(C,mat,side(pairs[h][0],0),side(pairs[h][1],0)));cnt[0]++;if(!good(C))continue;cnt[1]++;if(!lg)continue;
let At=L.map((ls,t)=>ls.filter(m=>{let b=C.slice();rows(b,m,side(pairs[t][0],1),side(pairs[t][1],1));return good(b)}));
if(At.every(ls=>ls.length>0)){cnt[2]++;big+=At.reduce((k,x)=>k*x.length,1);}
}
return [cnt,big]}
function core(ids,type,emit){let {a,pairs,S,L}=params(ids,type),c=[0,0,0,0],M=0,qk=0;
for(let x of S[0])for(let y of S[1])for(let z of S[2]){let C=a.slice();[x,y,z].forEach((mat,h)=>rows(C,mat,side(pairs[h][0],0),side(pairs[h][1],0)));if(!good(C))continue;
let At=L.map((ls,t)=>ls.filter(m=>{let b=C.slice();rows(b,m,side(pairs[t][0],1),side(pairs[t][1],1));return good(b)}));qk+=At.reduce((k,ls)=>k*ls.length,1);
for(let v of At[0]){let B=C.slice();rows(B,v,side(0,1),side(1,1));for(let w of At[1]){let E=B.slice();rows(E,w,side(0,1),side(2,1));if(!good(E))continue;for(let u of At[2]){let G=E.slice();rows(G,u,side(1,1),side(2,1));if(!good(G))continue;c[0]++;emit?.(G)}}}}
return [qk,c[0]]}
function perm(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(y=>[x,...y]))}
const Z=[0,1,2,3,4,5,6,7,8], allp=perm([0,1,2]),pKey=k=>k.join(',');
function rename(g,a){let r=Array(27).fill(0);for(let i=0;i<27;i++)for(let j=0;j<i;j++)if(bit(g[i],j))add(r,a[i],a[j]);return r}
function key(g){return allp.map(P=>pKey(rename(g,P.flatMap(i=>Z.map(j=>9*i+j))))).sort()[0]}
function panels(e){let canon=new Map(),pp=perm([0,1,2,3,4]);let set=Array.from({length:32},(_,i)=>i).filter(i=>pc(i)>=1&&pc(i)<=3);
for(let i1=0;i1<set.length;i1++)for(let i2=i1;i2<set.length;i2++)for(let i3=i2;i3<set.length;i3++)for(let i4=i3;i4<set.length;i4++){
 let x=[i1,i2,i3,i4].map(k=>set[k]);if(x.reduce((a,b)=>a+pc(b),0)!=e)continue;
 let tr=Array.from({length:5},(_,i)=>x.reduce((t,v,j)=>t|bit(v,i)<<j,0)),d=[...x,...tr].map(pc);
 if(Math.max(...d)>3||Math.min(...d)<(e==11?2:1)||d.filter(t=>t==1).length>1)continue;
 if(x.some((v,i)=>x.slice(i+1).some(y=>pc(v&y)>2))||tr.some((v,i)=>tr.slice(i+1).some(y=>pc(v&y)>2)))continue;
 if(x.some((v,i)=>tr.some((w,j)=>bit(v,j)&&((pc(v)==1&&pc(w)<=2)||(pc(w)==1&&pc(v)<=2))))) continue;
 let k=pp.map(p=>x.map(y=>p.reduce((w,v,i)=>w|(bit(y,v)<<i),0)).sort((a,b)=>a-b).map(x=>String.fromCharCode(65+x)).join('')).sort()[0];
 if(!canon.has(k))canon.set(k,[...k].map(c=>c.charCodeAt(0)-65));}
 return [...canon.values()];}
const auCache=new Map();function autos(mat){let s=mat.join(",");if(auCache.has(s))return auCache.get(s);let r=[];for(let p of perm([0,1,2,3,4]))for(let k of perm([0,1,2,3]))if(mat.every((y,i)=>p.reduce((a,v,j)=>a|(bit(y,j)<<v),0)==mat[k[i]]))r.push([...k,...p.map(x=>x+4)]);auCache.set(s,r);return r}
for(let t=0;t<2;t++)shape[t].push(...panels(11+t));
function orb(ids,t,g){let au=ids.map(i=>autos(shape[t][i])),r=[];for(let a of au[0])for(let b of au[1])for(let c of au[2])for(let st of (ids[1]==ids[2]?[0,1]:[0])){
let tr=[a,b,c].flatMap((k,i)=>k.map(j=>9*(st&&i>0?(3-i):i)+j));r.push(rename(g,tr).join(','));}return r}

function words(A){let ok=(m)=>{for(let i=0;i<27;i++)if(pc(m&A[i])>2-bit(m,i) || (bit(m,i)&&(m&no[i])))return false;return true};let no=Array(27).fill(0);for(let i=0;i<27;i++)for(let j=0;j<i;j++)if(pc(A[i]&A[j])==2-bit(A[i],j)){no[i]|=1<<j;no[j]|=1<<i}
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
function proof(G,P){
 let b=budgets(G),W=words(G);
 if(P===null)return false;
 let D=P[0]==0?[[P[1],-1]]:P[1];
 assert(D.length&&D.every(([k,v])=>Number.isInteger(k)&&k>=0&&k<382&&Number.isSafeInteger(v)&&v!=0&&(k<379||v>=0))&&new Set(D.map(z=>z[0])).size==D.length);
 assert(99*D.reduce((a,z)=>a+Math.abs(z[1]),0)<Number.MAX_SAFE_INTEGER);
 let dot=v=>D.reduce((a,[i,b])=>a+b*v[i],0);
 assert(dot(b)<0);if(D.length<=4){
  // Avoid materializing 382 entries on a small integer separator.
  let sx=D.map(([k,y])=>{let q;
   if(!k)q=()=>1;
   else if(k>=379){let [i,j]=[[0,1],[0,2],[1,2]][k-379];q=w=>+(pc((w>>>(9*i))&15)+pc((w>>>(9*j))&496)==3)}
   else{let l=k-1,i=0;while(l>i){l-=1+i;i++}q=l==0?(w=>bit(w,i)):(w=>bit(w,i)*bit(w,l-1))}
   return [q,y];});
  for(let w of W)assert(sx.reduce((a,[q,y])=>a+y*q(w),0)>=0);
 }else for(let w of W)assert(dot(column(w))>=0);
 return true
}



function tr5(L){let tr=[0,0,0,0,0];L.forEach((m,i)=>tr.forEach((_,j)=>tr[j]|=bit(m,j)<<i));return tr}
function calc(ids,full=false,limit=1e10){
 let {a,pairs,S,L}=params(ids,1),mt=ids.map(i=>shape[1][i]),it=mt.map(tr5),pc5=Array.from({length:32},(_,i)=>pc(i));
 function smallok(i,j,ml){let lt=tr5(ml),ll=[];for(let sm of S[0]){let good=true;
 for(let z=0;z<4&&good;z++){let jz=Math.log2(sm[z]);for(let y=0;y<5;y++){
 if(pc5[mt[i][z]&lt[y]]+bit(mt[j][jz],y)>2 || pc5[mt[j][jz]&ml[y]]+bit(mt[i][z],y)>2){good=false;break}
 }}if(good)ll.push(sm)}return ll}
 let OL=L.map((rows,h)=>{let [i,j]=pairs[h];return rows.map(R=>({R,T:tr5(R),s:smallok(i,j,R)})).filter(c=>c.s.length)});
 let deg=ids.map((s,i)=>it[i].map(pc)),delta=ids.map((s,i)=>it[i].map((v,y)=>it[i].map((w,z)=>2-pc(v&w)))), masks=ids.map((s,i)=>it[i].map((v,j)=>pc(v)==1?j:-1).filter(x=>x>=0));
 console.error("link",ids,OL.map(r=>r.length),OL.map(r=>r.reduce((a,u)=>a+u.s.length,0)));
 let reps=[],seen=new Set();let eqCount=0,lc=0,all=0,triOnly=0,exact=0,Ks=Array(3).fill(0),sample=null;
 function same(u,v,id){for(let y=0;y<5;y++)for(let z=0;z<y;z++)if(pc5[u[y]&u[z]]+pc5[v[y]&v[z]]>delta[id][y][z])return false;return true}
 function cross(u,v,w){for(let y=0;y<5;y++)for(let z=0;z<5;z++)if(pc5[u[y]&v[z]]>2-bit(w[y],z))return false;return true}
 function mat3(u,v,w,loc){// u root-panel to first, v root to second, w first to second
  for(let i of loc){let m=u[i],n=v[i],seen=0;for(let j=0;j<5;j++)if(bit(m,j)){let a=w[j]&n;if(pc5[a]!=1 || (seen&a))return false;seen|=a}
  }return true;
 }
 for(let A of OL[0])for(let B of OL[1]){
  if(!same(A.R,B.R,0))continue;
  for(let C of OL[2]){
   if(!cross(B.R,C.R,A.R)||!cross(A.R,C.T,B.R)||!cross(A.T,B.T,C.R)||!same(A.T,C.R,1)||!same(B.T,C.T,2))continue;eqCount++;
   if(!mat3(A.R,B.R,C.R,masks[0])||!mat3(A.T,C.R,B.R,masks[1])||!mat3(B.T,C.T,A.R,masks[2]))continue;lc++;let combos=A.s.length*B.s.length*C.s.length;all+=combos;
   if(sample===null)sample=[A.R,B.R,C.R,A.s[0],B.s[0],C.s[0]];
   if(full && lc<=limit){for(let sa of A.s)for(let sb of B.s)for(let sc of C.s){let z=a.slice();for(let [k,mat] of [[0,A.R],[1,B.R],[2,C.R]])rows(z,mat,side(pairs[k][0],1),side(pairs[k][1],1));for(let [k,mat]of [[0,sa],[1,sb],[2,sc]])rows(z,mat,side(pairs[k][0],0),side(pairs[k][1],0));if(good(z)){exact++;if(!seen.has(z.join(","))){reps.push(z);for(let k of orb(ids,1,z))seen.add(k)}}else throw Error("bad!")}}
  }
 }
 console.error("TOTAL",ids,eqCount,lc,all,exact,reps.length,seen.size);return [eqCount,lc,all,exact,reps,seen.size];
 }

const shardCert=[...JSON.parse(fs.readFileSync(path.join(__dirname,'certs-a.json'),'utf8')),...JSON.parse(fs.readFileSync(path.join(__dirname,'certs-b.json'),'utf8'))];
const expected=[[0,0,0,0,0],[32,32,2304,2304,156],[160,160,12800,12800,824]];

function ht(row,i){let j=(i+1)%3,k=(i+2)%3;return pc(row&(15<<(9*j)))+pc(row&(496<<(9*k)))}
function verifyCore(g,pr){
 const bitv=(a,j)=>((a>>>j)&1), cap=[0,1,2].map(i=>1-Array.from({length:9},(_,z)=>Number(ht(g[9*i+z],i)==3)).reduce((a,b)=>a+b,0));
 assert(cap.every(v=>v==0||v==1));
 if(pr[0]=='p'){
  let [tag,which,w]=pr;assert([0,1].includes(which)&&w.length==27&&w.every(v=>Number.isInteger(v)&&Math.abs(v)<100000));
  let ss=w.reduce((s,x)=>s+x,0),sq=w.reduce((s,x)=>s+x*x,0),a=0;
  for(let i=0;i<27;i++)for(let j=0;j<27;j++)if(bitv(g[i],j))a+=w[i]*w[j];
  let test=(which==0?(27*sq-9*a+ss*ss):(4*sq+a));assert(Number.isSafeInteger(test)&&test<0);return 'p';
 }
 let D=pr[0]=='z'?[[pr[1],-1]]:pr[1];
 assert((pr[0]=='f'||pr[0]=='z')&&D.length&&new Set(D.map(x=>x[0])).size==D.length&&D.every(([k,a])=>Number.isInteger(k)&&k>=0&&k<382&&Number.isInteger(a)&&Math.abs(a)<10000000&&a!=0&&(k<379||a>=0)));
 let b=[72,...g.map(v=>14-pc(v))],rr=[m=>1,...g.map((v,i)=>m=>bitv(m,i))];
 for(let i=0;i<27;i++)for(let j=i+1;j<27;j++){b.push(2-bitv(g[i],j)-pc(g[i]&g[j]));rr.push(m=>bitv(m,i)*bitv(m,j));}
 for(let i=0;i<3;i++){b.push(cap[i]);rr.push(m=>Number(ht(m,i)==3));}
 assert(b.length==382&&b.every(v=>v>=0));let target=D.reduce((s,[i,x])=>s+b[i]*x,0);assert(Number.isSafeInteger(target)&&target<0);
 for(let m of words(g)){let pass=true;
  for(let i=0;i<3&&pass;i++){let h=ht(m,i);if(h==3&&!cap[i])pass=false;
   for(let v=9*i;v<9*i+9;v++){let a=ht(g[v],i);if(bitv(m,v)&&((a==3&&h>=2)||(h==3&&a>=2)))pass=false;}
   if(h==3){let j=(i+1)%3,k=(i+2)%3;let sup=m&((511<<(9*j))|(511<<(9*k)));for(let z=0;z<27;z++)if(bitv(sup,z)&&pc(g[z]&sup)!=1)pass=false;}
  }
  if(pass){let s=D.reduce((v,[i,x])=>v+rr[i](m)*x,0);assert(Number.isSafeInteger(s)&&s>=0);}
 }return pr[0];
}
const P=shardCert.map(x=>JSON.parse(zl.gunzipSync(Buffer.from(x,'base64'))));
const tiers=[[],P[0],P.slice(1).flat()];
for(const [i,ids] of [[0,[3,3,3]],[1,[4,3,3]],[2,[3,4,4]]]){
 const [raw,filt,total,exact,rep,oc]=calc(ids,true);assert.deepEqual([raw,filt,total,exact,rep.length],expected[i]);assert.equal(oc,total);assert.equal(tiers[i].length,rep.length);
 let counts={p:0,f:0,z:0};for(const [j,g]of rep.entries()){assert(good(g));counts[verifyCore(g,tiers[i][j])]++}
 console.log("exact PASS",ids, "tracks",rep.length,JSON.stringify(counts));
}
