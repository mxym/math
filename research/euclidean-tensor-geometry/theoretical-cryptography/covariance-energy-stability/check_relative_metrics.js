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

let state=39173;
const draw=m=>((state=(Math.imul(state,1664525)+1013904223)|0)>>>0)%m;
const I=eye(3);
let panels=0, small=0;
for(const b of [1,2,8,32,1024,10**9])
  for(const l of [F(0),F(1,10),F(1,50),F(2)])
    for(let rep=0;rep<18;rep++){
      const u=[F(1),F(draw(19)-9,3),F(0)];
      const v=[neg(u[1]),u[0],F(draw(19)-9,3)].map((x,i)=>add(x,mul(l,u[i])));
      const M=mat(3,(i,j)=>mul(F(b),mul(u[i],u[j])));
      const N=mat(3,(i,j)=>mul(F(b+1),mul(v[i],v[j])));
      const MA=mp(I,M),NB=mp(I,N),JN=mp(MA,N);
      const [dA,A]=inv(MA),[dB,B]=inv(NB),[dR,R]=inv(JN);
      const P=mp(I,A,sub), Q=mp(I,B,sub), pq=mm(P,Q), factor=mp(I,pq,sub);
      assert(fro2(mp(mm(mm(MA,factor),NB),JN,sub))[0]===0n);
      const ratio=div(dR,mul(dA,dB));
      assert(eq(inv(factor)[0],ratio));
      const eps2=tr(pq);
      assert(cmp(ratio,F(1))<=0n&&cmp(sub(F(1),ratio),eps2)<=0n);
      if(cmp(eps2,F(1,4))<=0n){
        const H=mp(mp(I,P,sub),Q,sub), U=mp(A,R,sub);
        assert(cmp(fro2(mp(R,H,sub)),mul(F(36),eps2))<=0n);
        assert(cmp(tr(mm(M,mm(U,U))),mul(F(16),eps2))<=0n);
        assert(cmp(sqtrace(mm(M,U)),mul(F(16),sq(eps2)))<=0n);
        const X=mat(3,(i,j)=>F((i+j)%3-1)), n=S=>sqtrace(mm(S,X));
        const lhs=sub(add(n(I),n(H)),add(n(A),n(B)));
        const rhs=mul(F(2),tr(mm(mm(P,X),mm(Q,X))));
        assert(eq(lhs,rhs));
        small++;
      }
      panels++;
    }

const sl=(A,xs,ys)=>xs.map(i=>ys.map(j=>A[i][j]));
function qform(G){
  const base=[0,1],free=[2,3,4], C=sl(G,free,base);
  return mp(sl(G,free,free),mm(mm(C,inv(sl(G,base,base))[1]),tp(C)),sub);
}
const gr=(rows,w)=>mat(5,(i,j)=>sum(rows.map((x,k)=>mul(w[k],mul(x[i],x[j])))));
function checkpsd(A){
  for(let i=0;i<3;i++){
    assert(A[i][i][0]>=0n);
    for(let j=i+1;j<3;j++)assert(cmp(mul(A[i][i],A[j][j]),sq(A[i][j]))>=0n);
  }
  const [a,b,c]=A;
  const d=sum([mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),
               neg(mul(a[1],sub(mul(b[0],c[2]),mul(b[2],c[0])))),
               mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0])))]);
  assert(d[0]>=0n);
}
let qpanels=0;
for(let k=0;k<150;k++){
  const scale=[F(1),F(10**6),F(1,10),F(40),F(10**4)];
  const rows=arr(5,i=>scale.map((x,j)=>i===j?x:F(0)));
  for(let j=0;j<4;j++)rows.push(scale.map(x=>mul(x,F(draw(11)-5))));
  const w=rows.map(()=>F(1+draw(6),30)), e=F(1,3+draw(97));
  const w2=w.map(x=>mul(x,add(F(1),mul(e,F(draw(3)-1)))));
  const a=qform(gr(rows,w)), b=qform(gr(rows,w2));
  checkpsd(mp(b,sc(a,sub(F(1),e)),sub));
  checkpsd(mp(sc(a,add(F(1),e)),b,sub));
  qpanels++;
}
console.log("factor/inverse panels / small overlaps / relative quotient panels:",panels,small,qpanels);
