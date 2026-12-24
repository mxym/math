
const pc=m=>{let c=0;for(;m;m&=m-1)c++;return c},hist=new Map;
function modrank(A){A=A.map(r=>r.slice());let n=A.length,rr=0;for(let j=0;j<n;j++){
 let k=rr;while(k<n&&!A[k][j])k++;if(k===n)continue;[A[rr],A[k]]=[A[k],A[rr]];let z=[0,1,4,5,2,3,6][A[rr][j]];
 for(let l=rr+1;l<n;l++){let a=z*A[l][j]%7;for(let h=j;h<n;h++)A[l][h]=(A[l][h]+49-a*A[rr][h])%7}rr++
}return rr}
const n=+process.argv.at(-1);function rec(g,L){let S=Array.from({length:n},(_,i)=>L.reduce((a,c,k)=>a+((c>>i&1)<<k),0));let a=[0,0,0],G=S.map((s,i)=>S.map((t,j)=>i===j?0:1<<pc(s&t)));for(let i=0;i<n;i++)for(let j=0;j<i;j++)a[pc(S[i]&S[j])]++;
 // A high endpoint can own only one block of labels from any fixed plane conic.
 let owners=new Map;let U=[]; for(let i=0;i<14;i++)for(let j=0;j<i;j++)if(pc(L[i]&L[j])>3)return;
 const perm=A=>A.length<2?[A]:A.flatMap((x,i)=>perm(A.filter((_,j)=>j!==i)).map(v=>[x,...v]));
 function cls(I){let B=99;for(let p of perm(I)){let v=0;for(let i=0;i<p.length;i++)for(let j=0;j<i;j++)v=v*2+ +(G[p[i]][p[j]]===4);B=Math.min(B,v)}return I.length+':'+B}
for(let C of L){let k=pc(C);if(k<3||k>4)continue;let I=Array.from({length:n},(_,i)=>i).filter(i=>C>>i&1);
 let fixed=I.slice(0,3);if(modrank(fixed.map(i=>fixed.map(j=>G[i][j])))!==3)throw Error('conic triple nondegenerate');
 let on=0;for(let i=0;i<n;i++){if(fixed.includes(i)){on|=1<<i;continue}
  let u=fixed.concat([i]);if(modrank(u.map(i=>u.map(j=>G[i][j])))===3)on|=1<<i;
 }
 if(n<7&&((C&~on)||pc(on)>k+1))continue;
 U.push([cls(I),on])
 }
 let m={};for(let ix=0;ix<U.length;ix++){let [k,o]=U[ix];m[k]??=new Set;m[k].add(n===7?ix:o)}let key=JSON.stringify([a,Object.fromEntries(Object.keys(m).sort().map(k=>[k,m[k].size]))]);hist.set(key,1)
}
require('readline').createInterface({input:process.stdin}).on('line',s=>rec(...JSON.parse(s))).on('close',()=>console.log(JSON.stringify([...hist.keys()].map(JSON.parse))))
