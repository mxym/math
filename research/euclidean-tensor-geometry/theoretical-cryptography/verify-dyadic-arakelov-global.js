#!/usr/bin/env node
'use strict';
// Exact magnitude bounds for the dyadic Arakelov theta proof.
// No floating point arithmetic is used for any inequality.
const ok=(v,s)=>{if(!v)throw Error(s)};
const gcd=(a,b)=>{while(b!==0n)[a,b]=[b,a%b];return a<0n?-a:a};
function R(a,b=1){a=BigInt(a);b=BigInt(b);if(b<0){a=-a;b=-b}const d=gcd(a,b);return[a/d,b/d]}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]];
const sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>R(a[0]*b[1],a[1]*b[0]);
const pow=(a,k)=>R(a[0]**BigInt(k),a[1]**BigInt(k));
const less=(a,b)=>a[0]*b[1]<b[0]*a[1];
const ONE=R(1),ZERO=R(0);
function expLower(x,count=64){
  let p=ONE,s=ONE;
  for(let j=1;j<=count;j++){p=div(mul(p,x),R(j));s=add(s,p)}
  return s;
}
function expUpperSmall(x,count=40){
  let p=ONE,s=ONE;
  for(let j=1;j<=count;j++){p=div(mul(p,x),R(j));s=add(s,p)}
  return add(s,div(mul(p,div(x,R(count+1))),sub(ONE,div(x,R(count+2)))));
}
const fact=n=>{let x=1n;for(let j=1n;j<=BigInt(n);j++)x*=j;return x};
function VN(N){
  let p=fact(N)**2n;
  for(let j=1n;j<BigInt(N);j++)p*=j**j*(j+1n)**(j-1n);
  return R(p,BigInt(N-1)**BigInt(N*(N-1)));
}
const schurRows=[[4,R(61,50),2],[5,R(27,20),2],[6,R(73,50),2],[7,R(3,2),2],
  [8,R(113,100),1],[10,R(6,5),1],[16,R(33,25),1],[64,R(3,2),1]];
for(const [N,E,extra] of schurRows){
  const m=N*(N-1);ok(less(mul(VN(N),pow(E,m)),R(BigInt(extra)**BigInt(m/2))),
    'exact Schur rational row '+N);
}
// More efficient interval logarithms for the one larger product.
const Q=1n<<64n;
function logSmall(a,b){
  // 1 <= a/b <= 2; 32 artanh terms, scaled floor sums.
  const g=a-b,h=a+b;
  ok(g>=0n&&3n*g<=h,'log argument normalized');
  let low=0n,gp=g,hp=h;
  for(let j=0;j<32;j++){
    low+=(2n*gp*Q)/(BigInt(2*j+1)*hp);
    gp*=g*g;hp*=h*h;
  }
  // 2*(1/3)^65/(65*(1-(1/3)^2)) < 2^-64.
  ok(18n*Q<520n*3n**65n,'log tail bound');
  return [low,low+33n];
}
const log2=logSmall(2n,1n);
function logR(a,b=1){
  a=BigInt(a);b=BigInt(b);let o=0n;
  while(a>=2n*b){b*=2n;o++}while(a<b){a*=2n;o--}
  const l=logSmall(a,b);
  return o>=0n?[l[0]+o*log2[0],l[1]+o*log2[1]]
    :[l[0]+o*log2[1],l[1]+o*log2[0]];
}
const N=2048n,m=N*(N-1n), tab=[null];
for(let j=1n;j<=N;j++)tab.push(logR(j));
let L=m*logR(41,25)[1]-m*tab[N-1n][0];
for(let j=1n;j<=N;j++)L+=2n*tab[j][1];
for(let j=1n;j<N;j++)L+=j*tab[j][1]+(j-1n)*tab[j+1n][1];
ok(L<0n,'N=2048 exact Schur cutoff');
ok(less(R(891,250),expLower(R(51,40)))&&less(R(7,2),expLower(R(13,10))),'high shell packing thresholds');
ok(less(R(41),pow(R(641,100),2))&&less(R(3,2),pow(R(5,4),2)),'rational square-root bounds');
const Z6=div(R(64,63),sub(ONE,R(3,40*8**4)));
const Z4=div(R(16,15),sub(ONE,R(1,3*64**2)));
ok(less(Z6,R(127,125))&&less(Z4,R(1067,1000)),'Dedekind zeta bounds');
function medium(t,seq,Z){
  return mul(Z,seq.reduce((a,[k,c])=>add(a,div(R(k),expLower(mul(R(t),c)))),ZERO));
}
const u8=medium(24,[[3,R(1,5)],[1,R(11,50)],[1,R(7,20)],[1,R(23,50)]],R(127,125));
const u16=medium(48,[[7,R(1,10)],[2,R(13,100)],[6,R(1,5)],[48,R(8,25)]],R(127,125));
const u64=medium(128,[[2047,R(1,10)]],R(1067,1000));
ok(less(u8,R(31,1000))&&less(u16,R(64,1000))&&less(u64,R(62,10000)),'three medium shells');
const high8=div(R(9,128),expLower(R(8,5))), high16=div(R(9,256),expLower(R(16,5)));
ok(less(high8,R(15,1000))&&less(high16,R(2,1000)),'small dimension high shell');
ok(less(R(16+31+15,1000),R(1,16))&&less(R(16+64+2,1000),R(1,12))&&
  less(add(add(R(67,1000),R(62,10000)),R(3,320)),R(1,12)),'competitor budgets');
ok(less(expUpperSmall(R(1,4)),R(9,7))&&less(expUpperSmall(R(1,3)),R(7,5)),'local spectral lower bounds');
ok(less(R(1,45),R(1,36))&&less(R(1,22),R(1,21)),'local log-radius separation');
for(const [d,t,a] of [[8,24,R(7,9)],[16,48,R(5,7)],[64,128,R(5,7)]]){
  const s=sub(mul(a,R(t)),ONE);
  ok(less(R(3*d),expLower(s)),'small tail scalar sum');
  const lhs=R(102*d*d*t),delta=sub(mul(R(2),a),ONE);
  const rhs=mul(div(a,R(2)),expLower(mul(delta,R(t))));
  ok(less(lhs,rhs),'local shell strict inequality');
}
// Check the elementary dyadic local norm statement in F2[pi]/pi^4.
// bar(pi) = pi+pi^2+pi^3 for all the fields in this statement.
function fm(a,b){
  let x=0;for(let i=0;i<4;i++)if(b>>i&1)x^=a<<i;
  return x&15;
}
for(let a=1;a<16;a+=2){
  let b=0,p=1;for(let i=0;i<4;i++){if(a>>i&1)b^=p;p=fm(p,14)}
  ok(fm(a,b)===1,'all eight local unit norms');
}
console.log('PASS exact Schur small rows:',schurRows.length,'N=2048 log margin over 2^64:',String(L));
console.log('PASS three global shell budgets, three local Hessian controls, eight local unit norms.');
