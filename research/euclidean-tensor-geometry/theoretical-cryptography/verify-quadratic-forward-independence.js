#!/usr/bin/env node
"use strict";
const assert=(x,s)=>{if(!x)throw new Error(s)};
const mod=(x,p)=>(x%p+p)%p;
const array=(n,f)=>Array.from({length:n},(_,i)=>f(i));
const vectors=(p,n)=>array(p**n,j=>{
    const v=[];for(let i=0;i<n;i++){v.push(j%p);j=Math.floor(j/p)}return v;
});
let state=81771;
const rng=p=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>6)%p};
const dot=(a,b,p)=>mod(a.reduce((s,x,j)=>s+x*b[j],0),p);
const sum=(a,b,p)=>a.map((x,j)=>mod(x+b[j],p));
const code=(v,p)=>v.reduceRight((x,a)=>p*x+a,0);
function rank(A,p){
    A=A.map(r=>r.slice()); if(!A.length)return 0;
    let k=0;
    for(let j=0;j<A[0].length&&k<A.length;j++){
        const l=A.findIndex((r,i)=>i>=k&&r[j]!==0);if(l<0)continue;
        [A[k],A[l]]=[A[l],A[k]];
        for(let i=k+1;i<A.length;i++){
            const s=A[i][j],t=A[k][j];
            for(let r=j;r<A[0].length;r++)A[i][r]=mod(t*A[i][r]-s*A[k][r],p);
        }
        k++;
    }
    return k;
}
function quadCase(p,n,a,b){
    const X=vectors(p,n),chars1=vectors(p,a),chars2=vectors(p,b),e=array(n,i=>array(n,j=>+(i===j)));
    const forms=array(a+b,()=>[array(n,()=>array(n,()=>rng(p))),array(n,()=>rng(p))]);
    const evaluate=x=>forms.map(([M,l])=>mod(dot(x,M.map(v=>dot(v,x,p)),p)+dot(l,x,p),p));
    const values=X.map(evaluate), shifts=e.map(v=>X.map(r=>evaluate(sum(r,v,p)))), y0=e.map(evaluate);
    const D=X.map((x,i)=>e.map((v,j)=>values[i].map((a,r)=>mod(shifts[j][i][r]-a-y0[j][r],p))));
    let nPairs=0;
    const scalar=t=>{const vals=values.map(x=>dot(t,x,p));const Bs=D.map(r=>r.map(x=>dot(t,x,p)));return {vals,Bs}};
    const lhs=chars1.map(t=>scalar(t.concat(array(b,()=>0)))),rhs=chars2.map(t=>scalar(array(a,()=>0).concat(t)));
    const analyse=({vals,Bs})=>{
        let live=true;
        const I=new Set();
        for(let i=0;i<Bs.length;i++){
            const k=code(Bs[i],p);I.add(k);if(k===0&&vals[i]!==0)live=false;
        }
        return {I,live};
    };
    const L=lhs.map(analyse),R=rhs.map(analyse);
    const C=Array(p**(a+b)).fill(0),C1=Array(p**a).fill(0),C2=Array(p**b).fill(0);
    for(const v of values){
        const i=code(v.slice(0,a),p),j=code(v.slice(a),p);C[i+p**a*j]++;C1[i]++;C2[j]++;
    }
    const independent=C.every((z,i)=>z*X.length===C1[i%(p**a)]*C2[Math.floor(i/p**a)]);
    let predicate=true;
    for(let i=0;i<lhs.length;i++)for(let j=0;j<rhs.length;j++){
        const l=L[i],r=R[j];
        let fact;
        if(l.live&&r.live)fact=Array.from(l.I).every(k=>k===0||!r.I.has(k));
        else{
            const f=lhs[i],g=rhs[j];
            fact=!analyse({vals:sum(f.vals,g.vals,p),Bs:f.Bs.map((x,k)=>sum(x,g.Bs[k],p))}).live;
        }
        predicate&&=fact;nPairs++;
    }
    assert(predicate===independent,"finite abelian radical prediction for modulus "+p);
    return nPairs;
}
function bilinearCases(){
    let nCases=0,nStates=0,nIndependent=0,nInc=0;
    for(const p of [2,3]){
        const X=vectors(p,4),Y=vectors(p,2);
        const spaces=[[],[[1,0,0,0]],[[1,0,0,1]],[[1,1,0,0]],
            p===2?[[1,0,0,1],[0,1,1,1]]:[[1,0,0,1],[0,2,1,0]]];
        for(let i=0;i<48;i++){
            const s=i%4, B=array(s,()=>array(4,()=>rng(p)));
            if(rank(B,p)===s)spaces.push(B);
        }
        for(const B of spaces){
            const s=B.length,Z=vectors(p,s),S=Z.map(z=>array(4,i=>dot(z,B.map(r=>r[i]),p)));
            const E=X.filter(x=>B.every(v=>dot(x,v,p)===0)),coef=new Map();
            for(const t of Y.filter(v=>v.some(x=>x))){
                const T=new Set(Y.map(y=>code([y[0]*t[0]%p,y[0]*t[1]%p,y[1]*t[0]%p,y[1]*t[1]%p],p)));
                coef.set(code(t,p),S.filter(z=>T.has(code(z,p))).length);
            }
            const predicted=[...coef.values()].every(x=>x===1);
            const H=Array(p**3).fill(0),HF=Array(p**2).fill(0),HE=Array(p**2).fill(0),HG=Array(p).fill(0);
            const Ekeys=new Set(E.map(x=>code(x,p)));
            for(const x of X)for(const y of Y){
                const f1=mod(y[0]*x[0]+y[1]*x[2],p),f2=mod(y[0]*x[1]+y[1]*x[3],p);
                const f=f1+p*f2;HF[f]++;
                if(Ekeys.has(code(x,p)))HE[f]++;
                for(const z of S){const g=dot(x,z,p);H[f+p**2*g]++;HG[g]++;nStates++;}
            }
            const N=X.length*Y.length*S.length, NF=X.length*Y.length, NE=E.length*Y.length;
            const l1=H.reduce((z,w,i)=>z+Math.abs(w*N-HF[i%(p*p)]*S.length*HG[Math.floor(i/(p*p))]),0);
            const e1=HF.reduce((z,w,i)=>z+Math.abs(HE[i]*NF-w*NE),0);
            assert((l1===0)===predicted,"rank-one bilinear independence");
            assert(BigInt(l1)*BigInt(S.length*p*NE*NF)===BigInt(2*e1*(p-1))*BigInt(N)**2n,"TV formula");
            nCases++;nIndependent+=+predicted;nInc+=coef.size;
        }
    }
    return {nCases,nStates,nIndependent,nInc};
}
function polynomials(p){
    const trim=a=>{while(a.length&&a[a.length-1]===0)a.pop();return a};
    const plus=(a,b,sign=1)=>trim(array(Math.max(a.length,b.length),i=>mod((a[i]||0)+sign*(b[i]||0),p)));
    const mult=(a,b)=>{if(!a.length||!b.length)return [];const c=Array(a.length+b.length-1).fill(0);
        a.forEach((x,j)=>b.forEach((y,k)=>c[j+k]=mod(c[j+k]+x*y,p)));return trim(c);};
    const inv=a=>{let x=1,e=p-2;for(;e;e=Math.floor(e/2),a=a*a%p)if(e%2)x=x*a%p;return x};
    const smul=(a,c)=>trim(a.map(x=>x*c%p));
    const div=(a,b)=>{
        a=a.slice();const q=Array(Math.max(0,a.length-b.length+1)).fill(0),v=inv(b[b.length-1]);
        while(a.length>=b.length){
            const i=a.length-b.length,c=a[a.length-1]*v%p;q[i]=c;
            for(let j=0;j<b.length;j++)a[i+j]=mod(a[i+j]-c*b[j],p);
            trim(a);
        }return [trim(q),a];
    };
    const rem=(a,b)=>div(a,b)[1];
    const gcd=(a,b)=>{while(b.length)[a,b]=[b,rem(a,b)];return a.length?smul(a,inv(a[a.length-1])):[]};
    function minv(a,h){
        let A=h,B=a,x=[],y=[1];
        while(B.length){const [q,r]=div(A,B);[A,B]=[B,r];[x,y]=[y,plus(x,mult(q,y),-1)];}
        assert(A.length===1,"nonunit");
        return rem(smul(x,inv(A[0])),h);
    }
    const mpow=(f,n,h)=>{let z=[1];for(;n;n=Math.floor(n/2),f=rem(mult(f,f),h))if(n%2)z=rem(mult(z,f),h);return z};
    return {trim,plus,mult,div,rem,gcd,minv,mpow};
}
function choose(n,k){
    const o=[];
    function go(pos,e){if(e.length===k){o.push(e);return}for(let j=pos;j<=n-k+e.length;j++)go(j+1,e.concat(j))}
    go(0,[]);return o;
}
function pencilTest(p,A,B,l,m){
    const n=A.length,{trim,plus,mult,div,rem,gcd,minv,mpow}=polynomials(p);
    const U=A.map((r,i)=>r.map((x,j)=>trim([x,B[i][j]]))),W=U.map((r,i)=>r.concat([trim([l[i],m[i]])]));
    function det(M){
        if(!M.length)return [1];
        let f=[];for(let j=0;j<M[0].length;j++)if(M[0][j].length)f=plus(f,mult(M[0][j],det(M.slice(1).map(r=>r.filter((_,i)=>i!==j)))),j%2?-1:1);
        return f;
    }
    function gen(M){
        for(let k=n;k>=0;k--)for(const I of choose(n,k))for(const J of choose(M[0].length,k)){
            const D=det(I.map(i=>J.map(j=>M[i][j])));if(D.length)return [k,D];
        }throw new Error("no zero-order minor");
    }
    function ranks(M,h){
        M=M.map(r=>r.map(a=>rem(a,h)));let stack=[{M,h,row:0,col:0}],res=[];
        while(stack.length){
            let s=stack.pop(),{M:a,h:f,row:i,col:j}=s,split=false;
            while(i<a.length&&j<a[0].length){
                const j0=a.findIndex((r,k)=>k>=i&&r[j].length);if(j0<0){j++;continue}
                const g=gcd(a[j0][j],f);
                if(g.length>1){
                    const other=div(f,g)[0];assert(other.length>1,"proper split");
                    for(const x of [g,other])stack.push({M:a.map(r=>r.map(t=>rem(t,x))),h:x,row:i,col:j});
                    split=true;break;
                }
                [a[i],a[j0]]=[a[j0],a[i]];
                const b=minv(a[i][j],f);
                for(let k=i+1;k<a.length;k++)if(a[k][j].length){
                    const z=rem(mult(a[k][j],b),f);
                    for(let v=j;v<a[0].length;v++)a[k][v]=rem(plus(a[k][v],mult(z,a[i][v]),-1),f);
                }
                i++;j++;
            }
            if(!split)res.push([f,i]);
        }
        return res;
    }
    const [r,D]=gen(U),[s,E]=gen(W),P=mult(D,E),h=P.length===1?[1]:gcd(P,plus(mpow([0,1],p-1,P),[1],-1));
    let verdict=p-1>h.length-1?s>r:true,nFactors=0,bad=0;
    if(h.length>1)for(const [f,i] of ranks(U,h))for(const [g,j] of ranks(W,f)){verdict&&=j>i;nFactors++;if(j<=i)bad+=g.length-1;}
    const evalM=(M,t)=>M.map(r=>r.map(a=>a.reduceRight((x,c)=>mod(x*t+c,p),0)));
    let found=0;
    for(let t=1;t<p;t++)if(rank(evalM(W,t),p)<=rank(evalM(U,t),p))found++;
    assert((found===0)===verdict&&found===bad+(s<=r?p-h.length:0),"exceptional pencil rank algorithm");
    return [nFactors,p-1];
}
function encodeFixtures(){
    let nFixtures=0,nVectors=0,nAccept=0;
    for(const p of [2,3,5]){
        // Two input wires (0,1), two gate wires (2,3), homogeneous coordinate separate.
        for(const g of [
            [[0,0], [2]], [[0], [0,2]], [[0,1],[1]], [[0,1],[0,2]],
            [[0],[2]], [[0],[1,2]], [[0,1],[2,2]], [[0],[0,2]]
        ]){
            let accepting=0;
            for(const a of [0,1])for(const b of [0,1]){
                const v=[a,b]; for(const w of g)v.push(w.length===2?(v[w[0]]&v[w[1]]):1-v[w[0]]);
                accepting+=v[3];
            }
            const V=vectors(p,5);
            let homogeneous=0;
            for(const [w,...x] of V){
                // Each expression below is a linear constraint on entries of the rank-one moment matrix.
                const i=[w,...x], S=i.map(a=>i.map(b=>mod(a*b,p)));
                if(w===0&&x.every(a=>a===0))continue;
                const ok=x.every((_,u)=>S[u+1][u+1]===S[0][u+1])
                    &&g.every((v,j)=>v.length===2?S[0][j+3]===S[v[0]+1][v[1]+1]:S[0][j+3]===mod(S[0][0]-S[0][v[0]+1],p))
                    &&S[0][4]===S[0][0];
                if(ok){assert(w!==0,"no projective solution at infinity");homogeneous++}
            }
            assert(homogeneous===(p-1)*accepting,"homogeneous gate rank-one encoding");
            nFixtures++;nVectors+=V.length;nAccept+=accepting;
        }
    }
    return {nFixtures,nVectors,nAccept};
}
function main(){
    let nQuad=0,nPairs=0,nPencil=0,nFactors=0,nSlopes=0;
    for(const p of [2,3,4,5,6,8,9])for(let i=0;i<24;i++){
        nPairs+=quadCase(p,i%2+1,1,i%3===0?2:1);nQuad++;
    }
    for(const p of [3,5,7,17,101,1009,10007])for(let i=0;i<(p<200?28:6);i++){
        const n=i%4+1,A=array(n,k=>array(n,j=>j<=k?rng(p):0)),B=array(n,k=>array(n,j=>j<=k?rng(p):0));
        for(let k=0;k<n;k++)for(let j=0;j<k;j++){A[j][k]=A[k][j];B[j][k]=B[k][j];}
        if(i%4===2){for(let k=0;k<n;k++)A[n-1][k]=A[k][n-1]=B[n-1][k]=B[k][n-1]=0;}
        if(i%4===0)A[0][0]=B[0][0]=1;
        if(i%5===1)for(let k=0;k<n;k++)for(let j=0;j<n;j++)A[k][j]=B[k][j];
        const [k,s]=pencilTest(p,A,B,array(n,()=>rng(p)),array(n,()=>rng(p)));
        nFactors+=k;nSlopes+=s;nPencil++;
    }
    const result={nQuad,nPairs,bilinear:bilinearCases(),nPencil,nFactors,nSlopes,encodings:encodeFixtures()};
    console.log(JSON.stringify(result));return result;
}
main();
