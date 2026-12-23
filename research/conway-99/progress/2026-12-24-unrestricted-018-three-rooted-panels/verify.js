'use strict';const assert=require('node:assert/strict');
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
function core(ids,type,emit){let {a,pairs,S,L}=params(ids,type),c=[0,0,0,0],M=0,qk=0;
for(let x of S[0])for(let y of S[1])for(let z of S[2]){let C=a.slice();[x,y,z].forEach((mat,h)=>rows(C,mat,side(pairs[h][0],0),side(pairs[h][1],0)));if(!good(C))continue;
let At=L.map((ls,t)=>ls.filter(m=>{let b=C.slice();rows(b,m,side(pairs[t][0],1),side(pairs[t][1],1));return good(b)}));qk+=At.reduce((k,ls)=>k*ls.length,1);
for(let v of At[0]){let B=C.slice();rows(B,v,side(0,1),side(1,1));for(let w of At[1]){let E=B.slice();rows(E,w,side(0,1),side(2,1));if(!good(E))continue;for(let u of At[2]){let G=E.slice();rows(G,u,side(1,1),side(2,1));if(!good(G))continue;c[0]++;emit?.(G)}}}}
return [qk,c[0]]}
function perm(a){if(!a.length)return [[]];return a.flatMap((x,i)=>perm(a.filter((_,k)=>i!==k)).map(y=>[x,...y]))}
const Z=[0,1,2,3,4,5,6,7,8], allp=perm([0,1,2]),pKey=k=>k.join(',');
function rename(g,a){let r=Array(27).fill(0);for(let i=0;i<27;i++)for(let j=0;j<i;j++)if(bit(g[i],j))add(r,a[i],a[j]);return r}
function key(g){return allp.map(P=>pKey(rename(g,P.flatMap(i=>Z.map(j=>9*i+j))))).sort()[0]}
function words(A){let ok=(m)=>{for(let i=0;i<27;i++)if(pc(m&A[i])>2-bit(m,i) || (bit(m,i)&&(m&no[i])))return false;return true};let no=Array(27).fill(0);for(let i=0;i<27;i++)for(let j=0;j<i;j++)if(pc(A[i]&A[j])==2-bit(A[i],j)){no[i]|=1<<j;no[j]|=1<<i}
let half=[0,1,2].map(k=>Array.from({length:512},(_,m)=>{let a=pc(m&15),b=pc(m&496);return [m<<(9*k),a,b,a-b]}).filter(z=>z[1]<=3&&z[2]<=3&&ok(z[0])));
let out=[];
for(let x of half[0])for(let y of half[1])if(x[3]==y[3]&&x[1]+y[2]<=3&&ok(x[0]|y[0]))for(let z of half[2])if(x[3]==z[3]&&x[1]+z[2]<=3&&y[1]+z[2]<=3){let m=x[0]|y[0]|z[0];if(ok(m))out.push(m)}
return out}

const D=[[[377,-1]],[[0,26],[1,28],[2,-12],[4,-15],[5,-55],[12,6],[14,-11],[16,-11],[17,46],[20,-15],[22,-11],[23,23],[24,-3],[26,-5],[29,-11],[30,33],[31,-3],[33,26],[37,-14],[38,-40],[40,5],[41,-12],[43,30],[46,12],[48,-23],[50,-31],[51,35],[56,-11],[57,-40],[60,13],[61,6],[64,-10],[67,-4],[68,26],[77,-13],[79,-3],[80,-23],[81,23],[83,3],[84,-11],[92,-12],[97,-3],[100,-3],[102,31],[104,-10],[106,-15],[116,26],[118,-7],[119,-8],[121,-15],[124,-81],[125,8],[129,-26],[131,110],[134,-8],[137,-4],[139,-16],[142,-11],[147,31],[148,-11],[149,-18],[154,-23],[160,11],[164,-15],[165,8],[166,1],[169,12],[172,16],[173,2],[174,-19],[175,-39],[176,-23],[180,3],[183,-21],[184,-94],[185,-19],[186,-8],[191,-26],[192,-40],[195,19],[196,17],[199,-9],[206,-23],[211,-26],[212,-9],[217,-54],[221,-31],[224,15],[230,-96],[233,-35],[235,26],[236,10],[241,-96],[242,-17],[245,7],[248,-116],[255,3],[257,-60],[259,-3],[260,-3],[261,-3],[263,11],[270,-8],[271,-8],[273,86],[276,117],[281,6],[282,1],[285,-1],[291,1],[295,-4],[296,9],[299,-26],[306,-2],[319,11],[323,-26],[328,-78],[330,-25],[331,-11],[335,-106],[342,109],[345,78],[355,65],[361,3],[369,-11],[371,-42]],[[170,-1]],[[170,-1]],[[44,-1]],[[288,-1],[296,1]]];
function targets(a){let b=[72];for(let i=0;i<27;i++){b.push(14-pc(a[i]));for(let j=0;j<i;j++)b.push(2-bit(a[i],j)-pc(a[i]&a[j]));}return b.concat([1,1,1]);}
function column(m){let v=[1];for(let i=0;i<27;i++){v.push(bit(m,i));for(let j=0;j<i;j++)v.push(bit(m,i)*bit(m,j));}let u=[],b=[];for(let j=0;j<3;j++){u.push(pc((m>>>(9*j))&15));b.push(pc((m>>>(9*j))&496));};return v.concat([[0,1],[0,2],[1,2]].map(([i,j])=>+(u[i]+b[j]==3)));}
let corelist=[],tot=[0,0],out=[];
for(let t=0;t<2;t++)for(let i=0;i<3;i++)for(let j=i;j<3;j++)for(let k=j;k<3;k++){
 let rr=core([i,j,k],t,g=>corelist.push(g)); tot[0]+=rr[0];tot[1]+=rr[1];if(rr[0])out.push([t,i,j,k,rr]);}
assert.deepEqual(out,[[0,1,1,1,[44242,36]],[1,1,1,2,[100800,0]],[1,2,2,2,[343000,0]]]);console.log('20 unordered three-panel shape multisets;',tot.join(' -> '),'passed complete core codegrees');
let ks=corelist.map(key),ids=ks.map(x=>ks.indexOf(x));assert.deepEqual([...new Set(ids)],[0,1,2,3,4,5]);
for(let i=0;i<6;i++){assert.equal(ids.filter(x=>x==i).length,6);const g=corelist[i],w=words(g),b=targets(g);assert.equal(w.length,[295,306,315,307,306,311][i]);let dot=(v)=>D[i].reduce((s,[j,a])=>s+a*v[j],0);assert(D[i].every(([j,a])=>Number.isSafeInteger(a)&&j>=0&&j<b.length&&(j<b.length-3||a>=0)));assert(w.every(m=>dot(column(m))>=0));assert(dot(b)<0);console.log(i,w.length,D[i].length,dot(b));}
console.log('PASS: a real 018 A2 plane pays at most TWO common-slot tickets, all host ranks.');
