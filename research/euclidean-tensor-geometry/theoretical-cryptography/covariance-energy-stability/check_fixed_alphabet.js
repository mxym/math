"use strict";
const g=(x,y)=>{x=x<0n?-x:x;while(y){let t=x%y;x=y;y=t;}return x;};
function F(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error("division by zero");if(d<0n){n=-n;d=-d;}let k=g(n,d);return [n/k,d/k];}
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]];
const sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
const cmp=(a,b)=>a[0]*b[1]-b[0]*a[1];
const eq=(a,b)=>cmp(a,b)===0n;
const abs=a=>a[0]<0n?neg(a):a;
const sq=a=>mul(a,a);
const sum=xs=>xs.reduce(add,F(0));
const rng=n=>Array.from({length:n},(_,i)=>i);
const dot=(a,b)=>sum(a.map((x,i)=>mul(x,b[i])));
const arr=(n,f)=>rng(n).map(f);
const mat=(n,f)=>arr(n,i=>arr(n,j=>f(i,j)));
const tr=x=>sum(x.map((r,i)=>r[i]));
const tp=x=>arr(x[0].length,j=>x.map(r=>r[j]));
const mm=(a,b)=>{const c=tp(b);return a.map(r=>c.map(s=>dot(r,s)));};
const mp=(a,b,f=add)=>a.map((r,i)=>r.map((x,j)=>f(x,b[i][j])));
const sc=(a,c)=>a.map(r=>r.map(x=>mul(c,x)));
const eye=d=>mat(d,(i,j)=>F(Number(i===j)));
const sqtrace=a=>tr(mm(a,a));
const fro2=a=>sum(a.flat().map(sq));
const assert=(x,m)=>{if(!x)throw Error(m||"check failed");};
function inv(a) {
  const d=a.length,I=eye(d),x=a.map((r,i)=>[...r,...I[i]]);
  let det=F(1);
  for(let j=0;j<d;j++){
    const k=x.findIndex((r,i)=>i>=j&&r[j][0]!==0n);
    if(k<0)throw Error("singular");
    if(k!==j){[x[k],x[j]]=[x[j],x[k]];det=neg(det);}
    const t=x[j][j];det=mul(det,t);x[j]=x[j].map(v=>div(v,t));
    for(let i=0;i<d;i++)if(i!==j){const s=x[i][j];x[i]=x[i].map((v,u)=>sub(v,mul(s,x[j][u])));}
  }
  return [det,x.map(r=>r.slice(d))];
}

function analyze(law,axes) {
  const groups=new Map(), d=axes.length;
  for(const [point,w] of law.values()){
    const k=point.filter((_,j)=>!axes.includes(j)).join(",");
    if(!groups.has(k))groups.set(k,[]);
    groups.get(k).push([axes.map(i=>F(point[i])),w]);
  }
  const cells=[];
  for(const group of groups.values()){
    const total=sum(group.map(x=>x[1]));
    const mu=arr(d,j=>div(sum(group.map(([x,w])=>mul(x[j],w))),total));
    const centered=group.map(([v,w])=>[v.map((x,i)=>sub(x,mu[i])),w]);
    const C=mat(d,(i,j)=>sum(centered.map(([v,w])=>mul(w,mul(v[i],v[j])))));
    cells.push([total,C]);
  }
  const avg=mat(d,(i,j)=>sum(cells.map(([,a])=>a[i][j])));
  const [det,I]=inv(avg);
  return [sum(cells.map(([w,C])=>div(sqtrace(mm(I,C)),w))),det];
}

const signs=[-1,1], t3=[-1,0,1], f=a=>a===0?-2:1;
const powers=(a,n)=>Array(n).fill(a).reduce(mul,F(1));
const xs=[F(0)];
for(const s of signs)for(const d of [512,1024,2048,4096,8192,16384])xs.push(F(s,d));
const v=F(2,3), x=30, y=36, G=1+x*x+y*y;
assert(G===13**3);
const energySlope=F(288*x*y,169*G);
let support=null;
for(const t of xs){
  const law=new Map();
  for(const c of signs)for(const a of t3)for(const b of t3)
    for(const u of t3)for(const v of t3)for(const w of t3){
      const p=mul(F(1,486),add(F(1),mul(F(3*f(b)*(u-c*x*w),2),t)));
      const point=[2*f(a)+u,2*f(b)+v,w+c*(x*u+y*v),a,b,c], k=point.join(",");
      assert(!law.has(k));
      law.set(k,[point,p]);
    }
  const keys=[...law.keys()].sort().join(";");
  if(support===null)support=keys;
  assert(keys===support&&law.size===486);
  assert(eq(sum([...law.values()].map(a=>a[1])),F(1)));
  assert([...law.values()].every(([,w])=>cmp(w,F(1,972))>=0n));
  const axes=[[0,1,2],[0,1,2,3],[0,1,2,4],[0,1,2,3,4]];
  const stats=axes.map(k=>analyze(law,k));
  const [A,B,C,D]=stats;
  const defect=sub(add(B[0],C[0]),add(A[0],D[0]));
  const ratio=div(mul(B[1],C[1]),mul(A[1],D[1]));
  assert(cmp(abs(add(defect,mul(energySlope,t))),mul(F(64),sq(t)))<=0n);
  assert(cmp(abs(sub(sub(ratio,F(1)),mul(F(36,169),sq(t)))),mul(F(16),sq(sq(t))))<=0n);
  if(t[0]===0n) {
    assert(eq(defect,F(0))&&eq(ratio,F(1)));
    for(let j=0;j<axes.length;j++)assert(eq(stats[j][1],powers(mul(F(13),v),axes[j].length)));
  } else assert(mul(defect,t)[0]<0n&&cmp(ratio,F(1))>0n);
}
console.log("critical alphabet / laws / signed slopes / determinant ties:",486,xs.length,2*(xs.length-1),4);
