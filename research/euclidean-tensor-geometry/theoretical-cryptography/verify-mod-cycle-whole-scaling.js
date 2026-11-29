#!/usr/bin/env node
"use strict";
const assert=(r,s)=>{if(!r)throw Error(s)};
const arr=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const mod=(x,q)=>(x%q+q)%q;
const label=(x,q)=>x.map(a=>mod(a,q)).join(",");
function E(Q,x){
    let z=0;for(let i=0;i<x.length;i++)for(let j=0;j<x.length;j++)z+=Q[i][j]*x[i]*x[j];
    return z;
}
function eachBox(n,H,visit){
    const x=Array(n).fill(0);
    function go(i){if(i===n){visit(x);return;}for(x[i]=-H;x[i]<=H;x[i]++)go(i+1);}
    go(0);
}
function matrix(n,edges,extra){
    const A=arr(n,()=>Array(n).fill(0));
    for(const [i,j,c] of edges){A[i][j]=A[j][i]=c;A[i][i]+=Math.abs(c);A[j][j]+=Math.abs(c);}
    for(let i=0;i<n;i++)A[i][i]+=extra[i];
    return A;
}
function domFixtures(){
    let cases=0,vectors=0,weakTies=0,tests=0,strictCuts=0;
    const X=[
        [[1,-1],[-1,2]],
        matrix(3,[[0,1,1],[1,2,1],[0,2,1]],[0,0,0]),
        matrix(4,[[0,1,1],[1,2,-2],[0,3,-1],[1,3,2],[2,3,-1]],[0,0,0,1]),
        matrix(4,[[0,1,-2],[1,2,-1],[2,3,-3],[3,0,2]],[0,0,0,0]),
        matrix(5,[[0,1,1],[1,2,1],[0,2,1],[2,3,2],[3,4,-2]],[0,0,0,0,0]),
        matrix(5,[[0,1,-2],[1,2,-3],[2,3,2],[3,4,-1],[4,0,1],[1,4,1]],[1,0,0,0,0])
    ];
    for(const Q of X)for(let q=2;q<=7;q++){
        const n=Q.length,M=new Map(),H=q<5?5:3;
        eachBox(n,H,x=>{
            if(x.some(a=>![0,1,q-1].includes(mod(a,q))))return;
            const zz=x.map(a=>mod(a,q)===0?0:Math.sign(a)),ex=E(Q,x),ez=E(Q,zz);
            assert(ez<=ex,"integer amplitude cap");
            if(x.some((a,i)=>a!==zz[i])){
                if(q>=3){assert(ez<ex,"weak dominance plus SPD implies strict cap for q>=3");strictCuts++;}
                else if(ez===ex)weakTies++;
            }
            const y=label(x,q);M.set(y,Math.min(M.get(y)??Infinity,ex));vectors++;
        });
        for(let i=0;i<n;i++){
            const u=arr(n,j=>+(i===j));
            assert(M.get(label(u,q))===Q[i][i],"singleton energy");tests++;
            for(let j=i+1;j<n;j++){
                const v=u.slice(),w=u.slice();v[j]=1;w[j]=-1;
                const A=M.get(label(v,q)),B=M.get(label(w,q)),m=Q[i][i]+Q[j][j]-2*Math.abs(Q[i][j]);
                assert(Math.min(A,B)===m,"two labels recover magnitude");
                if(q>=3)assert(Math.sign(A-B)===Math.sign(Q[i][j]),"two labels recover sign");
                tests++;
            }
        }
        cases++;
    }
    assert(weakTies>0,"parity cap has genuine weak-margin ties");
    return {cases,vectors,weakTies,tests,strictCuts};
}
function shellCycles(){
    let cases=0,spins=0;
    for(let n=3;n<=9;n++)for(let t=0;t<18;t++){
        const signs=arr(n,i=>(1+(3*t+i*7)%5)*(((i+t)*(i+t+1)/2)%2?-1:1));
        const A=matrix(n,signs.map((x,i)=>[i,(i+1)%n,x]),arr(n,i=>+(i===0)));
        const lower=A.reduce((z,row,i)=>z+row[i],0)-2*signs.reduce((z,c)=>z+Math.abs(c),0);
        const expect=lower+(signs.reduce((z,c)=>z*-Math.sign(c),1)===1?0:4*Math.min(...signs.map(Math.abs)));
        let found=Infinity;
        for(let a=0;a<2**n;a++){const x=arr(n,i=>((a>>i)&1)?1:-1);found=Math.min(found,E(A,x));spins++;}
        assert(found===expect,"cycle ground with exactly one least unsatisfied edge");
        cases++;
    }
    return {cases,spins};
}
function congruenceFixtures(){
    let cases=0,vectors=0;
    for(let q=2;q<=36;q++){
        // Q is 4 times the stated rational Gram matrix.
        const A=[[4,-2*q,0,4],[-2*q,q*q+16,4,-2*q],[0,4,20,4],[4,-2*q,4,20]];
        const U=arr(4,i=>arr(4,j=>+(i===j)+q*+(i===0&&j===1)));
        const C=arr(4,i=>arr(4,j=>A.reduce((z,row,r)=>z+row.reduce((s,a,k)=>s+U[r][i]*a*U[k][j],0),0)));
        assert(A.every((row,i)=>row.every((a,j)=>Math.abs(a)===Math.abs(C[i][j]))),"preserved entry magnitudes");
        assert(A[1][2]*A[2][3]*A[3][1]===-C[1][2]*C[2][3]*C[3][1],"non-gauge triangle");
        for(let i=1;i<=3;i++)for(let j=1;j<=3;j++){
            const S=4*A[i][j]-A[i][0]*A[0][j];
            assert(S===[[64,16,0],[16,80,16],[0,16,64]][i-1][j-1],"exact Schur SPD certificate");
        }
        eachBox(4,2,x=>{
            const y=[x[0]+q*x[1],x[1],x[2],x[3]];
            assert(label(x,q)===label(y,q)&&E(A,y)===E(C,x),"residue-preserving shear energy");
            vectors++;
        });
        cases++;
    }
    return {cases,vectors};
}
function main(){
    const out={dominance:domFixtures(),cycles:shellCycles(),shear:congruenceFixtures()};
    console.log(JSON.stringify(out));return out;
}
main();
