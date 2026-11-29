#!/usr/bin/env node
"use strict";
const assert=(x,s)=>{if(!x)throw new Error(s)};
const array=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const mod=(x,q)=>(x%q+q)%q;
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
const Q=(a,b=1n)=>{a=BigInt(a);b=BigInt(b);assert(b>0n,"rational denominator");const d=gcd(a,b);return [a/d,b/d];};
const add=(x,y)=>Q(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const neg=x=>[-x[0],x[1]];
const sub=(x,y)=>add(x,neg(y));
const mul=(x,y)=>Q(x[0]*y[0],x[1]*y[1]);
const inv=x=>{assert(x[0]>0n,"positive inversion");return [x[1],x[0]]};
const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1];
const sum=x=>x.reduce(add,Q(0));
const prod=x=>x.reduce(mul,Q(1));
const B=n=>BigInt(n);
function comb(n,k){let x=1n;for(let j=0;j<k;j++)x=x*B(n-j)/B(j+1);return x;}
function factorial(n){let x=1n;for(let j=1;j<=n;j++)x*=B(j);return x;}
function twoCover(n,E){
    let best=Infinity;
    const G=array(2*n,()=>[]);
    for(const [u,v,r] of E)for(let b=0;b<2;b++){
        const x=2*u+b,y=2*v+(b^(r<0?1:0));G[x].push(y);G[y].push(x);
    }
    for(let u=0;u<n;u++){
        const d=Array(2*n).fill(Infinity),queue=[2*u];d[2*u]=0;
        for(let i=0;i<queue.length;i++)for(const v of G[queue[i]])if(d[v]===Infinity){
            d[v]=d[queue[i]]+1;queue.push(v);
        }
        best=Math.min(best,d[2*u+1]);
    }
    return best;
}
function cycles(n,E){
    const G=array(n,()=>[]);
    E.forEach(([i,j,r],k)=>{G[i].push([j,r,k]);G[j].push([i,r,k]);});
    const C=[];
    function go(st,V,A,sgn){
        for(const [v,s,e] of G[V[V.length-1]]){
            if(v===st&&V.length>=3&&V[1]<V[V.length-1])
                C.push({V:V.slice(),A:A.concat(e),sgn:s*sgn});
            if(v>st&&!V.includes(v))go(st,V.concat(v),A.concat(e),sgn*s);
        }
    }
    for(let i=0;i<n;i++)go(i,[i],[],1);
    return C;
}
function graphFixtures(){
    let cases=0,witnesses=0,gauges=0;
    const all=[];for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)all.push([i,j]);
    for(let t=0;t<3**all.length;t++){
        let s=t,E=[];
        for(const [i,j] of all){const r=s%3-1;s=Math.floor(s/3);if(r)E.push([i,j,r]);}
        const Cs=cycles(4,E).filter(C=>C.sgn<0),L=Math.min(...Cs.map(C=>C.A.length));
        assert(twoCover(4,E)===L,"signed covering graph shortest cycle");
        const gauge=array(16,z=>E.every(([i,j,r])=>(((z>>i)^(z>>j))&1)===+(r<0))).some(Boolean);
        assert(gauge===(L===Infinity),"vertex signs iff no negative cycle");
        for(const C of Cs.filter(C=>C.A.length===L)){
            assert(E.filter(([i,j])=>C.V.includes(i)&&C.V.includes(j)).length===L,"shortest negative cycle is induced");
            witnesses++;
        }
        cases++;gauges+=+gauge;
    }
    return {cases,witnesses,gauges};
}
function getCodes(q,n){
    return array(q**n,j=>{const a=[];for(let i=0;i<n;i++){a.push(j%q);j=Math.floor(j/q);}return a;});
}
function tayCase(n,q,E,m){
    // E entries are [i,j,c,c']. Symmetric one-coordinate integer probability numerators.
    const shifts=[-2,-1,0,1,2],weights=[1,4,11,4,1],R=getCodes(q,n);
    const M=array(q,()=>({W:0n,m1:0n,m2:0n}));
    for(let s=0;s<5;s++){const j=mod(shifts[s],q),w=B(weights[s]);M[j].W+=w;M[j].m1+=w*B(shifts[s]);M[j].m2+=w*B(shifts[s]**2);}
    const base=(y,k)=>Q(M[y].m1===undefined?0n:(k===1?M[y].m1:M[y].m2),M[y].W);
    const T1=array(R.length,()=>Array(m+1).fill(0n)),T2=array(R.length,()=>Array(m+1).fill(0n));
    function go(x,w,z){
        if(x.length<n){
            for(let s=0;s<5;s++)go(x.concat(shifts[s]),w*B(weights[s]),z+mod(shifts[s],q)*q**x.length);
            return;
        }
        let a=0,b=0;for(const [i,j,c,d] of E){a-=c*x[i]*x[j];b-=d*x[i]*x[j];}
        let A=1n,D=1n;for(let k=0;k<=m;k++,A*=B(a),D*=B(b)){
            T1[z][k]+=w*A;T2[z][k]+=w*D;
        }
    }
    go([],1n,0);
    const A=array(m+1,k=>T1.reduce((s,x)=>s+x[k],0n)),D=array(m+1,k=>T2.reduce((s,x)=>s+x[k],0n));
    const delta=array(m+1,k=>R.map((_,i)=>{
        let z=0n;for(let j=0;j<=k;j++)z+=comb(k,j)*(T1[i][j]*D[k-j]-T2[i][j]*A[k-j]);return z;
    }));
    let L=Infinity,Cs=[];
    if(q>=3)L=E.some(([i,j,a,b])=>a!==b)?1:Infinity;
    else if(E.some(([i,j,a,b])=>Math.abs(a)!==Math.abs(b)))L=2;
    else{
        const S=E.filter(([i,j,a])=>a!==0),G=S.map(([i,j,a,b])=>[i,j,a===b?1:-1]);
        const v=cycles(n,G).filter(x=>x.sgn<0);L=Math.min(...v.map(x=>x.A.length));
        Cs=v.filter(x=>x.A.length===L).map(x=>({V:x.V,E:x.A.map(j=>S[j])}));
    }
    let got=delta.findIndex(row=>row.some(x=>x!==0n));
    if(got<0)got=Infinity;
    assert(got===L,"normalized Taylor detection order");
    if(L<Infinity){
        const Fs=R.map(y=>{
            if(L===1)return sum(E.map(([i,j,c,d])=>mul(Q(d-c),mul(base(y[i],1),base(y[j],1)))));
            if(L===2)return sum(E.map(([i,j,c,d])=>mul(Q(c*c-d*d,2),mul(base(y[i],2),base(y[j],2)))));
            return sum(Cs.map(C=>{
                let x=1n,z=1n;for(const [i,j,a,b] of C.E){x*=B(a);z*=B(b);}
                return mul(Q((x-z)*(L%2?-1n:1n)),prod(C.V.map(i=>base(y[i],2))));
            }));
        });
        const mean=sum(Fs.map((f,i)=>mul(f,Q(T1[i][0],A[0]))));
        for(let j=0;j<R.length;j++){
            const rhs=mul(Q(factorial(L)*A[0]*T1[j][0]),sub(Fs[j],mean));
            assert(eq(rhs,Q(delta[L][j])),"exact normalized leading coefficient");
        }
    }
    return {count:R.length,L:Number.isFinite(L)?L:null};
}
function cycleE(n,negEdge=0){
    const E=[];for(let i=0;i<n;i++){const j=(i+1)%n, a=1+i%3;E.push([Math.min(i,j),Math.max(i,j),a,i===negEdge?-a:a]);}
    return E;
}
function smallTaylor(){
    const data=[
        [2,2,[[0,1,1,2]],4],[2,3,[[0,1,1,-1]],4],[2,4,[[0,1,1,2]],3],
        [3,2,cycleE(3),4],[4,2,cycleE(4),5],[5,2,cycleE(5),5],[6,2,cycleE(6),6],
        [5,2,[[0,1,1,-1],[1,2,2,2],[0,2,1,1],[1,3,1,1],[2,3,-1,-1],[3,4,1,-1]],5],
        [4,2,[[0,1,1,-1],[1,2,2,2],[2,3,-1,1]],5],
        [5,2,[[0,1,1,2],[1,2,-1,-1],[2,3,0,2],[3,4,1,1],[0,4,1,-1]],6],
        [4,3,cycleE(4),4],[4,2,cycleE(4,-1),5],
        [4,2,cycleE(4).concat([[0,2,1,1]]),5]
    ];
    let coeffs=0;const orders=[];
    for(const d of data){const x=tayCase(...d);coeffs+=x.count;orders.push(x.L);}
    return {cases:data.length,coeffs,orders};
}
function shells(){
    let cases=0,spins=0,distinguished=0;
    for(let n=3;n<=8;n++)for(let j=0;j<12;j++){
        const C=array(n,i=>Q(5+(i+j)%5,1+(2*i+j)%4));
        const nc=C.slice();if(j%3!==0)nc[(j+3)%n]=inv(nc[(j+3)%n]);
        const part=E=>{
            let z=Q(0);
            for(let u=0;u<2**n;u++){
                const w=prod(E.map((r,i)=>(((u>>i)^(u>>((i+1)%n)))&1)?inv(r):r));
                z=add(z,w);spins++;
            }
            return z;
        };
        for(const E of [C,nc]){
            const h=E.map(x=>mul(Q(1,2),add(x,inv(x))));
            const t=E.map(x=>{
                const a=sub(x,inv(x)),b=add(x,inv(x));
                return mul(a,inv(b));
            });
            const Epoly=mul(Q(2n**B(n)),mul(prod(h),add(Q(1),prod(t))));
            assert(eq(part(E),Epoly),"exact chordless Ising shell");
        }
        const sign=C.some((x,i)=>!eq(x,nc[i]));
        assert((!eq(part(C),part(nc)))===sign,"nonzero chordless sign witness");
        cases++;distinguished+=+sign;
    }
    return {cases,spins,distinguished};
}
function main(){
    const result={graph:graphFixtures(),taylor:smallTaylor(),shell:shells()};
    console.log(JSON.stringify(result));return result;
}
main();
