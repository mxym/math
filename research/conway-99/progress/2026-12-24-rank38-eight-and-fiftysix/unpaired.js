
const n=9,pc=a=>{let c=0;for(;a;a&=a-1)c++;return c};let C2=[],C3=[];for(let m=1;m<512;m++){if(pc(m)==2)C2.push(m);if(pc(m)==3)C3.push(m)}
const cases=[];for(let z=0;z<=2;z++)for(let s=0;s<4;s++){let b=6-3*z-2*s;if(b<0)continue;let th=14-z-s-b;for(let t=th%2;t<=Math.min(th,b);t+=2)cases.push([z,s,b,th,t,(th-t)/2])}
function canon(L){
 let lists=Array.from({length:n},(_,i)=>L.flatMap((m,j)=>m>>i&1?[j]:[])),tw=lists.map(a=>a.join(','));let best=null;
 function rec(c){let nc;
  while(1){
   let ck=L.map(m=>{let g=[];for(let i=0;i<n;i++)if(m>>i&1)g.push(c[i]);return g.sort((a,b)=>a-b).join('')});
   let sh=lists.map((V,i)=>String.fromCharCode(65+c[i])+V.map(k=>ck[k]).sort().join('/'));let u=[...new Set(sh)].sort(),nu=sh.map(x=>u.indexOf(x));nc=u.length;
   let stop=new Set(c).size===nc;c=nu;if(stop)break
  }
  let cc=Array.from({length:nc},(_,j)=>c.flatMap((t,i)=>t===j?[i]:[]));
  // Completely indistinguishable vertices can be assigned in any order.
  let bad=cc.filter(G=>G.some(v=>tw[v]!==tw[G[0]]));bad.sort((a,b)=>a.length-b.length);
  if(!bad.length){let to=Array(n);cc.flat().forEach((t,i)=>to[t]=i);let w=L.map(m=>{let a=0;for(let i=0;i<n;i++)if(m>>i&1)a+=1<<to[i];return a}).sort((a,b)=>a-b);let k=String.fromCharCode(...w);if(best===null||k<best)best=k;return}
  let used=new Set;for(let i of bad[0])if(!used.has(tw[i])){used.add(tw[i]);let d=c.slice();d[i]=nc;rec(d)}
 }rec(Array(n).fill(0));return best
}
function gram(S){
 let G=S.map((x,i)=>S.map((y,j)=>i===j?0:1<<pc(x&y)));
 function rank(A){let n=A.length,r=0,d=1;A=A.map(v=>v.slice());for(let j=0;j<n;j++){let v=r;while(v<n&&!A[v][j])v++;if(v===n)continue;if(v!==r){[A[v],A[r]]=[A[r],A[v]];d=7-d}
  let z=A[r][j],a=[0,1,4,5,2,3,6][z];d=d*z%7;for(let i=r+1;i<n;i++){let w=A[i][j]*a%7;if(w)for(let l=j;l<n;l++)A[i][l]=(A[i][l]+49-w*A[r][l])%7}r++}
 return [r,r===n?d:0]}
 let [r]=rank(G);if(r!==6)return r<6;for(let m=0;m<512;m++)if(pc(m)===6){let v=Array.from({length:9},(_,i)=>i).filter(i=>m>>i&1),[r,d]=rank(v.map(i=>v.map(j=>G[i][j])));
 if(d)return [1,2,4].includes(d)}throw Error('principal')
}
function stage(Z,twin,thre,cnt){
 let A=new Set;for(let key of Z){let L=Array.from(key,ch=>ch.charCodeAt(0)),D=Array.from({length:n},(_,i)=>L.filter(m=>m>>i&1).length),blocked=0;D.forEach((d,i)=>{if(d+(twin?2:1)>4)blocked|=1<<i});
  for(let m of (thre?C3:C2)){if(m&blocked)continue;
   if(thre){if(L.some(k=>pc(k&m)>1))continue}
   else if(L.filter(k=>(k&m)===m).length>=2)continue;
   let U=twin?L.concat([m,m]):L.concat(m);
   if(!thre){let tri=[...new Set(U.filter(k=>pc(k)===3))].filter(k=>U.filter(v=>v===k).length===1);
    if(tri.filter(k=>!U.some(v=>pc(v)===2&&(v&k)===v)).length>cnt)continue;
   }
   A.add(canon(U))
  }
 }return A
}
function run(ic){let [z,s,b,th,t,k]=cases[ic],Z=new Set(['']);for(let i=0;i<k;i++)Z=stage(Z,true,true,0);for(let i=0;i<t;i++)Z=stage(Z,false,true,0);
 let hist=[Z.size];for(let i=0;i<b;i++){Z=stage(Z,false,false,b-i-1);hist.push(Z.size)}
 let good=0,pass=0;
 for(let key of Z){let L=Array.from(key,ch=>ch.charCodeAt(0)),d=Array.from({length:n},(_,i)=>L.filter(m=>m>>i&1).length);
  for(let i=0;i<9;i++)for(let j=d[i];j<4;j++)L.push(1<<i);while(L.length<14)L.push(0);if(L.length!==14)throw Error('size');
  let S=d.map((_,i)=>L.reduce((s,m,k)=>s+((m>>i&1)<<k),0));good++;
  if(gram(S)){pass++;console.log(JSON.stringify([ic,L]))}
 }console.error('NINE',ic,cases[ic],hist,good,pass)
}
for(let i=+(process.argv[2]||0);i<+(process.argv[3]||12);i++)run(i)
