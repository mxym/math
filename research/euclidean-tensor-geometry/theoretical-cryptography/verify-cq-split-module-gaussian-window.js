#!/usr/bin/env node
"use strict";
function main() {
  const check=(x,s)=>{if(!x)throw Error(s??"exact check failed");};
  const abs=a=>a<0n?-a:a;
  function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
  function f(p,q=1n){p=BigInt(p);q=BigInt(q);check(q!==0n);if(q<0n)[p,q]=[-p,-q];const g=gcd(p,q);return [p/g,q/g];}
  const a=(x,y)=>f(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
  const n=x=>[-x[0],x[1]];
  const s=(x,y)=>a(x,n(y));
  const m=(x,y)=>f(x[0]*y[0],x[1]*y[1]);
  const d=(x,y)=>f(x[0]*y[1],x[1]*y[0]);
  const e=(x,y)=>x[0]===y[0]&&x[1]===y[1];
  const gt=(x,y)=>x[0]*y[1]>x[1]*y[0];
  const sum=L=>L.reduce(a,f(0));
  const prod=L=>L.reduce(m,f(1));
  const range=k=>Array.from({length:k},(_,i)=>i);
  const tuples=(N,r)=>r===0?[[]]:tuples(N,r-1).flatMap(v=>range(N).map(x=>[...v,x]));
  const mat=L=>L.map(row=>row.map(x=>f(x,29)));
  const rs=[
    mat([[8,2],[2,2]]),mat([[1,1],[1,7]]),mat([[3,-2],[-2,2]]),mat([[2,-1],[-1,4]])
  ];
  const R=range(2).map(i=>sum(rs.map(A=>A[i][i])));
  check(e(sum(R),f(1))&&e(sum(rs.map(x=>x[0][1])),f(0)));
  for(const A of rs)check(gt(A[0][0],f(0))&&gt(s(m(A[0][0],A[1][1]),m(A[0][1],A[1][0])),f(0)));
  const noncomm=s(s(m(rs[0][0][0],rs[1][0][1]),m(rs[1][0][0],rs[0][0][1])),
                  s(m(rs[1][0][1],rs[0][1][1]),m(rs[0][0][1],rs[1][1][1])));
  check(!e(noncomm,f(0)));
  const create=(g)=>range(2).map(i=>range(2).map(j=>g(i,j)));
  const zw=(A,p,q)=>create((i,j)=>p[i]&&q[j]?A[i][j]:f(0));
  const weighted=A=>sum(A.flatMap((row,i)=>row.map(x=>d(m(x,x),R[i]))));
  const good=t=>rs.map(A=>R.map((r,i)=>!gt(A[i][i],m(t,r))));
  const not=v=>v.map(x=>!x);
  const parity=x=>((x>>1)^x)&1;
  function hashes(k){
    return tuples(4,k).map(rows=>{
      return range(4).map(x=>rows.reduce((y,z,j)=>y+(parity(x&z)<<j),0));
    });
  }
  function aggregate(K,H,Z) {
    return range(K).map(y=>create((i,j)=>sum(Z.map((A,x)=>m(A[i][j],s(f(Number(H[x]===y)),f(1,K)))))));
  }
  let collisions=0, bounds=0, spans=0;
  for(const t of [f(1,8),f(1,6),f(1,4),f(1,3),f(2,3),f(3,2)]){
    const P=good(t), Q=P.map(not);
    for(const v of [P,Q]){
      const Z=rs.map((A,x)=>zw(A,P[x],v[x]));
      const cost=sum(Z.map(weighted));
      check(!gt(cost,m(f(2),t)));bounds++;
      for(let k=0;k<=2;k++){
        const K=2**k,H=hashes(k);
        const fluct=sum(H.map(g=>sum(aggregate(K,g,Z).map(weighted))));
        check(e(d(fluct,f(H.length)),m(f(K-1,K),cost)));collisions++;
      }
    }
    for(let k=0;k<=2;k++){
      const K=2**k;
      for(const H of hashes(k)){
        // R has two distinct diagonal eigenvalues. Union spans are componentwise OR.
        const F=range(K).map(y=>range(2).map(i=>Q.some((z,x)=>H[x]===y&&z[i])));
        const p=sum(rs.flatMap((A,x)=>R.map((_,i)=>Q[x][i]?A[i][i]:f(0))));
        const real=sum(rs.flatMap((A,x)=>R.map((_,i)=>F[H[x]][i]?A[i][i]:f(0))));
        const ideal=d(sum(F.flatMap(Fy=>R.map((r,i)=>Fy[i]?r:f(0)))),f(K));
        check(!gt(p,real)&&!gt(ideal,d(f(1),m(t,f(K)))));spans++;
      }
    }
  }
  let productPieces=0;
  const P=good(f(1,4)),Q=P.map(not);
  for(const r of [2,3])for(const x of tuples(4,r)) {
    for(const u of tuples(2,r))for(const v of tuples(2,r)){
      const v0=prod(x.map((j,i)=>rs[j][u[i]][v[i]]));
      const ip=x.every((j,i)=>P[j][u[i]]),jp=x.every((j,i)=>P[j][v[i]]);
      const b=(!ip&&!jp)?v0:f(0);
      let pp=f(0),pu=f(0),up=f(0);
      for(const bits of tuples(2,r)){
        const test=x.every((j,i)=>P[j][u[i]]===true&&
                                    P[j][v[i]]===!bits[i]);
        const checkTranspose=x.every((j,i)=>P[j][v[i]]===true&&
                                              P[j][u[i]]===!bits[i]);
        if(bits.every(i=>!i)){if(test)pp=a(pp,v0);}
        else{if(test)pu=a(pu,v0);if(checkTranspose)up=a(up,v0);}
      }
      check(e(sum([b,pp,pu,up]),v0)); productPieces++;
    }
  }

  // The two eigenbases have a rational sine/cosine rotation. Exact exponential
  // moments of the log-ratio need no numerical evaluation of the logarithm.
  let moments=0, rankDeficient=0;
  for(const c of [f(9,25),f(144,169),f(0),f(1)])for(const w of [f(0),f(1,17),f(1,3),f(1,2),f(1)]){
    const M=[[c,s(f(1),c)],[s(f(1),c),c]], r=[w,s(f(1),w)];
    const pin=range(2).map(j=>sum(r.map((p,i)=>m(p,M[i][j]))));
    let pos=f(0),neg=f(0),normalization=f(0);
    for(const i of range(2))for(const j of range(2)){
      const mass=m(r[i],M[i][j]);
      if(e(mass,f(0)))continue;
      normalization=a(normalization,mass);
      pos=a(pos,m(mass,d(r[i],pin[j])));
      neg=a(neg,m(mass,d(pin[j],r[i])));
    }
    check(e(normalization,f(1))&&!gt(pos,f(2))&&!gt(neg,f(1)));
    moments++;
    if(!e(neg,f(1)))rankDeficient++;
  }
  check(rankDeficient===4);
  // Independently evaluate the noncommuting example's entropy and variance.
  const lam=(1+1/Math.sqrt(2))/2;
  const l1=Math.log(2*lam),l0=Math.log(2*(1-lam));
  const h=lam*l1+(1-lam)*l0;
  const v=lam*(l1-h)**2+(1-lam)*(l0-h)**2;
  const corr=h*h/(2*v+h*h);
  const theta=.75-Math.asin(corr)/(2*Math.PI);
  check(h>0&&v>0&&theta>.5&&theta<.75);
  return {collisions,bounds,spans,productPieces,moments,rankDeficient,qubitProfile:theta};
}
if(typeof process!=="undefined" && typeof console!=="undefined")
  console.log("PASS",JSON.stringify(main()));
