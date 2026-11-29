#!/usr/bin/env node
"use strict";
// Synthetic rational checks for the forward-law spline identities.
const range=n=>Array.from({length:n},(_,i)=>i);
function ok(x,s){if(!x)throw new Error(s);}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a;}
const abs=x=>x<0n?-x:x;
const ct=a=>a.reduce((s,x)=>s+x,0);
const mod=(x,p)=>((x%p)+p)%p;
function pop(x){let n=0;while(x){x&=x-1;n++;}return n;}
function fact(n){let d=1n;for(let j=2;j<=n;j++)d*=BigInt(j);return d;}
function signs(a){return range(1<<a.length).map(j=>[a.reduce((r,x,i)=>j>>i&1?r+x:r,0),pop(j)&1?-1n:1n]);}
// x2 is twice the argument. The numerator always carries an additional factor of 2,
// making the symmetric exponent-zero value at the knot integral.
function spline(a,diff,p){
  const n=a.length, A=ct(a), exp=n-1-diff, part=signs(a);
  const den=2n*(1n<<BigInt(exp))*fact(exp)*a.reduce((d,x)=>d*BigInt(x),1n);
  return [x2=>{
    let rn=0n;
    for(let j=-Math.ceil((A+Math.abs(x2))/(2*p))-1;j<=Math.ceil((A+Math.abs(x2))/(2*p))+1;j++){
      const t=x2+2*p*j;
      if(Math.abs(t)>A)continue;
      for(const [l,sg] of part){
        const v=t+A-2*l;
        if(v>0)rn+=sg*2n*(BigInt(v)**BigInt(exp));
        else if(v===0&&exp===0)rn+=sg;
      }
    }
    return rn;
  },den];
}
function verifyBins(a,b,p){
  const d=2*p*a*b, count=range(p).map(()=>0n);
  for(let i=0;i<d;i++){
    const n=2*i+1, k=Math.floor((p*b*n+d)/(2*d)), l=Math.floor((-p*a*n+d)/(2*d));
    count[mod(a*k+b*l,p)]++;
  }
  const [f,D]=spline([a,b],0,p);
  ok(count.every((x,s)=>x*D===f(2*s)*BigInt(d)),"cube slices vs Haar arc count");
}
let arcs=0, knots=0;
for(let a=1;a<=7;a++)for(let b=a;b<=7;b++)if(gcd(a,b)===1)for(let p=2;p<=10;p++){
  verifyBins(a,b,p);++arcs;
  const q=range(2*p).map(()=>0n), A=a+b;
  for(const [x,w] of [[-A,1n],[a-b,-1n],[b-a,-1n],[A,1n]])q[mod(x,2*p)]+=w;
  const onKnot=range(p).reduce((s,i)=>s+abs(q[2*i]),0n);
  const neighbor=range(p).reduce((s,i)=>s+abs(q[mod(2*i-1,2*p)]+q[mod(2*i+1,2*p)]),0n);
  if(a%p===0||b%p===0)ok(q.every(x=>x===0n),"uniform knots");
  else if(A%2===0)ok(onKnot>0n&&neighbor===0n,"nonzero integer knot norm");
  else ok(onKnot===0n&&neighbor>0n,"nonzero half knot neighbor norm");
  ++knots;
}
function* multisets(n,min=1,pre=[]){
  if(!n){yield pre;return;}
  for(let x=min;x<=6;x++)yield* multisets(n-1,x,[...pre,x]);
}
let mass=0, curvature=0, uniform=0;
for(let n=3;n<=5;n++)for(const a of multisets(n))if(a.reduce(gcd)===1)for(let p=2;p<=10;p++){
  const [f,D]=spline(a,0,p), [d2]=spline(a,2,p);
  const fs=range(p).map(s=>f(2*s)), ds=range(p).map(s=>d2(2*s));
  ok(fs.reduce((s,x)=>s+x,0n)===D&&fs.every(x=>x>=0n),"exact syndrome mass");
  ok(ds.reduce((s,x)=>s+x,0n)===0n,"curvature mass conservation");
  ++mass;
  if(a.some(x=>x%p===0)){
    ok(fs.every(x=>x*BigInt(p)===D)&&ds.every(x=>x===0n),"exact uniform curvature");
    ++uniform;
  }else{ok(ds.some(x=>x!==0n),"strict quadratic curvature");++curvature;}
}
// Independent moving-boundary calculation for the tilted and untilted examples.
// y0=(p-1)/2; integrate u in [(y+p z-.5)/p,(y+p z+.5)/p] cap [-.5,.5].
// Check which endpoint velocities jump for rational one-sided y's, and evaluate
// the limiting endpoint densities exactly on the wall.
function endpointJumps(p){
  const y2=p-1, expected=[];
  for(let k=-2;k<=2;k++) {
    function params(s){
      // y=(y2+s/2)/2, while the endpoint denominator is 4p.
      const L=2*y2+s+4*p*k-2, U=2*y2+s+4*p*k+2;
      const lo=Math.max(L,-2*p),hi=Math.min(U,2*p);
      return lo<hi?[Number(L>-2*p),Number(U<2*p)]:[0,0];
    }
    const a=params(-1), b=params(1);
    const z0=2*y2+4*p*k;
    if(b[0]!==a[0])expected.push([(z0-2)/(2*p),a[0]-b[0]]);
    if(b[1]!==a[1])expected.push([(z0+2)/(2*p),b[1]-a[1]]);
  }
  return expected.sort((x,y)=>x[0]-y[0]);
}
let walls=0;
for(let p=3;p<=19;p+=2) {
  const jumps=endpointJumps(p), [g,D]=spline([1,1,1],0,p);
  ok(String(jumps)==="-1,1,1,-1","two ending/starting interval endpoints");
  for(const tilt of [0,1])for(let x=0;x<p;x++){
    const q=jumps.reduce((r,[u,s])=>r+BigInt(s)*g(2*x-tilt*u),0n);
    if(!tilt)ok(q===0n,"untilted wall canceled");
    if(tilt&&x===1)ok(q*2n===-D,"tilted jump density -1/(2p)");
    ++walls;
  }
}
// Check the finite rank-one annihilator intersection used in (2), independently
// by searching congruence-lattice translates in a small exhaustive family.
function product(a,b){return a[0]*b[0]+a[1]*b[1];}
function rank2(L){
  if(!L.some(a=>a[0]||a[1]))return 0;
  return L.some(a=>L.some(b=>a[0]*b[1]!==a[1]*b[0]))?2:1;
}
let alias=0;
for(let p=2;p<=7;p++)for(let i=-2;i<=2;i++)for(let j=-2;j<=2;j++){
  const B=[[1,0],[0,1],[i,j],[i-j,j+1]];
  for(const x of range(p))for(const y of range(p))if(x||y){
    const J=B.filter(b=>mod(product(b,[x,y]),p)===0), r=rank2(J);
    let exists=r===0;
    if(r===1){
      const [a,b]=J.find(l=>l[0]||l[1]), d=gcd(Math.abs(a),Math.abs(b));
      exists=range(p).some(u=>mod(u*b/d,p)===x&&mod(-u*a/d,p)===y);
    }
    let brute=false;
    // All columns in this family are bounded and primitive perpendicular generators
    // have coordinates at most 4. One t modulo p then gives a bounded lift.
    for(let a=-4;a<=4&&!brute;a++)for(let b=-4;b<=4&&!brute;b++){
      const k=[x+a*p,y+b*p];
      if(J.every(q=>product(k,q)===0))brute=true;
    }
    ok(brute===exists,"finite aliases / annihilator intersection");++alias;
  }
}
console.log("PASS exact two-weight Haar arc / knot checks =",arcs,knots);
console.log("PASS spline mass / nonuniform curvature / exact uniform cases =",mass,curvature,uniform);
console.log("PASS rational wall samples / finite Fourier alias tests =",walls,alias);
