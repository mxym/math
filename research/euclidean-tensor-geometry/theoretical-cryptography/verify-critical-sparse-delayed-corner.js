#!/usr/bin/env node
"use strict";
// Finite algebra checks only. The asymptotic recurrence is proved in the note.
const need=(x,s)=>{if(!x)throw Error(s)};
const ids=n=>Array.from({length:n},(_,i)=>i);
const md=(x,q)=>((x%q)+q)%q;
function ring(p,e,equal){
  const N=p**e,L=ids(N), ds=(x)=>ids(e).map(i=>Math.floor(x/p**i)%p);
  function plus(x,y){
    if(!equal)return(x+y)%N;
    const a=ds(x),b=ds(y);return a.reduce((s,u,i)=>s+((u+b[i])%p)*p**i,0);
  }
  function minus(x){
    if(!equal)return md(-x,N);
    return ds(x).reduce((s,u,i)=>s+md(-u,p)*p**i,0);
  }
  function times(x,y){
    if(!equal)return(x*y)%N;
    const a=ds(x),b=ds(y), r=ids(e).map(()=>0);
    for(let i=0;i<e;i++)for(let j=0;i+j<e;j++)r[i+j]=(r[i+j]+a[i]*b[j])%p;
    return r.reduce((s,u,i)=>s+u*p**i,0);
  }
  const A=L.map(x=>L.map(y=>plus(x,y))), M=L.map(x=>L.map(y=>times(x,y))), Z=L.map(minus);
  return {p,e,N,L,add:(x,y)=>A[x][y],sub:(x,y)=>A[x][Z[y]],mul:(x,y)=>M[x][y],neg:x=>Z[x],
          inv:x=>L.find(y=>M[x][y]===1)};
}
function law(R,varyB,X1,totals){
  const {p,e,N,L,mul,add,sub,neg,inv}=R, pi=p, pi2=p*p;
  const P=1+p, C=1+2*p, pinv=inv(P), D0=1+p, B0=1;
  const law=new Map();
  const fiber=L.filter(x=>x%p===1), corner=N/p**2, side=N/p;
  const values=L.filter(x=>x%p===0);
  const target=corner*side**3;
  let count=0;
  for(const v of fiber){
    const B=varyB?v:B0, D=varyB?D0:v;
    const ct=mul(C,pinv), bt=mul(pinv,B), wx=mul(pinv,X1);
    need(inv(wx)!==undefined,"joint top-column map has unit determinant");
    for(const X2 of L)for(const Y1 of L)for(const Y2 of L){
      const pX1=mul(pi,X1),pX2=mul(pi,X2),pY1=mul(pi,Y1),pY2=mul(pi,Y2);
      // Direct full 3x3 pivot elimination.
      const M=[[P,B,pX1],[C,D,pX2],[pY1,pY2,0]];
      const J=[2,1];
      const out=J.flatMap(i=>J.map(j=>sub(M[i][j],mul(mul(M[i][0],pinv),M[0][j]))));
      const pred=[neg(mul(pi2,mul(Y1,wx))),mul(pi,sub(Y2,mul(Y1,bt))),
                  mul(pi,sub(X2,mul(ct,X1))),sub(D,mul(ct,B))];
      need(out.every((x,i)=>x===pred[i]),"marked Schur expression");
      need(out[0]%pi2===0&&out.slice(1).every(x=>x%pi===0),"block ideal eligibility");
      const key=out.reduce((s,x)=>N*s+x,0);
      law.set(key,(law.get(key)||0)+1);count++;
    }
  }
  need(law.size===target&&[...law.values()].every(x=>x*target===count),"exact independent Haar delayed block law");
  need(values.length===side,"side ideal size");
  totals.lawTables++;totals.liftTrials+=count;
}
function rank(A,p,w){
  A=A.map(r=>r.slice());let r=0;
  for(let col=0;col<w&&r<A.length;col++){
    let j=r;while(j<A.length&&!A[j][col])j++;
    if(j===A.length)continue;
    [A[j],A[r]]=[A[r],A[j]];
    const scale=ids(p).find(t=>t*A[r][col]%p===1);
    for(let k=col;k<w;k++)A[r][k]=A[r][k]*scale%p;
    for(let k=r+1;k<A.length;k++){
      const f=A[k][col];for(let l=col;l<w;l++)A[k][l]=md(A[k][l]-f*A[r][l],p);
    }
    r++;
  }
  return r;
}
function matrixList(m,n,p){
  return ids(p**(m*n)).map(s=>ids(m).map(i=>ids(n).map(j=>Math.floor(s/p**(i*n+j))%p)));
}
function rankIdentity(p,r,c,a,b,T){
  const Bs=matrixList(r,b,p),Cs=matrixList(a,c,p),Ds=matrixList(a,b,p), rankD=new Map();
  for(const B of Bs)for(const C of Cs){
    const j1=rank(B,p,b),j2=rank(C,p,c), la=a-j2, rb=b-j1, z=la*8+rb;
    const counts=ids(r+a+c+b+1).map(()=>0);
    for(const D of Ds){
      const M=[...B.map(row=>[...ids(c).map(()=>0),...row]),...C.map((row,i)=>[...row,...D[i]])];
      counts[rank(M,p,c+b)]++;T.maskedRanks++;
    }
    if(!rankD.has(z)){
      const R=matrixList(la,rb,p),V=Array(Math.min(la,rb)+1).fill(0);
      for(const X of R)V[rank(X,p,rb)]++;
      rankD.set(z,V);
    }
    const V=rankD.get(z), denominator=p**(la*rb);
    for(let i=0;i<counts.length;i++)need(counts[i]*denominator===(V[i-j1-j2]||0)*Ds.length,"masked rank transition");
  }
}
function isolateMoments(n,m,T){
  const D=4,P=1, base=1<<n*m, H=ids(n+1).map(()=>ids(m+1).map(()=>0));
  const fall=(n,k)=>ids(k).reduce((p,i)=>p*(n-i),1);
  for(let M=0;M<base;M++){
    let rr=0,cc=0,k=0;
    for(let i=0;i<n;i++){let hit=0;for(let j=0;j<m;j++)hit+=(M>>(i*m+j))&1;k+=hit;rr+=hit===0;}
    for(let j=0;j<m;j++){let hit=0;for(let i=0;i<n;i++)hit+=(M>>(i*m+j))&1;cc+=hit===0;}
    const weight=P**k*(D-P)**(n*m-k);
    for(let i=0;i<=rr;i++)for(let j=0;j<=cc;j++)H[i][j]+=fall(rr,i)*fall(cc,j)*weight;
  }
  for(let i=0;i<=n;i++)for(let j=0;j<=m;j++){
    const fix=i*m+j*n-i*j;
    need(H[i][j]===fall(n,i)*fall(m,j)*(D-P)**fix*D**(n*m-fix),"isolate joint factorial moment");
    T.isolateMoments++;
  }
}
function smallMatch(p,k,N,AG,T){
  const [D,a,G,g]=AG;
  // Exact pair distribution in one row for deterministic nonzero coefficients.
  const r=Array(p).fill(0);r[0]=1;
  let weights=r;
  for(let j=0;j<k;j++){
    const nonzero=1+j%(p-1),next=ids(p).map(()=>0);
    for(let w=0;w<p;w++){
      next[w]+=weights[w]*(D-a);next[(w+nonzero)%p]+=weights[w]*a;
    }
    weights=next;
  }
  const xw=ids(p).map(i=>(i===0?p*(G-g):0)+g);
  const den=D**k*p*G;
  const matched=weights.reduce((s,w,h)=>s+w*xw[h],0);
  need(matched===(G-g)*p*weights[0]+g*D**k,"row match mixture");
  const nonzero=matched-weights[0]*xw[0];
  need(nonzero*D<=den*g*k*a,"marked nonzero-match bound");
  // Marked-row upper bound with one allowed mismatch (exact comparison).
  const miss=den-matched;
  const valid=matched**N+(N*miss*matched**(N-1));
  const zeroOnly=(weights[0]*xw[0])**N+N*miss*(weights[0]*xw[0])**(N-1);
  const marked=N*nonzero*(matched**(N-1)+(N-1)*miss*matched**(N-2));
  need(valid-zeroOnly<=marked&&valid>=zeroOnly,"one nonzero match union");
  T.matchCases++;
}

