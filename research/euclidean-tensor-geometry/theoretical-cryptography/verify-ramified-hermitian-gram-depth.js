#!/usr/bin/env node
"use strict";
const assert=(x,msg)=>{if(!x)throw new Error(msg)};
const mod=(x,N)=>(x%N+N)%N;
function field(q){
    const pol={2:3,4:7,8:11}[q], add=(a,b)=>a^b;
    const mul=(a,b)=>{
        let x=0;
        while(b){if(b&1)x^=a;b>>=1;a<<=1;if(a&q)a^=pol}
        return x;
    };
    const tr=a=>{let x=a;for(let j=2;j<q;j*=2)x^=(a=mul(a,a));return x};
    const inv=a=>Array.from({length:q},(_,j)=>j).find(j=>mul(a,j)===1);
    return {q,add,mul,tr,inv};
}
function iter(q,n,visit){
    const x=Array(n).fill(0);
    for(let t=0;t<q**n;t++){
        let s=t;
        for(let i=0;i<n;i++){x[i]=s%q;s=Math.floor(s/q)}
        visit(x);
    }
}
function countsEq(counts,want,label){
    assert(counts.size===want,label+" support "+counts.size+" vs "+want);
    assert(new Set(counts.values()).size===1,label+" unequal fiber sizes");
}
function algExamples(){
    let nCases=0,nWeights=0;
    // Exact finite-field recursion at the critical digit, independently of local arithmetic.
    for(const q of [2,4,8]){
        const F=field(q), M=F.mul;
        for(const b of Array.from({length:q-1},(_,i)=>i+1))
            for(const c of [[0,1],[1,0],[1,1],[1,2%q],[q-1,q-1]]){
                const C=new Map(), bi=F.inv(b), bi2=M(bi,bi);
                iter(q,4,([y00,y01,y10,y11])=>{
                    const u=M(c[0],y00)^M(c[1],y10), v=M(c[0],y01)^M(c[1],y11);
                    const s=y01^y10, z0=M(b,y00)^M(u,u),z1=M(b,y11)^M(v,v);
                    const t=M(bi2,M(M(c[0],c[0]),z0)^M(M(c[1],c[1]),z1))^M(bi,M(M(c[0],c[1]),s));
                    assert(F.tr(t)===0,"critical formula over F"+q);
                    const key=[s,z0,z1].join();C.set(key,1+(C.get(key)||0));nWeights++;
                });
                countsEq(C,q**3/2,"abstract critical F"+q);
                nCases++;
            }
    }
    return {nCases,nWeights};
}
function local({kind,q=2,L=12,d,S,N}){
    const F=field(q), size=q**L;
    let add, neg, mul;
    if(kind==="Z2"){
        add=(a,b)=>mod(a+b,size);neg=a=>mod(-a,size);mul=(a,b)=>mod(a*b,size);
    }else{
        add=(a,b)=>a^b;neg=a=>a;
        mul=(a,b)=>{
            let out=0;
            for(let j=0;b;j++,b=Math.floor(b/q)){
                const c=b%q;let row=0;
                for(let i=0,h=a;h&&i+j<L;i++,h=Math.floor(h/q))
                    row+=F.mul(h%q,c)*(q**(i+j));
                out^=row;
            }
            return out;
        };
    }
    function ep([a,b],[c,h]){
        const e=mul(b,h);
        return [add(mul(a,c),neg(mul(N,e))),add(add(mul(a,h),mul(b,c)),mul(S,e))];
    }
    const ea=([a,b],[c,e])=>[add(a,c),add(b,e)], ec=([a,b])=>[add(a,mul(S,b)),neg(b)];
    const eminus=([a,b],[c,e])=>ea([a,b],[neg(c),neg(e)]);
    const zero=[0,0],u=[1,0],p=[0,1], bval=a=>{let j=0;while(j<L&&a%q===0){j++;a=Math.floor(a/q)}return j};
    const pval=([a,b])=>Math.min(2*bval(a),1+2*bval(b));
    const divp=([a,b])=>{
        assert(a%q===0,"not divisible by pi");
        const s=Math.floor(a/q)*(N===q?1: -1), t=mod(s,size);
        return [add(b,mul(S,t)),neg(t)];
    };
    const pdigit=(x,j)=>{for(let i=0;i<j;i++)x=divp(eminus(x,[x[0]%q,0]));return x[0]%q};
    const h=(x,y,J)=>{
        let z=zero;
        for(let i=0;i<x.length;i++)for(let j=0;j<x.length;j++)if(J[i][j][0]||J[i][j][1])
            z=ea(z,ep(ep(ec(x[i]),J[i][j]),y[j]));
        return z;
    };
    return {q,F,d,ea,ep,ec,eminus,zero,u,p,bval,pval,pdigit,h,S,N};
}
const scalar=a=>[a,0];
function eye(m){
    return Array.from({length:m},(_,i)=>Array.from({length:m},(_,j)=>scalar(+(i===j))));
}
function directCase(R,J,a,nu,k,Ln){
    const {q,F,d,ea,ep,ec,eminus,zero,u,p,bval,pval,pdigit,h}=R;
    const m=J.length,n=a.length, K0=Math.max(1,d-2*nu), critical=k===d-2*nu-1;
    const A=a.map(t=>t.map(scalar)), T=A.map(v=>J.map((_,i)=>h(v,J.map((_,j)=>i===j?u:zero),J)[0]%q));
    const M=F.mul, rowprod=(r,v)=>r.reduce((s,x,i)=>s^M(x,v[i]),0);
    const es=j=>Math.floor((j+d)/2);
    let c=null,ell=null;
    if(k<K0){
       ell=J.map((_,i)=>{
           const s=Math.floor(J[i][i][0]/q**nu)%q;
           return Array.from({length:q},(_,v)=>v).find(v=>M(v,v)===s);
       });
       assert(ell.some(x=>x),"fixture characteristic functional");
       iter(q,n,x=>{
           if(T[0].every((_,j)=>rowprod(x,T.map(row=>row[j]))===ell[j]))c=x.slice();
       });
    }
    let pk=u;
    for(let i=0;i<k;i++)pk=ep(pk,p);
    const b=critical?Math.floor(ea(pk,ec(pk))[0]/q**(k+nu))%q:0, bi=critical?F.inv(b):0;
    if(critical)assert(bi>0,"nonzero exact trace coefficient");
    const G=A.map(v=>A.map(w=>h(v,w,J))), C=new Map();
    let seen=0, inTangent=0;
    iter(q,m*n*Ln,x=>{
        const B=A.map((v,i)=>v.map((v0,j)=>{
            let t=zero;
            for(let z=Ln-1;z>=0;z--)t=ea(scalar(x[(i*m+j)*Ln+z]),ep(p,t));
            return ea(v0,ep(pk,t));
        }));
        const H=B.map((v,i)=>B.map((w,j)=>eminus(h(v,w,J),G[i][j])));
        const inside=H.every((row,i)=>row.every((z,j)=>i===j ? z[1]===0 && bval(z[0])>=es(k) : pval(z)>=k));
        if(inside)inTangent++;
        if(k>=K0||critical){
            assert(inside,"inside tangent cylinder");
            let digits=[];
            for(let i=0;i<n;i++){
                digits.push(Math.floor(H[i][i][0]/q**es(k))%q**(es(k+Ln)-es(k)));
                for(let j=i+1;j<n;j++)
                    for(let z=0;z<Ln;z++)digits.push(pdigit(H[i][j],k+z));
            }
            const key=digits.join(",");C.set(key,(C.get(key)||0)+1);
        }
        if(critical&&c){
            let r=0;
            for(let i=0;i<n;i++){
                const zi=Math.floor(H[i][i][0]/q**(k+nu))%q;
                r^=M(M(bi,c[i]),M(M(bi,c[i]),zi));
                for(let j=i+1;j<n;j++)r^=M(bi,M(M(c[i],c[j]),pdigit(H[i][j],k)));
            }
            assert(F.tr(r)===0,"local critical relation");
        }
        seen++;
    });
    if(k>=K0||critical){
        const N=q**(Ln*n*(n-1)/2+(es(k+Ln)-es(k))*n)/(critical&&c?2:1);
        countsEq(C,N,"local digit law");
    }else assert(inTangent*q**n<=seen,"shallow tangent upper bound");
    return {seen,critical,defect:!!c&&critical,k,q,support:C.size};
}
function rankCases(){
    let cases=0, frames=0;
    for(const q of [2,4,8]){
        const F=field(q), M=F.mul;
        for(const r of [1,2,3])for(const n of [1,2].filter(n=>n<=r)){
            let total=0,hit=0;
            iter(q,r*n,z=>{
                const x=z.slice(0,r),y=z.slice(r),i=x.findIndex(v=>v!==0);
                if(i<0)return;
                if(n===2){
                    const u=M(y[i],F.inv(x[i]));
                    if(x.every((v,j)=>M(v,u)===y[j]))return;
                }
                total++;
                let found=false;
                iter(q,n,c=>{
                    if(x.every((v,j)=>(M(v,c[0])^(n===2?M(y[j],c[1]):0))===+(j===0)))found=true;
                });
                if(found)hit++;
            });
            assert(hit*(q**r-1)===total*(q**n-1),"random frame exceptional fraction");
            frames+=total;cases++;
        }
    }
    return {cases,frames};
}
function main(){
    const algebra=algExamples(), frame=rankCases(), fixtures=[];
    for(const params of [
        {kind:"Z2",d:2,S:2,N:2},
        {kind:"Z2",d:3,S:0,N:4094,L:12},
        {kind:"series",d:6,S:8,N:2,q:2},
        {kind:"series",d:6,S:64,N:4,q:4,L:10}])
    {
        const R=local(params);
        for(const [J,a,v] of [
            [eye(1),[[1]],0],[eye(2),[[1,0]],0],[eye(2),[[1,1]],0],
            [eye(2),[[1,0],[0,1]],0],[eye(3),[[1,1,0],[0,1,1]],0]
        ]){
            for(let k=1;k<=R.d+1;k++){
                const levels=R.q**(J.length*a.length*2)<=4096?2:1;
                fixtures.push(directCase(R,J,a,v,k,levels));
            }
        }
        if(R.d===6){
            let J=[[scalar(R.q),scalar(1)],[scalar(1),scalar(0)]];
            for(let k=1;k<=6;k++){
                for(const a of [[[1,0]],[[0,1]],[[1,0],[0,1]]])
                    fixtures.push(directCase(R,J,a,1,k,R.q**(J.length*a.length*2)<=4096?2:1));
            }
            J=[[scalar(R.q),scalar(0),scalar(0)],[scalar(0),scalar(0),scalar(1)],[scalar(0),scalar(1),scalar(0)]];
            for(let k=1;k<=6;k++)fixtures.push(directCase(R,J,[[0,1,0],[0,0,1]],1,k,1));
        }
    }
    const result={algebra,frame,nCases:fixtures.length,nLifts:fixtures.reduce((s,x)=>s+x.seen,0),
        nBoundary:fixtures.filter(x=>x.critical).length,nDefects:fixtures.filter(x=>x.defect).length};
    console.log(JSON.stringify(result));return result;
}
main();
