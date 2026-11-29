#!/usr/bin/env node
"use strict";
// Exact integer/rational checks on generated small Gram forms.
const assert=(x,msg)=>{if(!x)throw Error(msg)};
const ids=n=>Array.from({length:n},(_,i)=>i);
const arr=(n,m,f)=>ids(n).map(i=>ids(m).map(j=>f(i,j)));
const norm=x=>x<0n?-x:x;
const eq=(A,B)=>A.every((r,i)=>r.every((v,j)=>v===B[i][j]));
const mul=(A,B)=>arr(A.length,B[0].length,(i,j)=>A[i].reduce((s,a,k)=>s+a*B[k][j],0n));
const tr=A=>arr(A[0].length,A.length,(i,j)=>A[j][i]);
const delta=(M,K)=>M.map((r,i)=>r.map((v,j)=>v-K[i][j]));
const plus=(M,K)=>M.map((r,i)=>r.map((v,j)=>v+K[i][j]));
const diag=(v)=>arr(v.length,v.length,(i,j)=>i===j?v[i]:0n);
function det(M){
  if(!M.length)return 1n;
  const n=M.length,A=M.map(r=>r.slice());let prev=1n,sgn=1n;
  for(let k=0;k<n-1;k++){
    let j=k;
    while(j<n&&!A[j][k])j++;
    if(j===n)return 0n;
    if(j!==k){[A[j],A[k]]=[A[k],A[j]];sgn=-sgn}
    const pivot=A[k][k];
    for(let i=k+1;i<n;i++)for(let l=k+1;l<n;l++){
      const v=A[i][l]*pivot-A[i][k]*A[k][l];
      assert(v%prev===0n,"Bareiss exact division");A[i][l]=v/prev;
    }
    for(let i=k+1;i<n;i++)A[i][k]=0n;
    prev=pivot;
  }
  return sgn*A[n-1][n-1];
}
const pd=A=>ids(A.length).every(i=>det(A.slice(0,i+1).map(r=>r.slice(0,i+1)))>0n);
const sm=(A,z)=>A.map(r=>r.map(v=>z*v));
const scale=1n<<18n;
function minLower(Q){
  let low=0n,high=scale*BigInt(Q.length)*Q.flat().map(norm).reduce((a,b)=>a>b?a:b);
  const B=sm(Q,scale);
  while(high-low>1n){
    const m=(high+low)/2n;
    if(pd(delta(B,diag(Q.map(()=>m)))))low=m;else high=m;
  }
  assert(low>=9n,"use a finer numerical bracket");
  assert(10n*low>=9n*high,"relative eigen lower certificate");
  return low;
}
function graph(Q,q,l){
  const n=Q.length, L=ids(n).filter(i=>scale*Q[i][i]<12n*l), H=ids(n).filter(i=>!L.includes(i));
  const A=L.map(i=>L.map(j=>Q[i][j]));
  const d=det(A);assert(d>0n,"low-block determinant");
  const F=arr(L.length,H.length,(i,j)=>det(A.map((row,k)=>row.map((v,t)=>t===i?Q[L[k]][H[j]]:v))));
  const edges=[];
  if(L.length&&H.length){
    const AF=mul(A,F);
    assert(eq(AF,arr(L.length,H.length,(i,j)=>d*Q[L[i]][H[j]])),"Cramer numerators");
  }
  for(let i=0;i<L.length;i++){
    for(let j=0;j<i;j++)if(A[i][j])edges.push([L[i],L[j]]);
    for(let j=0;j<H.length;j++)if(F[i][j]%(q*d))edges.push([L[i],H[j]]);
  }
  for(let i=0;i<H.length;i++)for(let j=0;j<i;j++){
    const Sn=F.reduce((s,r,k)=>s-Q[H[i]][L[k]]*r[j],d*Q[H[i]][H[j]]);
    if(Sn)edges.push([H[i],H[j]]);
  }
  return {edges,L,H};
}
const maskDiag=(n,cut)=>diag(ids(n).map(i=>BigInt((cut>>i)&1)));
const orth=(Q,P)=>{const M=mul(Q,P);return eq(M,tr(M))};
const aligned=(Q,P,D,q)=>eq(mul(P,P),P)&&orth(Q,P)&&delta(P,D).every(r=>r.every(v=>v%q===0n));

