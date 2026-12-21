function choose(a,k,i=0,p=[]){if(k===0)return[p];const out=[];for(let j=i;j<=a.length-k;j++)out.push(...choose(a,k-1,j+1,p.concat(a[j])));return out;}
function permutations(a){if(a.length<2)return[a];return a.flatMap((x,i)=>permutations(a.filter((_,j)=>j!==i)).map(p=>[x,...p]));}
function check(v,w){if(v!==w)throw Error(`Expected ${w} but got ${v}`);}
const X=[0,1,2,3,4,5],E=choose(X,2),T=choose(X,3),P=permutations(X);
const ix=new Map(E.map((e,i)=>[e.join(),i]));
const F={cycle:[[0,1],[1,2],[2,3],[3,4],[4,5],[5,0]],cycle_and_double:[[0,1],[1,2],[2,3],[3,0],[4,5],[4,5]],two_triangles:[[0,1],[1,2],[2,0],[3,4],[4,5],[5,3]],three_doubles:[[0,1],[0,1],[2,3],[2,3],[4,5],[4,5]]};
const M=T.map(t=>E.map(e=>+e.every(a=>t.includes(a))));
for(const [k,id] of Object.keys(F).entries()){
 const goal=E.map(([a,b])=>2-F[id][a].filter(v=>F[id][b].includes(v)).length);
 function count(i,left,r){
  if(!left)return +r.every(x=>x===0);
  let n=0;
  for(let j=i;j<=20-left;j++){const s=r.map((x,h)=>x-M[j][h]);if(s.every(x=>x>=0))n+=count(j+1,left-1,s);}
  return n;
 }
 const n=count(0,8,goal);check(n,[2,2,0,1][k]);console.log(id,n);
}
for(const [k,mode] of ["cycle","triangles"].entries()){
 const distance=(a,b)=>Math.min(Math.abs(b-a),6-Math.abs(b-a));
 const adj=(a,b)=>mode==="cycle"?distance(a,b)===1:Math.floor(a/3)===Math.floor(b/3);
 const cap=E.map(([a,b])=>mode==="cycle"?1+(distance(a,b)===3):2*(Math.floor(a/3)!==Math.floor(b/3)));
 const perms=P.filter(p=>E.every(([a,b])=>adj(a,b)===adj(p[a],p[b]))).map(p=>E.map(([a,b])=>ix.get([p[a],p[b]].sort((a,b)=>a-b).join())));
 const fs=[];
 function make(i,d,b){
  if(d.every(x=>x===0)){
   const f=b.concat(Array(15-i).fill(0));
   function component(a){let S=new Set([a]);for(let i=0;i<6;i++)for(const [j,[u,v]] of E.entries())if(f[j]&&(S.has(u)||S.has(v))){S.add(u);S.add(v);}return S.size;}
   if(X.every(a=>component(a)%2===0))fs.push(f);
   return;
  }
  if(i===15)return;
  const [a,c]=E[i];for(let z=0;z<=Math.min(cap[i],d[a],d[c]);z++){let t=d.slice();t[a]-=z;t[c]-=z;make(i+1,t,b.concat(z));}
 }
 make(0,Array(6).fill(2),[]);
 const by=new Map(fs.map((f,i)=>[f.join(""),i]));const raw=[];
 for(let i=0;i<fs.length;i++)for(let j=i;j<fs.length;j++){
  const d=cap.map((x,h)=>x-fs[i][h]-fs[j][h]);if(d.some(x=>x<0))continue;
  const k=by.get(d.join(""));if(k!==undefined&&k>=j)raw.push([i,j,k]);
 }
 const orbits=new Set();
 for(const t of raw) orbits.add(perms.map(p=>t.map(i=>p.map(j=>fs[i][j]).join("")).sort().join("-")).sort()[0]);
 check(fs.length,[70,21][k]);check(raw.length,[93,25][k]);check(orbits.size,[17,5][k]);
 console.log(mode,fs.length,raw.length,orbits.size);
}
