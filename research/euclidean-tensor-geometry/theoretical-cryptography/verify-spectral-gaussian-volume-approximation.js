#!/usr/bin/env node
'use strict';
// Synthetic checks of exact linear-algebra identities and independent floating
// confirmation of the scalar theta and critical-window formulas. This is not
// an implementation of the convex-body volume algorithm.
const ok=(b,msg)=>{if(!b)throw Error(msg)};
const PI=Math.PI, ex=Math.exp;
const near=(a,b,tol,msg)=>ok(Math.abs(a-b)<=tol*(1+Math.abs(b)),msg+': '+a+' vs '+b);

let hadRows=0,regRows=0;
// Integer Sylvester Hadamard entries and its exact square matrices.
for(const m of [1,4,16,64]){
  const parity=x=>{let p=0;for(;x;x>>=1)p^=x&1;return p};
  const H=Array.from({length:m},(_,i)=>Array.from({length:m},(_,j)=>parity(i&j)?-1n:1n));
  for(let i=0;i<m;i++)for(let j=0;j<m;j++){
    const u=H[i].reduce((a,x,k)=>a+x*H[j][k],0n);
    ok(u===(i===j?BigInt(m):0n),'Hadamard orthogonality');hadRows++;
  }
  // On the exact split (I,H/s;H^T/s,I), confirm twice the scaled
  // projector composed with itself, and a toy boundary regularization.
  const q=BigInt(Math.sqrt(m)), P=Array.from({length:2*m},(_,i)=>
    Array.from({length:2*m},(_,j)=>i===j?q:i<m&&j>=m?H[i][j-m]:j<m&&i>=m?H[j][i-m]:0n));
  const out=x=>P.map(row=>row.reduce((a,e,j)=>a+e*x[j],0n));
  for(let j=0;j<2*m;++j){
    const x=Array(2*m).fill(0n);x[j]=1n;
    const y=out(x),z=out(y);
    ok(z.every((z0,i)=>z0===2n*q*y[i]),'projector composition');
    // If M0 = I - P/(2q) is PSD and the variance approximation
    // subtracts eps P/(2q), adding eps I gives (1+eps)M0.
    const t=3n;
    for(let i=0;i<2*m;++i){
      const left=2n*q*t*x[i]-t*y[i]+2n*q*x[i]-y[i];
      const right=(t+1n)*(2n*q*x[i]-y[i]);
      ok(left===right,'boundary regularization');
      regRows++
    }
  }
}
function cumul(a,t){
  let S=0,m=0,m2=0,m3=0,m4=0;
  for(let j=-36;j<=36;j++){
    const x=j+t,w=ex(-a*x*x/2);
    S+=w;m+=x*w;m2+=x*x*w;m3+=x*x*x*w;m4+=x*x*x*x*w;
  }
  m/=S;m2/=S;m3/=S;m4/=S;
  return [m,m2-m*m,m4-4*m*m3+6*m*m*m2-3*m**4-3*(m2-m*m)**2]
}
function scal(a){
  const w=2*PI/a,b=[];
  for(let i=1;i<=80;++i){const r=ex(-2*PI**2*(2*i-1)/a);b.push(2*r/(1-r)**2)}
  return {w,b,s:1/a+w*w*b.reduce((x,y)=>x+y,0),
    k:w**4*b.reduce((x,y)=>x+y/24+y*y/8,0)}
}
let curvature=0,root=0;
for(const a of [2,3,4,6,8,10,16,24,36]){
  const {w,b,s,k}=scal(a);
  const [_,v,m4]=cumul(a,.5);
  near(v,s,3e-14,'half-shift variance');near(-m4/24,k,3e-14,'quartic constant');
  ok(s>1/a&&k>0,'strict maximum excess and quartic');
  let before=Infinity;
  for(let j=0;j<=200;++j){
    const t=j/400, z=2*PI*t;
    const d=b.reduce((ss,bi)=>{
      const bot=1+bi*(1-Math.cos(z));
      return ss+bi*Math.cos(z)/bot-(bi*Math.sin(z)/bot)**2;
    },0);
    const pp=1/a+w*w*d;
    near(cumul(a,t-.5)[1],pp,3e-14,'curvature primal vs theta');
    ok(pp<=s+1e-14,'curvature envelope');
    if(j>0){
      const cur=b.reduce((x,bi)=>x+bi*Math.sin(z)/z/(1+bi*(1-Math.cos(z))),0);
      ok(cur<before+1e-14,'scalar derivative ratio monotone');before=cur;root++;
    }
    curvature++;
  }
}
function simpson(f,R,div=8000){
  let S=f(-R)+f(R),step=2*R/div;
  for(let j=1;j<div;++j)S+=(j&1?4:2)*f(-R+j*step);
  return S*step/3;
}
function intN(a,lam,n,u){
  const {w,b,s}=scal(a),c=1/s+lam/Math.sqrt(n);
  const h=u/n**.25;
  // Avoid subtraction of the cancelled quadratic part near criticality.
  const z=w*h, t=2*Math.sin(z/2)**2, quadratic=z*z/2;
  const per=b.reduce((acc,bi)=>acc+(
       Math.log1p(bi*t)-bi*quadratic),0);
  const pot=per+(s-1/c)*h*h/2;
  return ex(n*pot)/Math.sqrt(2*PI*c);
}
const a=12,{s,k}=scal(a),c0=1/s;
let windows=0;
for(const lam of [-1,0,1]){
  const lim=simpson(u=>ex(lam*u*u/(2*c0*c0)-k*u**4)/Math.sqrt(2*PI*c0),28);
  const f=simpson(u=>intN(a,lam,65536,u),28);
  const g=simpson(u=>intN(a,lam,1048576,u),28);
  ok(Math.abs(g-lim)<Math.abs(f-lim)&&Math.abs(g/lim-1)<.002,'critical window check');
  console.log('lambda / limiting normalized integral / n=2^20:',lam,lim.toFixed(10),g.toFixed(10));
  windows++;
}
// Independently compare a two-dimensional supplied lattice sum with
// two-field quadrature: one subcritical symmetric mode, one supercritical
// antisymmetric mode.  This checks the positive mixed-field normalization.
const lam0=1,lam1=4.5,aa=12;
let exactZ=0,Z0=0;
for(let j=-12;j<=12;++j){
  const x=j+.5;
  Z0+=ex(-aa*x*x/2);
  for(let k=-12;k<=12;++k){
    const y=k+.5;
    exactZ+=ex(-aa*(x*x+y*y)/2+lam0*(x+y)**2/4+lam1*(x-y)**2/4);
  }
}
function MGF(h){
  let ans=0;for(let j=-6;j<=6;++j){const x=j+.5;ans+=ex(-aa*x*x/2+h*x)}
  return ans/Z0;
}
const steps=340,R0=10,step=2*R0/steps;
let gauss=0;
for(let j=0;j<steps;++j)for(let k=0;k<steps;++k){
  const g=-R0+(j+.5)*step,h=-R0+(k+.5)*step;
  const t=Math.sqrt(lam0/2)*g,u=Math.sqrt(lam1/2)*h;
  gauss+=ex(-(g*g+h*h)/2)*MGF(t+u)*MGF(t-u);
}
gauss*=step*step/(2*PI);
near(gauss,exactZ/(Z0*Z0),3e-11,'mixed spectral integral');
console.log('PASS floating subcritical+supercritical two-field normalization:', gauss.toFixed(12));
console.log('PASS exact Hadamard/regularization cases:',hadRows,regRows);
console.log('PASS floating theta and critical-window checks:',curvature,root,windows);