function coreRankMoments(p,n,m,T){
  const hist=Array(Math.min(n,m)+1).fill(0);
  for(const M of matrixList(n,m,p))hist[rank(M,p,m)]++;
  const injection=(d,k)=>k>d?0:ids(k).reduce((s,j)=>s*(p**d-p**j),1);
  for(let h=0;h<hist.length;h++){
    need(hist[h]*injection(h,h)===injection(n,h)*injection(m,h),"dense finite rank formula");
    T.coreCounts++;
  }
  for(let k=0;k<=m;k++){
    const sum=hist.reduce((s,w,h)=>s+w*injection(m-h,k),0);
    need(sum===injection(m,k)*p**(n*(m-k)),"finite independent-kernel-tuple moment");
    T.coreMoments++;
  }
}
function bonferroni(T){
  const n=3,m=3,H=[0,0,0,0];let answer=0;
  for(let k=0;k<1<<n*m;k++){
    const M=ids(n).map(i=>ids(m).map(j=>(k>>(i*m+j))&1));
    if(M.some(row=>row.every(x=>!x)))continue;
    const c=ids(m).filter(j=>M.every(row=>!row[j])).length;
    const w=3**(n*m-M.flat().reduce((s,b)=>s+b,0));
    const regular=ids(1<<m).filter(x=>ids(m).filter(j=>(x>>j)&1).length>=2&&
      M.every(row=>row.reduce((s,b,j)=>s^(((x>>j)&1)*b),0)===0)).length;
    if(!c)answer+=w*regular;
    const choose=(c,j)=>j>c?0:ids(j).reduce((s,t)=>s*(c-t)/(t+1),1);
    for(let j=0;j<=m;j++)H[j]+=choose(c,j)*w*regular;
  }
  let s=0;
  for(let j=0;j<=m;j++){
    s+=(-1)**j*H[j];need(j%2?s<=answer:s>=answer,"weighted Bonferroni");
    T.bonferroni++;
  }
  need(s===answer,"full weighted exclusion");
}

