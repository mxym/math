#!/usr/bin/env node
"use strict";
// Pure finite examples, exact BigInt rational arithmetic. No large matrix-chain runs.
const assert=(ok,label)=>{if(!ok)throw Error(label);};
const abs=x=>x<0n?-x:x;
const gcd=(a,b)=>{for(a=abs(a),b=abs(b);b;)[a,b]=[b,a%b];return a;};
const F=(a,b=1n)=>{
    a=BigInt(a);b=BigInt(b);if(b<0n){a=-a;b=-b;}assert(b>0n,"positive denominator");
    const d=gcd(a,b);return [a/d,b/d];
};
const add=(a,b)=>F(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>[-a[0],a[1]];
const sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>F(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>F(a[0]*b[1],a[1]*b[0]);
const pow=(a,b)=>F(a[0]**BigInt(b),a[1]**BigInt(b));
const eq=(a,b)=>a[0]===b[0]&&a[1]===b[1];
const sum=xs=>xs.reduce(add,F(0));
const array=(n,f)=>Array.from({length:n},(_,i)=>f(i));
function choose(n,k){
    let a=1n;
    for(let i=0;i<k;i++)a=a*BigInt(n-i)/BigInt(i+1);
    return a;
}
function solve(A,b){
    A=A.map((r,i)=>r.concat([b[i]]));
    for(let j=0;j<A.length;j++){
        let k=A.findIndex((r,i)=>i>=j&&r[j][0]!==0n);
        assert(k>=j,"invertible small absorption system");
        [A[k],A[j]]=[A[j],A[k]];
        const p=A[j][j];A[j]=A[j].map(x=>div(x,p));
        for(let i=0;i<A.length;i++)if(i!==j){
            const m=A[i][j];A[i]=A[i].map((x,l)=>sub(x,mul(m,A[j][l])));
        }
    }
    return A.map(r=>r[r.length-1]);
}
function absorptionFixtures(){
    let cases=0,conjugations=0,paths=0;
    for(const q of [2,3,5])for(let n=4;n<=9;n++)for(const rho of [F(0),F(1,3),F(2,3),F(7,8)])for(let a=2;a<=Math.min(5,n-1);a++){
        const A=F(q-1,q), G=w=>pow(sub(F(1),mul(A,sub(F(1),pow(rho,w)))),n);
        const U=w=>mul(A,sub(F(1),pow(rho,w)));
        const N=w=>F(choose(n,w)*BigInt(q-1)**BigInt(w)), th=w=>div(U(w),mul(F(q-1),sub(F(1),U(w))));
        const K=(w,v)=>mul(F(choose(n,v)),mul(pow(U(w),v),pow(sub(F(1),U(w)),n-v)));
        const T=(w,v)=>mul(N(v),mul(G(v),pow(th(w),v)));
        const wts=array(a-1,i=>i+1), g=wts.map(G), aw=wts.map(w=>mul(G(w),N(w)));
        for(const w of wts)for(const v of wts){
            assert(eq(T(w,v),div(mul(K(w,v),G(v)),G(w))),"thin-kernel exact conjugation");
            conjugations++;
        }
        let H=g,Ht=wts.map(()=>F(1));
        for(let j=0;j<4;j++){
            H=H.map((_,i)=>add(g[i],sum(H.map((x,k)=>mul(K(i+1,k+1),x)))));
            Ht=Ht.map((_,i)=>add(F(1),sum(Ht.map((x,k)=>mul(T(i+1,k+1),x)))));
            const wtd=sum(H.map((x,i)=>mul(N(i+1),x))), wtd2=sum(Ht.map((x,i)=>mul(aw[i],x)));
            assert(eq(wtd,wtd2),"weighted multistep first-absorption exact");
            paths++;
        }
        const eye=(i,j)=>F(+(i===j));
        const Hinf=solve(wts.map(i=>wts.map(j=>sub(eye(i,j),K(i,j)))),g);
        const Zinf=solve(wts.map(i=>wts.map(j=>sub(eye(i,j),T(i,j)))),wts.map(()=>F(1)));
        assert(Hinf.every((x,i)=>eq(x,mul(g[i],Zinf[i]))&&x[0]<=x[1]),"untruncated excursion weights");
        cases++;
    }
    return {cases,conjugations,paths};
}
const mod=(x,p)=>(x%p+p)%p;
const code=(v,p)=>v.reduceRight((x,a)=>p*x+a,0);
const vectors=(q,n)=>array(q**n,j=>{
    const v=[];for(let i=0;i<n;i++){v.push(j%q);j=Math.floor(j/q)}return v;
});
const dot=(a,b,q)=>mod(a.reduce((s,x,j)=>s+x*b[j],0),q);
function spanWith(S,v,vs,q){
    if(S.includes(v))return S;
    const a=vs[v], C=[];
    for(const u of S)for(let s=0;s<q;s++)
        C.push(code(vs[u].map((x,i)=>mod(x+s*a[i],q)),q));
    C.sort((a,b)=>a-b);
    return C;
}
function hedgedRows(){
    let cases=0, rowChecks=0, rankChecks=0, wordChecks=0;
    for(const q of [2,3,5])for(let r=1;r<=3;r++)for(let n=r;n<=4;n++){
        const vfs=vectors(q,r), vambient=vectors(q,n);
        const basis=array(r,i=>array(n,j=>j<r?+(i===j):mod((i+1)*(j+2)+1,q)));
        let actual=new Map([["0",{S:[0],w:1n}]]), uniform=new Map(actual), total=1n,totalUniform=1n;
        for(let t=0;t<n;t++){
            const R=array(n,j=>BigInt((3*t+2*j+2)%7)), d=7n, den=(BigInt(q)*d)**BigInt(n);
            const W=Array(q**r).fill(0n);
            for(const u of vambient){
                const out=code(basis.map(x=>dot(x,u,q)),q);
                let x=1n;
                for(let j=0;j<n;j++) x*=(d-R[j])+(u[j]===0?BigInt(q)*R[j]:0n);
                W[out]+=x;
            }
            assert(W.reduce((a,b)=>a+b,0n)===den,"normalized raw row counts");
            for(const coef of vfs.slice(1)){
                const vec=array(n,j=>dot(coef,basis.map(x=>x[j]),q));
                const prod=vec.reduce((a,x,j)=>x?mul(a,F(R[j],d)):a,F(1));
                const byValue=Array(q).fill(0n);
                for(let y=0;y<W.length;y++)byValue[dot(vfs[y],coef,q)]+=W[y];
                for(let z=0;z<q;z++){
                    const predicted=add(mul(F(+(z===0)),prod),div(sub(F(1),prod),F(q)));
                    assert(eq(predicted,F(byValue[z],den)),"independent row lazy Fourier rule");
                    wordChecks++;
                }
            }
            function advance(states,weights,real){
                const out=new Map();
                for(const {S,w} of states.values()){
                    if(real){
                        const mass=S.reduce((a,j)=>a+weights[j],0n);
                        assert(mass*BigInt(q**r)>=BigInt(S.length)*den,"Fourier lower bound for span hit");
                        rowChecks++;
                    }
                    for(let j=0;j<weights.length;j++)if(weights[j]){
                        const U=spanWith(S,j,vfs,q),key=U.join(",");
                        if(!out.has(key))out.set(key,{S:U,w:0n});
                        out.get(key).w+=weights[j]*w;
                    }
                }
                return out;
            }
            actual=advance(actual,W,true);uniform=advance(uniform,Array(q**r).fill(1n),false);
            total*=den;totalUniform*=BigInt(q**r);
            for(let k=0;k<=r;k++){
                const cut=q**k, cdf=s=>[...s.values()].reduce((x,{S,w})=>x+(S.length<=cut?w:0n),0n);
                assert(cdf(actual)*totalUniform>=cdf(uniform)*total,"row-by-row stochastic rank domination");
                rankChecks++;
            }
        }
        const j=BigInt(q), full=[...uniform.values()].find(U=>U.S.length===q**r)?.w??0n;
        let expected=F(1);
        for(let i=0;i<r;i++)expected=mul(expected,F(j**BigInt(n)-j**BigInt(i),j**BigInt(n)));
        assert(eq(F(full,totalUniform),expected),"classical Haar injection probability");
        cases++;
    }
    return {cases,rowChecks,rankChecks,wordChecks};
}
function main(){
    const result={thin:absorptionFixtures(),rows:hedgedRows()};
    console.log(JSON.stringify(result));
    return result;
}
main();
