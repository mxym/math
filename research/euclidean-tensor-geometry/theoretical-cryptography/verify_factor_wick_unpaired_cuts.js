"use strict";
// Literal dual-rail Wick paired-bank and arbitrary factor width preflight.
const tups = [
 [15,16,[[[2,7,11],[8,6,1],[9,10,4],[5,3,0],[14,12,13]],[[10,7,6],[12,0,1],[2,13,8],[9,3,11],[14,5,4]],[[0,14,11],[9,8,7],[2,4,12],[10,1,5],[6,3,13]]]],
 [18,10,[[[1,12,8],[10,17,9],[2,13,11],[3,5,6],[4,15,14],[7,16,0]],[[14,11,12],[16,6,9],[0,1,15],[2,10,4],[3,7,17],[8,5,13]],[[4,9,3],[15,13,7],[5,1,14],[0,11,17],[2,6,8],[10,16,12]]]]
];
function pc(x){let n=0;while(x){x&=x-1;n++;}return n;}
function pre(n,d,M,cycle,report=true){
 const layers=Array.from({length:d},(_,i)=>i%3);
 if(cycle)layers.push(...layers.slice().reverse());
 const k=n/3,G=1<<k,D=layers.length,V=k*D;
 const C=V>>1,L=Math.ceil(V/3);
 const W=M.map(B=>Array.from({length:G},(_,x)=>B.reduce((c,g,i)=>x&(1<<i)?c^g.reduce((a,b)=>a|(1<<b),0):c,0)));
 const Q=Array.from({length:G},(_,x)=>pc(x));
 const K=layers.map((h,j)=>Uint8Array.from({length:G*G},(_,i)=>pc(W[layers[(j+D-1)%D]][i>>k]^W[h][i&(G-1)])));
 let best=32767,ex=null;
 let A=new Int16Array((C+1)*G),B=new Int16Array(A.length);
 let parents=new Array(D);
 for(let first=0;first<(cycle?G:1);first++){
  A.fill(32767);
  if(cycle)A[Q[first]*G+first]=0;
  else for(let z=0;z<G;z++)A[Q[z]*G+z]=0;
  for(let j=1;j<D;j++){
   const E=K[j],M=Math.min(C,k*j);
   B.fill(32767);
   const P=parents[j]=new Uint8Array(A.length);
   for(let w=0;w<=M;w++)for(let x=0;x<G;x++){
    const val=A[w*G+x];if(val>=best)continue;
    let z=x*G;
    for(let y=0;y<G;y++){
     const count=w+Q[y];if(count>C)continue;
     const newval=val+E[z+y],pos=count*G+y;
     if(newval<B[pos]&&newval<best){B[pos]=newval;P[pos]=x;}
    }
   }
   const T=A;A=B;B=T;
  }
  for(let c=L;c<=C;c++)for(let x=0;x<G;x++){
   const v=A[c*G+x]+(cycle?K[0][x*G+first]:0);
   if(v<best){
    best=v;
    let y=x,j=c,w=[y];
    for(let l=D-1;l>0;l--){
     const z=parents[l][j*G+y];j-=Q[y];y=z;w.push(y);
    }
    ex=w.reverse();
    if(cycle&&ex[0]!==first)throw Error("traceback");
   }
  }
 }
 if(!ex)throw Error("no balanced solution");
 const weight=ex.reduce((a,b)=>a+Q[b],0);
 const size=ex.reduce((a,b,j)=>a+((j||cycle)?K[j][ex[(j+D-1)%D]*G+b]:0),0);
 if(weight<L||weight>C||size!==best)throw Error("bad exact witness");
 if(report)console.log(n,d,cycle?"Unpaired cyclic echo":"Paired forward",V,best,weight,ex);
 return best;
}

function rank(B,p=101){
 if(B.length===0||B[0].length===0)return 0;
 const M=B.map(x=>x.map(j=>(j+p)%p)),n=M.length,w=M[0].length;
 let r=0;
 for(let k=0;k<w&&r<n;k++){
  let j=r;while(j<n&&!M[j][k])j++;
  if(j===n)continue;
  [M[r],M[j]]=[M[j],M[r]];
  let z=M[r][k],inv=1;while(z*inv%p!==1)inv++;
  for(let l=k;l<w;l++)M[r][l]=M[r][l]*inv%p;
  for(let i=r+1;i<n;i++){
   const a=M[i][k];if(!a)continue;
   for(let l=k;l<w;l++)M[i][l]=(M[i][l]-a*M[r][l]+p*p)%p;
  }
  r++;
 }
 return r;
}
function wireControl(d){
 const E=Array.from({length:d},(_,i)=>1-(i&1));E.push(...E.slice().reverse());
 const L=E.length;let cnt=0;
 for(let h=0;h<1<<L;h++){
  const A=[],B=[];
  for(let i=0;i<L;i++)((h>>>i)&1?A:B).push(i);
  const p=A.map(i=>B.map(j=>i<j?1:-E[i]*E[j]));
  const m=A.map(i=>B.map(j=>i<j?E[i]*E[j]:-1));
  let w=0;
  for(let i=0;i<L;i++)w+=((h>>>i)^(h>>>((i+1)%L)))&1;
  if(rank(p)+rank(m)<w)throw Error("one-wire estimate via two channels");
  cnt++;
 }
 return cnt;
}
function brute(n,d,M,cycle){
 const r=Array.from({length:d},(_,i)=>i%3);
 if(cycle)r.push(...r.slice().reverse());
 const N=r.length*n/3,g=n/3,G=1<<g;
 const j=r.map(i=>M[i]);
 const W=j.map(B=>Array.from({length:G},(_,x)=>B.reduce((c,g,i)=>x&(1<<i)?c^g.reduce((a,b)=>a|(1<<b),0):c,0)));
 let best=32767;
 for(let h=0;h<1<<N;h++){
  const k=pc(h),lo=Math.ceil(N/3),hi=N>>1;
  if(k<lo||k>hi)continue;
  const arr=W.map((w,i)=>w[(h>>>(i*g))&(G-1)]);
  let q=cycle?pc(arr[0]^arr[arr.length-1]):0;
  for(let j=1;j<arr.length;j++)q+=pc(arr[j]^arr[j-1]);
  best=Math.min(best,q);
 }
 return best;
}
const tiny=[[[0,1,2],[3,4,5]],[[0,3,4],[1,2,5]],[[0,2,4],[1,3,5]]];
for(let d=2;d<=3;d++)for(const cyc of [false,true])
 if(pre(6,d,tiny,cyc,false)!==brute(6,d,tiny,cyc))throw Error("brute DP check");
let controls=0;
for(let d=1;d<=6;d++)controls+=wireControl(d);
console.log("one-wire signed rank controls",controls,"+ four brute cut controls");
for(const [n,d,g] of tups){
 const a=pre(n,d,g,false),b=pre(n,d,g,true);
 if(a!==n||b!==2*n)throw Error("frozen minimum changed");
 console.log("paired/unpaired width floors",2*a,b);
}