// Rational, basis-free implementation of the short-span certificate.
function gcd(x,y){x=norm(x);y=norm(y);while(y)[x,y]=[y,x%y];return x;}
function r(n,d=1n){assert(d!==0n,"rational denominator");if(d<0n){n=-n;d=-d}const g=gcd(n,d);return [n/g,d/g];}
const z=r(0n),one=r(1n), nz=a=>a[0]!==0n;
const ra=(a,b)=>r(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const rs=(a,b)=>r(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);
const rp=(a,b)=>r(a[0]*b[0],a[1]*b[1]);
const rd=(a,b)=>r(a[0]*b[1],a[1]*b[0]);
const rM=A=>A.map(row=>row.map(v=>r(v)));
const rpM=(A,B)=>arr(A.length,B[0].length,(i,j)=>A[i].reduce((u,a,k)=>ra(u,rp(a,B[k][j])),z));
const rsM=(A,B)=>A.map((row,i)=>row.map((v,j)=>rs(v,B[i][j])));
const raM=(A,B)=>A.map((row,i)=>row.map((v,j)=>ra(v,B[i][j])));
const same=(A,B)=>A.every((row,i)=>row.every((v,j)=>!nz(rs(v,B[i][j]))));
const eyeR=n=>arr(n,n,(i,j)=>i===j?one:z);
function inv(A){
  const n=A.length, I=eyeR(n), M=A.map((row,i)=>[...row,...I[i]]);
  for(let i=0;i<n;i++){
    let k=i;while(!nz(M[k][i]))k++;
    [M[k],M[i]]=[M[i],M[k]];
    const v=M[i][i];M[i]=M[i].map(a=>rd(a,v));
    for(let j=0;j<n;j++)if(j!==i){
      const u=M[j][i];if(nz(u))M[j]=M[j].map((a,k)=>rs(a,rp(u,M[i][k])));
    }
  }
  return M.map(row=>row.slice(n));
}
function shortBasis(Q,c,l){
  const n=Q.length,B=[],v=ids(n).map(()=>0n), b=Number(c);
  assert(2n*c*(l+1n)<=(2n*c+1n)*l,"bracket for short span");
  const max=Number(BigInt(Math.floor(Math.sqrt(b))));
  function find(j,s){
    if(B.length===n)return;
    if(j===n){
      if(!s)return;
      const e=v.reduce((t,a,i)=>t+a*Q[i].reduce((u,k,h)=>u+k*v[h],0n),0n);
      if(scale*e>c*(l+1n))return;
      const C=[...B,v], D=tableGram(C);
      if(det(D)>0n)B.push(v.slice());
      return;
    }
    for(let x=-max;x<=max;x++)if(s+x*x<=b){v[j]=BigInt(x);find(j+1,s+x*x)}
  }
  find(0,0);
  return B;
}
const tableGram=B=>B.map(v=>B.map(w=>v.reduce((s,a,i)=>s+a*w[i],0n)));
function shortGraph(Q,q,b,l,counts){
  assert(q*q>b&&pd(delta(diag(Q.map(()=>b*q*q*l)),sm(Q,scale))),"certified short-span promise");
  const n=Q.length,R=rM(Q), I=eyeR(n), basis=shortBasis(Q,b,l);
  const U=basis.length?rM(tr(basis)):null;
  function proj(M){
    if(!U)return arr(n,n,()=>z);
    const L=rpM(tr(U),M);
    return rpM(rpM(U,inv(rpM(L,U))),L);
  }
  const E=proj(I),P=proj(R), V=rsM(I,E), A=rpM(rpM(E,R),E);
  const B=rpM(P,V), S=rpM(rpM(V,rsM(R,rpM(R,P))),V), J=rsM(I,P);
  const modok=x=>x[0]%(q*x[1])===0n;
  const edges=[];
  for(let i=0;i<n;i++)for(let j=0;j<i;j++)
    if(nz(E[i][j])||nz(A[i][j])||nz(S[i][j])||!modok(B[i][j])||!modok(B[j][i]))edges.push([i,j]);
  function checkCut(m){
    const D=rM(maskDiag(n,m)),opp=(i,j)=>((m>>i)^(m>>j))&1;
    const candidate=raM(rpM(rpM(P,D),P),rpM(rpM(J,D),J)), diff=rsM(candidate,D);
    const orth=rpM(R,candidate);
    const direct=same(rpM(E,D),rpM(D,E))&&same(orth,tr(orth))&&diff.every(row=>row.every(modok));
    if(direct)assert(same(rpM(candidate,candidate),candidate),"direct short-span idempotence");
    const pred=edges.every(([i,j])=>!opp(i,j));assert(pred===direct,"short-span graph vs direct Q-projection");
    counts.shortCuts++;
    return pred;
  }
  counts.shortGrams++;
  return {checkCut,basis};
}

function fallbackGraph(Q,q,l,c){
  const n=Q.length, lim=Q.map((row,i)=>row[i]).reduce((a,b)=>a>b?a:b);
  const normMax=Number(scale*lim/l), bound=Math.floor(Math.sqrt(normMax));
  const v=ids(n).map(()=>0n), list=[];
  const ip=(v,w)=>v.reduce((s,a,i)=>s+a*Q[i].reduce((t,b,j)=>t+b*w[j],0n),0n);
  function gather(j,s){
    if(j===n){if(s&&ip(v,v)<=lim)list.push(v.slice());return}
    for(let x=-bound;x<=bound;x++)if(s+x*x<=normMax){v[j]=BigInt(x);gather(j+1,s+x*x)}
  }
  gather(0,0);
  const kept=list.filter(v=>!list.some(x=>{const y=v.map((u,j)=>u-x[j]);return y.some(u=>u!==0n)&&ip(x,y)>=0n;}));
  const parent=ids(kept.length), root=j=>{while(parent[j]!==j)j=parent[j];return j};
  for(let i=0;i<kept.length;i++)for(let j=0;j<i;j++)if(ip(kept[i],kept[j])!==0n)parent[root(i)]=root(j);
  const by=new Map();
  for(let i=0;i<kept.length;i++){
    let s=0;for(let j=0;j<n;j++)if(kept[i][j]%q)s|=1<<j;
    const k=root(i);by.set(k,(by.get(k)||0)|s);
  }
  c.fallbackVectors+=list.length;
  return d=>[...by.values()].every(s=>!(s&d)||!(s&~d));
}

function checkBeyond(q,b,c){
  // Off-axis short span, skew term q(1,2) and a large remaining eigenvalue.
  const v=[1n,2n],w=10n*q*q;
  const A=arr(2,2,(i,j)=>(i===j?5n*w:0n)+(1n-w)*v[i]*v[j]);
  const B=v.map(x=>5n*q*x);
  const Q=[...A.map((row,i)=>[...row,B[i]]),[...B,5n*(1n+10n*q*q)]];
  const P=[[1n,0n,q],[0n,1n,2n*q],[0n,0n,0n]];
  assert(aligned(Q,P,maskDiag(3,3),q),"beyond-second target span");
  const l=minLower(Q), S=shortGraph(Q,q,b,l,c);
  assert(S.basis.length===1&&norm(S.basis[0][1])===2n&&S.checkCut(3),"noncoordinate short-span success");
}

function trial(Q,q,c){
  const n=Q.length, d=minLower(Q);
  if(!pd(delta(diag(Q.map(()=>8n*q*q*d)),sm(Q,scale)))){c.skipped++;return;}
  const G=graph(Q,q,d), SG=q>=4n?shortGraph(Q,q,9n,d,c):null;
  const all=(1<<n)-1;
  for(let cut=1;cut<all;cut+=2){
    const p=maskDiag(n,cut), D=maskDiag(n,cut);
    const opposite=(i,j)=>((cut>>i)^(cut>>j))&1;
    let accepted=0, isNontrivial=false;
    function find(used,changed){
      if(used===all){
        c.matchings++;
        if(orth(Q,p)){
          assert(aligned(Q,p,D,q),"checked signed matching projector");
          accepted++;
          if(changed)isNontrivial=true;
        }
        return;
      }
      let i=0;while(used&(1<<i))i++;
      find(used|(1<<i),changed);
      for(let j=i+1;j<n;j++)if(!(used&(1<<j))&&opposite(i,j)){
        for(const [u,v] of [[i,j],[j,i]])for(const e of [-q,q]){
          p[u][v]=e;find(used|(1<<i)|(1<<j),true);p[u][v]=0n;
        }
      }
    }
    find(0,false);
    assert(accepted<=1,"uniqueness");
    assert((accepted>0)===G.edges.every(([i,j])=>!opposite(i,j)),"graph vs complete matching search");
    if(SG)assert(SG.checkCut(cut)===(accepted>0),"two algorithms and exhaustive cut agree");
    if(isNontrivial)c.oblique++;
    c.cuts++;
  }
  c.grams++;
}
function arithmetic(q,n,c){
  const D=maskDiag(n,1);
  const P=arr(n,n,()=>0n);
  function put(k){
    if(k===n*n){
      if(!eq(mul(P,P),P))return;
      c.idempotents++;
      const U=delta(P,tr(P)), J=delta(plus(P,tr(P)),diag(ids(n).map(()=>1n)));
      const gap=plus(diag(ids(n).map(()=>2n*q*q)),mul(U,U));
      if(!pd(gap))return;
      c.band++;
      const supp=ids(n).map(()=>0);
      for(let i=0;i<n;i++){
        assert(P[i][i]===D[i][i],"diagonals in first spectral band");
        for(let j=0;j<n;j++)if(i!==j&&P[i][j]){
          assert(norm(P[i][j])===q&&!P[j][i]&&D[i][i]!==D[j][j],"shear pattern");
          supp[i]++;supp[j]++;
        }
      }
      assert(supp.every(x=>x<=1),"disjoint shears");
      assert(eq(plus(mul(J,J),mul(U,U)),diag(ids(n).map(()=>1n))),"arithmetic square identity");
      return;
    }
    const i=Math.floor(k/n),j=k%n;
    for(const v of [-q,0n,q]){P[i][j]=D[i][j]+v;put(k+1);}
  }
  put(0);
}
function boundaries(q,c){
  const P=[[1n,q],[0n,0n]],Q=[[1n,q],[q,1n+2n*q*q]];
  assert(aligned(Q,P,maskDiag(2,1),q),"first-boundary projector");
  const M=delta(Q,diag([1n+q*q,1n+q*q]));
  assert(eq(mul(M,M),diag([q*q*(1n+q*q),q*q*(1n+q*q)])),"first-boundary exact spectrum");
  assert(!graph(Q,q,minLower(Q)).edges.length,"first-band graph splits despite oblique metric");
  // Twice the rational Gram matrix in (7).
  const a=1n+4n*q*q, b=1n-4n*q*q;
  const Q2=[[a,b,2n*q],[b,a,2n*q],[2n*q,2n*q,2n*a]];
  const P2=[[1n,0n,q],[0n,1n,q],[0n,0n,0n]];
  assert(aligned(Q2,P2,maskDiag(3,3),q),"second-boundary projector");
  const U=delta(P2,tr(P2));assert(det(plus(diag([2n*q*q,2n*q*q,2n*q*q]),mul(U,U)))===0n,"second-boundary angle");
  const l=minLower(Q2), G=graph(Q2,q,l);
  assert(G.L.length===0&&G.edges.some(([i,j])=>i===2||j===2),"strict-band algorithm endpoint failure");
  if(q>=4n){const S=shortGraph(Q2,q,9n,l,c);assert(S.basis.length===1&&S.basis[0][0]===S.basis[0][1]&&S.checkCut(3),"short-span graph handles second endpoint");}
  else {assert(fallbackGraph(Q2,q,l,c)(3),"small-modulus orthogonal decomposition");
    const Q3=[[2n,1n],[1n,2n]];assert(!fallbackGraph(Q3,q,minLower(Q3),c)(1),"indecomposable negative control");}
  // On the plane (1,1,0),(0,0,1), the coordinate matrix of Q2 is nonorthonormal.
  const C2=[[2n,2n*q],[4n*q,2n*a]], m=2n*(1n+2n*q*q);
  const V=delta(C2,diag([m,m])), w=8n*q*q*(1n+2n*q*q);
  assert(eq(mul(V,V),diag([w,w])),"second-boundary exact spectrum");
  c.boundaries++;
}
let state=812175112;
const random=n=>{state^=state<<13;state^=state>>>17;state^=state<<5;return(state>>>0)%n};
function main(){
  const c={idempotents:0,band:0,boundaries:0,grams:0,cuts:0,matchings:0,oblique:0,shortCuts:0,shortGrams:0,fallbackVectors:0,skipped:0};
  for(let q=2n;q<=9n;q++){
    boundaries(q,c);
    arithmetic(q,2,c);
    if(q<=5n)arithmetic(q,3,c);
    for(let rep=0;rep<22;rep++){
      const low=1+random(3), high=1+random(3);
      const A=diag(ids(low).map(()=>100n)), V=diag(ids(high).map(()=>0n));
      const G=arr(low,high,()=>0n);
      for(let j=0;j<high;j++){
        const a=rep%5===0?0n:(rep%5===1?q:2n*q);
        if(j<low)G[j][j]=(random(2)?a:-a);
        V[j][j]=400n+A[0][0]*G.reduce((s,r)=>s+r[j]*r[j],0n);
      }
      for(let i=0;i<low;i++)for(let j=0;j<i;j++)A[i][j]=A[j][i]=BigInt(random(3)-1);
      for(let i=0;i<high;i++)for(let j=0;j<i;j++)V[i][j]=V[j][i]=BigInt(random(5)-2);
      const B=sm(mul(A,G),2n), C=plus(V,mul(tr(G),mul(A,G))), U=sm(A,4n);
      const Q=[...U.map((r,i)=>[...r,...B[i]]),...tr(B).map((r,i)=>[...r,...C[i]])];
      trial(Q,q,c);
    }
  }
  checkBeyond(5n,22n,c);checkBeyond(9n,22n,c);
  assert(c.oblique>0&&c.grams>=100,"nontrivial generation coverage");
  console.log("PASS centered Gaussian modular shear thresholds and graph:",JSON.stringify(c));
  return c;
}
main();
