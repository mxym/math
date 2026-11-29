#!/usr/bin/env node
"use strict";
const Z=BigInt;
function insist(ok,s){if(!ok)throw Error(s);}
function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;}
function f(a,b=1n){
  a=Z(a);b=Z(b);if(b<0n){a=-a;b=-b;}
  const g=gcd(a,b);return [a/g,b/g];
}
const add=([a,b],[c,d])=>f(a*d+b*c,b*d), mul=([a,b],[c,d])=>f(a*c,b*d);
const neg=([a,b])=>[-a,b], sub=(a,b)=>add(a,neg(b)), div=(a,[b,c])=>mul(a,f(c,b));
const sq=a=>mul(a,a), eq=([a,b],[c,d])=>a===c&&b===d, lt=([a,b],[c,d])=>a*d<b*c;
let seam=0;
for(const A of [f(39,10),f(4),f(41,10),f(257,64),f(255,64)])
 for(const lam of [f(1,2),f(1),f(3,2),f(2)]) for(let i=0;i<=24;i++){
  const a=div(mul(A,lam),f(2)), b=sub(a,lam), z=f(i,8), x=add(a,z);
  const y=sub(x,mul(A,lam)), w=div(sub(A,f(1)),A), boost=mul(w,sub(sq(x),sq(y)));
  insist(eq(sub(sq(b),sq(lam)),div(mul(mul(sq(lam),A),sub(A,f(4))),f(4))),"offset exponent");
  insist(eq(sub(sq(sub(x,lam)),sq(b)),add(mul(f(2),mul(b,z)),sq(z))),"direct seam");
  insist(eq(sub(add(sq(add(y,lam)),boost),sq(b)),add(mul(f(2),mul(a,z)),sq(z))),"near alias");
  const far=sub(add(sq(sub(y,lam)),boost),sq(b));
  const farFormula=add(add(mul(f(4),mul(a,lam)),mul(f(2),mul(sub(a,mul(f(2),lam)),z))),sq(z));
  insist(eq(far,farFormula),"far alias");seam++;
 }
const norm=x=>x[0]*x[0]+x[1]*x[1], dot=(x,y)=>x[0]*y[0]+x[1]*y[1];
let ali=0,tie=0,pts=0;
for(let shift=-2;shift<=2;shift++)for(let ht=4;ht<=7;ht++){
  const W=[];
  for(let i=-5;i<=5;i++)for(let j=-5;j<=5;j++)if(i||j)W.push([4*i+shift*j,ht*j]);
  insist(W.every(w=>norm(w)>=16),"shortest unit");
  for(let i=-13;i<=13;i++)for(let j=-15;j<=15;j++){
    const Z0=[i,j];
    if(W.some(w=>2*dot(Z0,w)>4*norm(w)))continue;
    pts++;
    for(const V of [[4,0],[-4,0]])for(const w of W){
      const F=4*norm([i-V[0],j-V[1]])+3*(norm([i+4*w[0],j+4*w[1]])-norm(Z0));
      insist(F>=64,"closest alias squared distance");
      if(F===64){
        insist(w[0]===-V[0]&&w[1]===-V[1]&&i===2*V[0]&&j===0,"unique tight alias");tie++;
      }
      ali++;
    }
  }
}
// K(sqrt(3)/2)/(2*pi) is 1/4 of this series.
// Consecutive terms have ratio at most 3/4, so the tail is at most 4 times the next.
let S=f(1),T=f(1);
for(let j=0n;j<24n;j++){
  T=mul(T,mul(f(3,4),sq(f(2n*j+1n,2n*j+2n))));S=add(S,T);
}
const next=mul(T,mul(f(3,4),sq(f(49,50))));
const lo=div(S,f(4)),hi=add(lo,next);
insist(lt(f(343,1000),lo)&&lt(hi,f(344,1000)),"certified elliptic constant bracket");
console.log("PASS exact normal seam, scaled Voronoi samples, aliases, equalities:",seam,pts,ali,tie);
console.log("PASS 343/1000 < K(sqrt(3)/2)/(2*pi) < 344/1000");
