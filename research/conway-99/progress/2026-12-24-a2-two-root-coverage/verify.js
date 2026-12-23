'use strict';const assert=require('node:assert/strict');const fs=require('node:fs'),path=require('node:path'),zl=require('node:zlib');
const pc=x=>{let z=0;for(;x;x&=x-1)z++;return z};
const bit=(x,i)=>x>>i&1;
const shape=[[[15,3,17,28],[15,3,20,25],[15,3,20,28]],[[15,17,19,22],[15,17,19,28],[15,17,22,26]]];
function bt(r,c){let out=[];function rec(i,cur){if(i==r.length){out.push(cur.slice());return} for(let m=0;m<1<<c.length;m++)if(pc(m)==r[i]&&c.every((v,j)=>v>=bit(m,j)&&v-bit(m,j)<=r.length-1-i)){c.forEach((_,j)=>c[j]-=bit(m,j));cur.push(m);rec(i+1,cur);cur.pop();c.forEach((_,j)=>c[j]+=bit(m,j));}}rec(0,[]);return out}
function add(a,i,j){a[i]|=1<<j;a[j]|=1<<i}
function rows(a,mat,left,right){for(let i=0;i<left.length;i++)for(let j=0;j<right.length;j++)if(bit(mat[i],j))add(a,left[i],right[j])}
function good(a){for(let i=0;i<27;i++)for(let j=0;j<i;j++)if(pc(a[i]&a[j])>2-bit(a[i],j))return false;return true}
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
function orb(ids,t,g){let au=ids.map(i=>autos(shape[t][i])),r=[];for(let a of au[0])for(let b of au[1])for(let c of au[2])for(let st of (ids[0]==ids[1]?[0,1]:[0])){
let tr=[a,b,c].flatMap((k,i)=>k.map(j=>9*(st&&i<2?(1-i):i)+j));r.push(rename(g,tr).join(','));}return r}

function words(A){let ok=(m)=>{for(let i=0;i<27;i++)if(pc(m&A[i])>2-bit(m,i) || (bit(m,i)&&(m&no[i])))return false;return true};let no=Array(27).fill(0);for(let i=0;i<27;i++)for(let j=0;j<i;j++)if(pc(A[i]&A[j])==2-bit(A[i],j)){no[i]|=1<<j;no[j]|=1<<i}
let half=[0,1,2].map(k=>Array.from({length:512},(_,m)=>{let a=pc(m&15),b=pc(m&496);return [m<<(9*k),a,b,a-b]}).filter(z=>z[1]<=3&&z[2]<=3&&ok(z[0])));
let out=[];
for(let x of half[0])for(let y of half[1])if(x[3]==y[3]&&x[1]+y[2]<=3&&ok(x[0]|y[0]))for(let z of half[2])if(x[3]==z[3]&&x[1]+z[2]<=3&&y[1]+z[2]<=3){let m=x[0]|y[0]|z[0];if(ok(m))out.push(m)}
return out}

function targets(a){let b=[72];for(let i=0;i<27;i++){b.push(14-pc(a[i]));for(let j=0;j<i;j++)b.push(2-bit(a[i],j)-pc(a[i]&a[j]));}return b.concat([1,1,1]);}
function column(m){let v=[1];for(let i=0;i<27;i++){v.push(bit(m,i));for(let j=0;j<i;j++)v.push(bit(m,i)*bit(m,j));}let u=[],b=[];for(let j=0;j<3;j++){u.push(pc((m>>>(9*j))&15));b.push(pc((m>>>(9*j))&496));};return v.concat([[0,1],[0,2],[1,2]].map(([i,j])=>+(u[i]+b[j]==3)));}

const Ds=[0,1,2,3,4,5,6].flatMap(i=>JSON.parse(fs.readFileSync(path.join(__dirname,'a2-two-root-prices-'+i+'.json'),'utf8'))).flatMap(s=>JSON.parse(zl.gunzipSync(Buffer.from(s,'base64'))));
assert.equal(Ds.length,650);let idx=0,rem=[],output=[],stats=[0,0,0,0],rrs=[];
for(let t=0;t<2;t++)for(let a=0;a<3;a++)for(let b=a;b<3;b++)for(let c=3;c<shape[t].length;c++){let ids=[a,b,c],seen=new Set,rep=[];let [pref,total]=core(ids,t,g=>{if(!seen.has(g.join(','))){rep.push(g);for(let k of orb(ids,t,g))seen.add(k);}});assert.equal(total,seen.size);
let s=[0,0];for(let g of rep){let D=Ds[idx++];if(!D){s[1]++;rem.push(g);continue;}s[0]++;let b=targets(g);assert(D.every(([j,a])=>Number.isSafeInteger(a)&&a!==0&&Number.isInteger(j)&&j>=0&&j<b.length&&(j<379||a>=0)));assert(new Set(D.map(x=>x[0])).size==D.length);assert(72*D.reduce((v,x)=>v+Math.abs(x[1]),0)<Number.MAX_SAFE_INTEGER);let dot=x=>D.reduce((z,[j,y])=>z+y*x[j],0);assert(dot(b)<0);let W=words(g);assert(W.every(w=>dot(column(w))>=0));}
output.push([t,ids,pref,total,...s]);stats[0]+=pref;stats[1]+=total;stats[2]+=s[0];stats[3]+=s[1];}
assert.deepEqual(stats,[5908028,7076,627,23]);assert.deepEqual(output.filter(r=>r[5]>0).map(r=>[r[0],r[1],r[5]]),[[1,[1,1,4],16],[1,[1,2,4],4],[1,[2,2,4],3]]);console.log(JSON.stringify(output));console.log('PASS all 30 two-root multisets:',stats,'; e11 none, e12 only 23 necessary boards');

