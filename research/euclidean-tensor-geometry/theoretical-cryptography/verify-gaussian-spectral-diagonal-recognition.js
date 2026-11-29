#!/usr/bin/env node
'use strict';
// Synthetic checks for the scalar variance-cost inequality and convex recognition.
// Exact rational fixture bounds first, then independent floating moment and dual checks.
const ok=(v,s)=>{if(!v)throw Error(s)};
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
function R(a,b=1n){a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b}const d=gcd(a,b);return[a/d,b/d]}
const add=(a,b)=>R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]];
const sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>R(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>R(a[0]*b[1],a[1]*b[0]);
const pow=(a,k)=>R(a[0]**BigInt(k),a[1]**BigInt(k));
const less=(a,b)=>a[0]*b[1]<b[0]*a[1];
let T=R(1),et=R(1);
for(let i=1;i<=8;i++){T=mul(T,R(3,i));et=add(et,T)}
ok(less(R(20),et),"Taylor gives exp(3)>20");
const e6=R(1,400), on=R(1);
const tf=div(mul(R(24),e6),mul(pow(sub(on,e6),2),sub(on,pow(e6,2))));
ok(less(tf,R(1,15)),"dual positive expansion bound");
const z=R(1,20),q3=pow(z,3);
const m1=add(mul(R(2),z),div(mul(R(6),q3),sub(on,mul(R(2),q3))));
const m2=add(mul(R(4),z),div(mul(R(36),q3),sub(on,mul(R(4),q3))));
ok(less(m1,R(102,1000))&&less(m2,R(206,1000)),"primal geometric upper tails");
ok(less(R(412,1000),div(sub(R(2),mul(R(3),R(102,1000))),R(4))),"positive primal bracket");
let exactMoments=0;
for(let k=20;k<=180;k++){
  const z=R(1,k);
  let m=[R(0),R(0),R(0),R(0)];
  for(let j=0;j<=12;j++){
    const V=j*(j+1),wj=pow(z,V/2);
    for(let i=0;i<=3;i++)m[i]=add(m[i],mul(wj,R(V**i)))
  }
  let M=m.slice(1).map(x=>div(x,m[0])),s=add(R(1,4),M[0]),v=sub(M[1],pow(M[0],2));
  let third=add(sub(M[2],mul(R(3),mul(M[0],M[1]))),mul(R(2),pow(M[0],3)));
  ok(less(R(0),sub(mul(s,third),mul(R(2),pow(v,2)))),"exact truncated primal curvature");
  exactMoments++;
}
// Test the active tangent rational cut direction on a synthetic convex
// max-affine model and enforce the correct orientation for every point.
const pl=[[[R(0),R(0)],[R(1,3),R(-1,3)]],[[R(0),R(0)],[R(2,3),R(-1,3)]]];
const line=(p,x)=>add(mul(p[0],x),p[1]);
const active=(i,x)=>less(line(pl[i][0],x),line(pl[i][1],x))?pl[i][1]:pl[i][0];
const rhs=R(1,2);
const a0=[R(2),R(2)],v2=[R(1),R(1)];
const selected=a0.map((a,i)=>active(i,a));
const pair=(u,w)=>v2.reduce((s,x,i)=>add(s,mul(x,line(u[i],w[i]))),R(0));
ok(less(rhs,pair(selected,a0)),"strict cut violation");
let cuts=0;
for(let i=0;i<=40;i++)for(let j=0;j<=40;j++){
  const a=[R(i,20),R(j,20)],mx=a.map((x,k)=>active(k,x));
  if(!less(rhs,pair(mx,a))){ok(!less(rhs,pair(selected,a)),"valid membership cut");cuts++}
}
function primal(a){
  let Z=0,y1=0,y2=0,y3=0;
  for(let j=-70;j<=70;j++){
    const Y=(j+.5)**2,p=Math.exp(-a*Y/2);Z+=p;y1+=p*Y;y2+=p*Y*Y;y3+=p*Y**3;
  }
  y1/=Z;y2/=Z;y3/=Z;
  const v=y2-y1*y1,j=y3-3*y1*y2+2*y1**3;
  return [a-1/y1,1-v/(2*y1*y1),(y1*j-2*v*v)/(4*y1**3)];
}
function dual(a){
  const B=2*Math.PI**2,t=B/a;let f=0,fp=0,fpp=0;
  for(let j=1;j<=40;j++)for(let k=1;k<=40;k++){
    const h=(2*j-1)*k,v=4*k*Math.exp(-h*t);
    f+=v;fp-=h*v;fpp+=h*h*v;
  }
  const d=1+t*f;
  return [B*f/d,-t*t*(fp-f*f)/d**2,(t**4/B)*((1+t*f)*fpp+2*fp/t-2*f*fp-2*t*fp*fp-2*f*f/t)/d**3];
}
let vars=0,saddle=0;
for(let j=0;j<=312;j++){
  const a=.85+j/25;
  const x=primal(a),y=dual(a);
  for(let i=0;i<3;i++)ok(Math.abs(x[i]-y[i])<2e-10,"independent series mismatch");
  ok(x[0]>0&&x[1]>0&&x[1]<1&&x[2]>0,"sampled shape")
  vars++
}
for(let j=0;j<=50;j++){
  const a=1+j/5,[phi,p]=primal(a),q=(a+phi)/2;
  const L=(b)=>Math.max(q-b,primal(b)[0]-q),X=p/(1+p),Y=1/(1+p);
  const H=(b)=>q*(X-Y)+Y*primal(b)[0]-X*b;
  ok(Math.abs(L(a)-H(a))<1e-12,"one-variable primal-dual equality");
  for(let i=0;i<=80;i++){
    const b=.5+i*.15;ok(L(b)>=L(a)-1e-12&&H(b)>=H(a)-1e-12,"one-variable saddle");saddle++
  }
}
console.log('PASS exact analytic boundary constants, truncated primal rows and active cuts:',exactMoments,cuts);
console.log('PASS floating independent curvature and saddle checks:',vars,saddle);
