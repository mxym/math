// Exact finite certificate for unit056 fixed-direction receipts. Node.js stdlib only.
'use strict';
const assert=require('assert');
function J(x,k){if(x<0||(!k&&x))return 1e9;if(!k)return 0;let q=Math.floor(x/k);return q*x-k*q*(q+1)/2;}
let cap=[[[1,1,1],[1,1,2],[1,2,2],[2,2,2],[2,2,4]],[[1,2,2],[2,2,2],[2,2,4],[2,2,6]],[[2,2,4],[2,3,6],[2,3,9]],[[2,4,9],[2,6,14]],[[2,7,25]]];
let C=(a,b)=>cap[Math.min(a,b)][Math.abs(a-b)];
function zmin(m,a,b,k){
 let s=10-2*a,t=10-2*b,sz=[k,s-k,t-k,43-s-t+k],v=1e9;
 for(let j=0;j<=sz[0]*m;j++)for(let l=Math.max(0,(6-a)*m-j);l<=Math.min(sz[1]*m,9*m-j);l++)
 for(let u=Math.max(0,(6-b)*m-j);u<=Math.min(sz[2]*m,9*m-j-l);u++){
  let w=9*m-j-l-u;if(w<0||w>sz[3]*m)continue;v=Math.min(v,J(j,sz[0])+J(l,sz[1])+J(u,sz[2])+J(w,sz[3]));
 }
 return v;
}
let held=0;
for(let a=0;a<5;a++)for(let b=a;b<5;b++)for(let k=0;k<=2;k++){
 let c=C(a,b)[k],m=c+1,q=m*(m-1)/2;
 assert(11*q-zmin(m,a,b,k)-J(2*m,28)<8*q-Math.floor(m/2));held++;
}
assert.equal(held,45);
let possible=[];
for(let e=0;e<=70;e++)if(280-4*e>=0&&168+8*e+2*J(2*e,28)+J(280-4*e,43)<=756-e)possible.push(e);
assert.deepEqual(possible,Array.from({length:19},(_,i)=>16+i));
// Precomputed sorted incremental prices for each initial degree and multiplier.
let order=[];
for(let a=0;a<5;a++){order[a]=[];for(let m=0;m<=11;m++){
 let d1=[],d2=[];for(let b=0;b<5;b++){let [v,w,y]=C(a,b);let j=Math.max(0,w-v-m);d1.push([j,b]);d2.push([Math.max(0,y-v-2*m-j),b]);}
 order[a][m]=[d1,d2].map(l=>l.sort((p,q)=>q[0]-p[0]));
}}
function top(D,n,lim){let v=0;for(let [p,b] of D){let k=Math.min(lim,n[b]);v+=k*p;lim-=k;}return v;}
let best=-1,at=null,num=0;
function choose(ns,left,deg){
 if(ns.length<4){for(let i=0;i<=left;i++)choose([...ns,i],left-i,deg+ns.length*i);return;}
 let n=[...ns,left];deg+=4*left;if(deg>68)return;num++;
 let w=n.reduce((v,x,a)=>v+x*a*(a-1)/2,0),e=Math.max(16,Math.ceil(deg/2)),K=588-9*e-w-J(2*e,28);
 let opt=Infinity;
 for(let m=0;m<=11;m++){
  let s=2*m*K;
  for(let a=0;a<5;a++)if(n[a]){
   let mult=n.slice();mult[a]--;let base=0;for(let b=0;b<5;b++)base+=mult[b]*C(a,b)[0];
   let w0=10-2*a,[d1,d2]=order[a][m];
   s+=n[a]*(base+top(d1,mult,6*w0)+top(d2,mult,w0*(w0-1)/2));
  }
  opt=Math.min(opt,s);
 }
 if(opt>best){best=opt;at=n;}
}
choose([],28,0);assert.equal(best,3074);assert.deepEqual(at,[9,0,0,12,7]);
console.log('PASS 45 tariffs; e=16..34; histograms',num,'highest double sum',best,'at',at.join(','),'disjoint-root cap',best/2,'whole physical cap',best/2+43);
