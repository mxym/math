#!/usr/bin/env node
"use strict";
const assert=(p,m)=>{if(!p)throw Error(m);};
const ix=n=>Array.from({length:n},(_,i)=>i);
const gcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return a<0?-a:a;};
const bgcd=(a,b)=>{while(b){[a,b]=[b,a%b];}return a<0n?-a:a;};
const lcm=(a,b)=>a/gcd(a,b)*b;
const blcm=(a,b)=>a/bgcd(a,b)*b;
const units=d=>ix(d).filter(a=>gcd(a,d)===1);
const F={};
function divide(a,b){
  const c=a.slice(),q=Array(Math.max(0,a.length-b.length+1)).fill(0n);
  for(let i=c.length-b.length;i>=0;i--){const v=c[i+b.length-1];q[i]=v;if(v)for(let j=0;j<b.length;j++)c[i+j]-=v*b[j];}
  return {q,r:c};
}
function phi(d){
  if(F[d])return F[d];
  let a=ix(d+1).map(i=>i===0?-1n:i===d?1n:0n);
  for(let n=1;n<d;n++)if(d%n===0){
    const {q,r}=divide(a,phi(n));assert(r.every(v=>!v),"exact cyclotomic division");a=q;
  }
  return F[d]=a;
}
function field(d,a){
  const p=phi(d),r=divide(a,p).r;
  return ix(p.length-1).map(i=>r[i]||0n);
}
const mono=(d,k)=>field(d,ix((k%d)+1).map(i=>i===k%d?1n:0n));
function mul(d,a,b){
  const out=Array(a.length+b.length-1).fill(0n);
  for(let i=0;i<a.length;i++)if(a[i])for(let j=0;j<b.length;j++)if(b[j])out[i+j]+=a[i]*b[j];
  return field(d,out);
}
function ppow(d,a,n){
  let r=mono(d,0);while(n){if(n&1)r=mul(d,r,a);n>>=1;if(n)a=mul(d,a,a);}return r;
}
function embed(d,h,a,u=1){
  assert(d%h===0,"field inclusion");
  const b=Array(d).fill(0n);
  for(let i=0;i<a.length;i++)b[i*(d/h)*u%d]+=a[i];
  return field(d,b);
}
function eq(a,b){return a.length===b.length&&a.every((v,i)=>v===b[i]);}
function rat(a,b=1n){
  assert(b!==0n,"nonzero rational denominator");
  const g=bgcd(a,b)*(b<0n?-1n:1n);
  return [a/g,b/g];
}
const rsub=(a,b)=>rat(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
const rmul=(a,b)=>rat(a[0]*b[0],a[1]*b[1]);
const rdiv=(a,b)=>rat(a[0]*b[1],a[1]*b[0]);
function express(d,h,el){
  const basis=ix(phi(h).length-1).map(j=>mono(d,j*(d/h)));
  const a=el.map((v,i)=>[...basis.map(c=>rat(c[i])),rat(v)]),n=basis.length;
  for(let j=0;j<n;j++){
    const p=a.findIndex((r,i)=>i>=j&&r[j][0]);assert(p>=0,"independent subfield basis");
    [a[j],a[p]]=[a[p],a[j]];
    const u=a[j][j];for(let t=j;t<=n;t++)a[j][t]=rdiv(a[j][t],u);
    for(let i=0;i<a.length;i++)if(i!==j&&a[i][j][0]){
      const x=a[i][j];for(let t=j;t<=n;t++)a[i][t]=rsub(a[i][t],rmul(x,a[j][t]));
    }
  }
  assert(a.slice(n).every(r=>r.every(x=>x[0]===0n)),"norm lies in subfield");
  const v=a.slice(0,n).map(r=>r[n]),hden=v.reduce((r,x)=>blcm(r,x[1]),1n),num=v.map(x=>x[0]*(hden/x[1]));
  assert(eq(embed(d,h,num),el.map(x=>x*hden)),"subfield coordinate replay");
  return {num,den:hden};
}
function norm(z,d,E){
  const h=gcd(z.d,d),loc=units(z.d).filter(u=>(u-1)%h===0);
  const all=units(E).filter(u=>(u-1)%d===0);
  assert(all.length%loc.length===0,"norm multiplicity integral");
  const k=all.length/loc.length;
  for(const u of loc)assert(all.filter(v=>v%z.d===u).length===k,"uniform restriction");
  const a=loc.reduce((r,u)=>mul(z.d,r,embed(z.d,z.d,z.num,u)),mono(z.d,0)),x=express(z.d,h,a);
  return {d,num:embed(d,h,x.num),den:x.den*z.den**BigInt(loc.length),e:z.e*k};
}
function sides(d,Z,power=1){
  let a=mono(d,0),A=1n,b=mono(d,0),B=1n;
  for(const z of Z){
    const e=z.e*power,S=ppow(d,embed(d,z.d,z.num),Math.abs(e));
    if(e>=0){a=mul(d,a,S);A*=z.den**BigInt(e);}
    else{b=mul(d,b,S);B*=z.den**BigInt(-e);}
  }
  return {a,A,b,B};
}
function equal(d,Z,power=1){
  const {a,A,b,B}=sides(d,Z,power);return a.every((v,i)=>v*B===b[i]*A);
}
function withPhase(q,s,Z){
  const E=Z.reduce((r,z)=>lcm(r,z.d),q),x=sides(E,Z),phase=mono(E,s*(E/q));
  return eq(mul(E,x.a,phase).map(v=>v*x.B),x.b.map(v=>v*x.A));
}
function local(q,coef,den=1,e=1){return{d:q,num:field(q,coef.map(BigInt)),den:BigInt(den),e};}
function mix(u,v,e=1){
  const d=lcm(u.d,v.d);
  return {d,num:mul(d,embed(d,u.d,u.num),embed(d,v.d,v.num)),den:u.den*v.den,e};
}
function isTorsion(Z){
  const E=Z.reduce((d,z)=>lcm(d,z.d),1),D=[...new Set(Z.map(z=>z.d))];
  const Nt=D.map(d=>Z.map(z=>norm(z,d,E)));
  return {d:E,checks:D.length,loc:Nt.every((z,i)=>equal(D[i],z,2*D[i]))};
}
let seed=0x3c1cb2d4;
function rnd(m){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)%m;}
function normChecks(){
  const x=local(3,[5,1],6),y=local(5,[5,0,1],6),z=local(7,[3,2,1],6);
  const exact=[mix(x,y),z,mix(x,z,-1),{...y,e:-1}];
  const torsion=[...exact,local(3,[0,1]),local(4,[0,1],1,-1)];
  const nontors=[{...x,e:1},local(3,[5,0,1],6,-1)];
  assert(isTorsion(exact).loc&&equal(105,exact),"overlapping equality");
  assert(isTorsion(torsion).loc&&withPhase(12,11,torsion),"mixed-field torsion cancellation");
  assert(equal(1,nontors.map(f=>norm(f,1,3)))&&!isTorsion(nontors).loc,"rational norm alone misses nontorsion");
  const lists=[exact,torsion,nontors];
  for(let i=0;i<55;i++){
    const ds=[[3,5],[4,9],[8,9],[7,10],[3,5,7],[6,10,15],[4,6,9]][rnd(7)];
    const zz=ds.map(d=>local(d,ix(d).map(j=>j===0?8*d:rnd(3)),8*d+7,1+rnd(3)));
    if(i%3===0)lists.push(zz.flatMap(a=>[a,{...a,e:-a.e}]).concat([local(ds[0],[0,1],1,-2)]));
    else lists.push(zz);
  }
  let localNorms=0,yes=0,no=0;
  for(const L of lists){
    const s=isTorsion(L),D=[...new Set(L.map(z=>z.d))];
    assert(s.loc===equal(s.d,L,2*s.d),"dense torsion agrees");
    for(const d of D)for(const z of L){
      const n=norm(z,d,s.d),r=units(s.d).filter(v=>(v-1)%d===0).reduce((a,u)=>mul(s.d,a,embed(s.d,z.d,z.num,u)),mono(s.d,0));
      const inE=ppow(s.d,embed(s.d,d,n.num),Math.abs(n.e/z.e));
      const a=n.den**BigInt(Math.abs(n.e/z.e)),b=z.den**BigInt(units(s.d).filter(u=>(u-1)%d===0).length);
      assert(eq(inE.map(v=>v*b),r.map(v=>v*a)),"global direct norm matches compressed norm");
      localNorms++;
    }
    if(s.loc)yes++;else no++;
  }
  return {localNorms,yes,no};
}
function rows(a,T){
  const M=a.map(v=>v.map(BigInt));let r=0;
  for(let j=0;j<T&&r<M.length;j++){
    const b=M.findIndex((v,i)=>i>=r&&v[j]!==0n);if(b<0)continue;
    [M[r],M[b]]=[M[b],M[r]];
    for(let i=r+1;i<M.length;i++)while(M[i][j]){
      const q=M[r][j]/M[i][j];if(q)for(let t=j;t<T;t++)M[r][t]-=q*M[i][t];[M[r],M[i]]=[M[i],M[r]];
    }
    if(M[r][j]<0n)for(let t=j;t<T;t++)M[r][t]=-M[r][t];r++;
  }
  return M.slice(0,r);
}
function has(H,v){
  const u=v.slice();
  for(const r of H){const j=r.findIndex(x=>x!==0n);if(u[j]%r[j])return false;const q=u[j]/r[j];for(let k=j;k<u.length;k++)u[k]-=q*r[k];}
  return u.every(x=>!x);
}
function phaseChecks(){
  const Q=(1n<<191n)-19n,coeff=[Q-3n,(Q-1n)/2n,Q-1n],H=[2,3,6];
  const bit=ix(8).map(i=>[i%3,i]);
  const start={x:[0,0,0],s:0n};
  function adv(a,j,i,b){
    if(!b)return a;
    return {x:a.x.map((x,k)=>(x+2**i*(j+1))%H[k]),s:a.s+(1n<<BigInt(i))*coeff[j]};
  }
  const f=({x,s})=>[...x.flatMap((z,j)=>ix(H[j]).map(y=>BigInt(+(z===y)))),1n,s];
  let selected=[start],all=[start],count=0;
  for(const [j,i] of bit){
    all=all.flatMap(x=>[adv(x,j,i,0),adv(x,j,i,1)]);
    const R=selected.flatMap(x=>[adv(x,j,i,0),adv(x,j,i,1)]);
    selected=[];let W=[];const T=f(start).length;
    for(const y of R){const A=rows([...W,f(y)],T);if(A.length>W.length){selected.push(y);W=A;}}
    for(const y of R)if(!has(W,f(y))){selected.push(y);W=rows([...W,f(y)],T);}
    for(const y of all){assert(has(W,f(y)),"raw phase feature span");count++;}
  }
  // A rational circular separation fixture with exponents and order in binary.
  const M=blcm(42n,Q),b=(1n<<226n)+19n,den=1n<<451n;
  const turn=M/42n,approx=(turn*den)/M;
  const q=-(b*turn)%M,dist=a=>{a=((a%(M*den))+(M*den))%(M*den);return a>M*den-a?M*den-a:a;};
  assert(2n*dist(b*approx*M+q*den)<den,"large exponent phase exact-zero sector");
  assert(2n*dist(b*approx*M+(q+1n)*den)>den,"large exponent nearest nonzero phase sector");
  return {count,kept:selected.length,phaseBits:M.toString(2).length};
}
function main(){
  const out={...normChecks(),...phaseChecks()};
  console.log("PASS compact cyclotomic norm, torsion, and phase checks:",JSON.stringify(out));return out;
}
main();
