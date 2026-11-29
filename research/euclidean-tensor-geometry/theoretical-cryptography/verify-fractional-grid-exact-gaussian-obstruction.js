#!/usr/bin/env node
"use strict";
const Z=BigInt;
function insist(x,s){if(!x)throw Error(s);}
const I=n=>Array.from({length:n},(_,i)=>i),mod=(n,m)=>(n%m+m)%m;
function points(d,L){
  return d===1?I(2*L+1).map(i=>[i-L]):I(2*L+1).flatMap(i=>I(2*L+1).map(j=>[i-L,j-L]));
}
const N=(x,t)=>{
  if(x.length===1)return x[0]**2;
  return x[0]**2+x[1]**2+t*x[0]*x[1];
};
const B=(x,y,t)=>N(x.map((v,j)=>v+y[j]),t)-N(x,t)-N(y,t);
const key=(x,m)=>x.reduce((r,v,i)=>r+mod(v,m)*m**i,0);
let series=0,identity=0,odd=0;
for(const [dim,typ] of [[1,0],[2,0],[2,1]])for(let m=2;m<=11;m++){
  const R=Math.floor(m/2),T=R+2,G=m**dim,zero=I(dim).map(()=>0);
  const chars=I(G).map(i=>I(dim).map(()=>{const a=i%m;i=Math.floor(i/m);return a;}));
  const minus=chars.map(x=>chars.map(y=>key(x.map((v,j)=>v-y[j]),m)));
  const g=I(T+1).map(()=>I(G).map(()=>0n)),d=I(T+1).map(()=>I(G).map(()=>0n));
  for(const v of points(dim,T+2)){const h=N(v,typ);if(h<=T)g[h][key(v,m)]++;}
  d[0][0]=1n;
  for(let a=1;a<=T;a++)for(let r=0;r<G;r++){
    let v=0n;
    for(let h=1;h<=a;h++)for(let j=0;j<G;j++)v+=g[h][j]*d[a-h][minus[r][j]];
    d[a][r]=-v;
  }
  const target=[R,...zero.slice(1)],r=key(target,m);
  insist(d.slice(0,R).every(v=>v[r]===0n),"no earlier term");
  insist(d[R][r]===Z(m%2?1:2)*((-1n)**Z(R)),"parity multiplicity");
  series++;
  for(let n=0;n<=T;n++)for(let r=0;r<G;r++){
    let a=0n;
    for(let h=0;h<=n;h++)for(let z=0;z<G;z++)a+=g[h][z]*d[n-h][minus[r][z]];
    insist(a===(n===0&&r===0?1n:0n),"modular inverse normalization");identity++;
  }
  if(m%2===1&&m>=3){
    const v=[1,...zero.slice(1)],cand=points(dim,2*m),W=points(dim,7).filter(w=>N(w,typ)>0);
    let tie=0;
    for(const r of cand){
      if(!W.some(w=>B(r,w,typ)>=m*N(w,typ)))continue;
      const u2=N(r.map((x,j)=>x-R*v[j]),typ);
      const d2=Math.min(N(r,typ),...W.map(w=>N(r.map((x,j)=>x-m*w[j]),typ)));
      insist(u2>=1,"omitted nonzero move");
      if(u2>R+1)continue;
      const low=R+1-u2;
      insist(d2>=low*low,"omitted exponent barrier");
      if(d2===low*low){
        insist(r.every((x,j)=>x===(R+1)*v[j]),"unique first omitted image");tie++;
      }
      odd++;
    }
    insist(tie===1,"one leading omitted image observed");
  }
}
let slope=0,dense=0;
for(let R=1n;R<=256n;R++){
  const m=2n*R+1n,An=4n*(R+1n)**2n,Ad=m*m,cN=R+1n,cD=m;
  insist(An>Ad&&An*R<Ad*(R+1n),"A* below coarse upper");
  insist(2n*cN>cD,"seam integral bound strictly below one");
  insist(An>(R+1n)*(An-Ad),"odd leading width above even amplitude barrier");slope++;
  for(let j=-8n;j<=8n;j++){
    const partner=-j-m;
    insist(j*j+j*m===partner*partner+partner*m&&mod(Number(j-partner),2)===1,"complex theta pair");dense++;
  }
}
console.log("PASS modular formal inverses, inversion terms, omitted-image inequalities:",series,identity,odd);
console.log("PASS rational odd-grid threshold and cancelling theta pairs:",slope,dense);
