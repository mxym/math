#!/usr/bin/env node
"use strict";

// Exact tests for the local-transfer and ray-shell mechanisms in Q(i).
// All intermediate integers are within Number's safe range.
const assert = (b, why) => { if (!b) throw new Error(why); };
const mod = (a, m) => ((a % m) + m) % m;
const mul = ([a,b], [c,d]) => [a*c-b*d,a*d+b*c];
const conj = ([a,b]) => [a,-b];
const norm = ([a,b]) => a*a+b*b;
const units = [[1,0],[-1,0],[0,1],[0,-1]];
const pi = [2,1], pib = conj(pi);
function gpow(x,n) {
    let p=[1,0]; for(let j=0;j<n;j++) p=mul(p,x); return p;
}
function mpow(x,n,m) {
    let p=1;
    for(x=mod(x,m);n;n=Math.floor(n/2),x=mod(x*x,m))
        if(n%2) p=mod(p*x,m);
    return p;
}
function shell(N) {
    const out=[];
    for(let a=-Math.floor(Math.sqrt(N));a*a<=N;a++) {
        const b=Math.floor(Math.sqrt(N-a*a));
        if(a*a+b*b!==N) continue;
        out.push([a,b]); if(b) out.push([a,-b]);
    }
    return out;
}
function sortkey(rows) { return rows.map(x=>x.join(",")).sort().join(";"); }
function rawClass(M,w) {
    let out=[];
    for(let j=0;j<=M;j++) for(const z of units)
        out.push(mul(z,mul(mul(gpow(pi,j),gpow(pib,M-j)),w)));
    return out;
}
function config(e) {
    const m=5**e, H=4*5**(e-1);
    const r=Array.from({length:m},(_,j)=>j).find(j=>j%5===3 && mod(j*j+1,m)===0);
    assert(r!==undefined && mod(2+r,5)===0 && mod(2-r,5)!==0,"Hensel CRT factors");
    return {m,H,e,r,P:2+r,U:2-r};
}
const ev=([a,b],r,m)=>mod(a+b*r,m);
const prs=(x,c)=>[ev(x,c.r,c.m),ev(x,-c.r,c.m)];
function parts(M,a,w,c) {
    return [mpow(c.U,M-a,c.m)*ev(w,c.r,c.m)%c.m, mpow(c.U,a,c.m)*ev(w,-c.r,c.m)%c.m];
}
function residues(M,a,j,u,c) {
    const {m,H,e,P,U}=c, t=mod(j-a,H);
    const left=j<e ? mod(mpow(P,j,m)*mpow(U,mod(-t,H),m)*u[0],m):0;
    const right=M-j<e ? mod(mpow(P,M-j,m)*mpow(U,t,m)*u[1],m):0;
    const out=[];
    for(const z of units) {
        const v=[mod(left*ev(z,c.r,m),m),mod(right*ev(z,-c.r,m),m)];
        out.push(v);
    }
    return out;
}
function testval(x,y) { return (x+2)*(y+7)+(x===0?8:0)-(y===0?12:0); }
const paired=(x,y)=>testval(x,y)+testval(y,x);
function directRow(M,a,u,c) {
    let s=0;
    for(let j=0;j<=M;j++) for(const v of residues(M,a,j,u,c)) s+=paired(...v);
    return s;
}
function groupRow(M,a,u,c) {
    const {H,e}=c;
    if(M<2*e) return directRow(M,a,u,c);
    let s=0;
    for(let t=0;t<H;t++) {
        const r=mod(a+t,H);
        for(let j=0;j<e;j++) if(j%H===r)
            for(const v of residues(M,a,j,u,c)) s+=paired(...v);
        for(let b=0;b<e;b++) if((M-b)%H===r)
            for(const v of residues(M,a,M-b,u,c)) s+=paired(...v);
        const count=Math.floor((M-e-r)/H)-Math.ceil((e-r)/H)+1;
        assert(count>=0,"negative allocation count");
        s+=count*4*paired(0,0);
    }
    return s;
}
function main() {
    let nShell=0,nLocal=0,nGroup=0,nAffine=0,nSign=0;
    for(const w of [[3,2],[4,1],[5,2],[6,1]]) for(let M=0;M<=6;M++) {
        const actual=shell(5**M*norm(w)), own=rawClass(M,w), predicted=own.concat(own.map(conj));
        assert(actual.length===8*(M+1) && new Set(predicted.map(x=>x.join(","))).size===actual.length,"shell disjointness");
        assert(sortkey(actual)===sortkey(predicted),"single external prime exact shell");
        nShell++;
        for(let e=1;e<=3;e++) {
            const c=config(e), observed=actual.map(x=>prs(x,c));
            for(let a=0;a<=M;a++) {
                const u=parts(M,a,w,c), local=Array.from({length:M+1},(_,j)=>residues(M,a,j,u,c)).flat();
                assert(sortkey(own.map(x=>prs(x,c)))===sortkey(local),"local transfer including angular factors");
                assert(sortkey(observed)===sortkey(local.concat(local.map(([x,y])=>[y,x]))),"CRT conjugation");
                nLocal+=observed.length;
            }
        }
    }
    for(const w of [[3,2],[4,1],[5,2],[6,1]]) for(let k=0;k<=3;k++) {
        const f=3**k, own=units.map(z=>mul(z,w).map(x=>f*x)), actual=shell(f*f*norm(w));
        assert(sortkey(actual)===sortkey(own.concat(own.map(conj))),"fixed inert prime shell");
        nShell++;
    }
    for(let e=1;e<=3;e++) {
        const c=config(e), {H,m}=c, T=Math.max(2*e,H-1);
        for(let i=0;i<160;i++) {
            const M=i<2*e ? i : (i*i+39*i+17)%(3*H+71), a=(19*i+5)%(M+1);
            const u=[1+5*(i%(m/5)),2+5*((2*i+1)%(m/5))];
            assert(directRow(M,a,u,c)===groupRow(M,a,u,c),"grouped endpoint/interior count");
            nGroup++;
        }
        for(let residue=0;residue<H;residue++) for(let a=0;a<H;a++) {
            const M=T+mod(residue-T,H), u=[1,2];
            const s=groupRow(M,a,u,c), t=groupRow(M+H,a,u,c), v=groupRow(M+2*H,a,u,c);
            assert(v-2*t+s===0 && M+H<=T+2*H-1,"affine large row cutoff");
            nAffine++;
        }
    }
    // Verify (4) directly on many entire Gaussian-integer norm shells, including empty shells.
    function val(x) { return x%125===0 ? 3 : x%25===0 ? 2 : x%5===0 ? 1 : 0; }
    for(let N=1;N<=2400;N++) {
        let counts=[0,0,0];
        const c=config(3);
        for(const v of shell(N)) {
            const [a,b]=prs(v,c).map(val);
            if(a+b===2) counts[a]++;
        }
        assert(counts[0]===counts[1] && counts[1]===counts[2],"nonunit equal shell masses");
        nSign+=counts[0]+counts[1]+counts[2];
    }
    const result={nShell,nLocal,nGroup,nAffine,nSign};
    console.log(JSON.stringify(result));
    return result;
}
main();