function main(){
  const t={lawTables:0,liftTrials:0,maskedRanks:0,isolateMoments:0,matchCases:0,coreCounts:0,coreMoments:0,bonferroni:0};
  for(const [p,e] of [[2,3],[2,4],[3,3]])for(const ch of [false,true]){
    const R=ring(p,e,ch);
    for(const v of [false,true])law(R,v,1+p,t);
  }
  for(let r=0;r<=2;r++)for(let c=0;c<=2;c++)for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)
    rankIdentity(2,r,c,a,b,t);
  for(let r=0;r<=1;r++)for(let c=0;c<=1;c++)for(let a=0;a<=2;a++)for(let b=0;b<=2;b++)
    rankIdentity(3,r,c,a,b,t);
  for(let n=1;n<=3;n++)for(let m=1;m<=4;m++)isolateMoments(n,m,t);
  for(const p of [2,3,5])for(const k of [0,1,2,3,4])for(const n of [2,3])for(const g of [0,1,2]){
    // Bounds verified in the exact-integer range of Number for these cases.
    smallMatch(p,k,n,[3,1,5,g],t);
  }
  for(const p of [2,3])for(let n=1;n<=3;n++)for(let m=1;m<=3;m++)coreRankMoments(p,n,m,t);
  bonferroni(t);
  console.log("PASS delayed local-ring sparse corner checks:",JSON.stringify(t));
  return t;
}
main();
