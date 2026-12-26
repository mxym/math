const charts=(()=>{'use strict';
const n=9, mode=1, MAX=Math.floor(n*(36-n)/18);
const mod=x=>(x%7+7)%7,inv=[0,1,4,5,2,3,6],vals=[null,1,2,null,null,-2,-1];
function inverse(a){let h=a.map((row,i)=>[...row,...a.map((_,j)=>Number(i===j))]),det=1;
 for(let i=0;i<4;i++){let j=i;while(j<4&&!mod(h[j][i]))j++;if(j===4)throw Error("singular seed");if(i!==j){[h[i],h[j]]=[h[j],h[i]];det=-det}let d=mod(h[i][i]);det=mod(det*d);h[i]=h[i].map(x=>mod(x*inv[d]));for(let u=0;u<4;u++)if(u!==i){let k=h[u][i];h[u]=h[u].map((x,l)=>mod(x-k*h[i][l]))}}
 return [h.map(r=>r.slice(4)),det]}
function forbid(a,b,c){if(a*b*c>=0)return false;let k=+(Math.abs(a)==2)+ +(Math.abs(b)==2)+ +(Math.abs(c)==2);return k==1||(mode===3&&k==3)}
function pop(x){let m=x.length,s=0;for(let i=0;i<m;i++)if(Math.abs(x[i])==2)s++;return s}
function psdReal(G){let a=G.map(r=>r.map(x=>BigInt(x))),p=1n;for(let i=0;i<a.length;i++){let d=a[i][i];if(d<0n)return false;if(!d){if(a[i].slice(i+1).some(x=>x))return false;continue}for(let u=i+1;u<a.length;u++)for(let v=u;v<a.length;v++){let t=d*a[u][v]-a[u][i]*a[v][i];if(t%p)throw Error('noninteger LDL');a[u][v]=a[v][u]=t/p}p=d}return true}

function canonical(m){let N=m.length,col=Array(N).fill(0);for(let h=0;h<N;h++){let lab=m.map((r,i)=>String(col[i])+':'+r.map((v,j)=>v?col[j]:null).filter(v=>v!==null).sort((a,b)=>a-b).join('.')),v=[...new Set(lab)].sort();col=lab.map(l=>v.indexOf(l));if(h>1&&new Set(col).size===v.length&&v.length===N)break}
let order=col.map((c,i)=>[c,i]).sort((a,b)=>a[0]-b[0]),best=null;function gen(arr,key){let k=arr.length;if(k===N){if(best===null||key<best)best=key;return}for(let i=0;i<N;i++)if(col[i]===order[k][0]&&!arr.includes(i)){let s=key+arr.map(j=>m[i][j]).join('');if(best!==null&&s>best.slice(0,s.length))continue;gen([...arr,i],s)}}gen([],'');return best}

let boards=[],samples=0,hist={},types=new Set();
for(let heavy=0;heavy<2;heavy++)for(let signs=0;signs<8;signs++){
 if(signs)continue;
 const B=Array.from({length:4},()=>Array(4).fill(0));let k=0;
 for(let i=0;i<4;i++)for(let j=0;j<i;j++) B[i][j]=B[j][i]=(j===0?1:(signs>>k++&1)?-1:1)*(heavy&&i==3&&j==2?2:1);
 if([[0,1,2],[0,1,3],[0,2,3],[1,2,3]].some(([i,j,k])=>forbid(B[i][j],B[j][k],B[k][i])))continue;
 const [J,det]=inverse(B),lambda=[1,2,4].includes(det)?1:3;
 // A normalized candidate is x decomposed as (projection on seed, two residual coordinates).
 // Record its four prescribed products p, covector Jp and the two residual coordinates.
 let v=[];
 for(let a of [1,2])for(let b of [1,-1,2,-2])for(let c of [1,-1,2,-2])for(let d of [1,-1,2,-2]){
  let p=[a,b,c,d],bad=false;for(let i=0;i<4;i++)for(let j=0;j<i;j++)if(forbid(p[i],p[j],B[i][j]))bad=true;if(bad||p.some(x=>x<0))continue;
  let l=J.map(r=>mod(r.reduce((s,x,i)=>s+x*p[i],0))),s=l.reduce((z,x,i)=>z+x*p[i],0);
  for(let t=0;t<7;t++)for(let u=0;u<7;u++)if(!mod(s+t*t+lambda*u*u))v.push({p,l,t,u,m:pop(p)})}
 v.sort((a,b)=>a.m-b.m);let size=v.length;
 const e=v.map((x,i)=>Int8Array.from(v.map((y,j)=>{if(i===j)return 0;let p=vals[mod(x.l.reduce((s,z,k)=>s+z*y.p[k],x.t*y.t+lambda*x.u*y.u))];if(!p||p<0)return 0;for(let h=0;h<4;h++)if(forbid(p,x.p[h],y.p[h]))return 0;return p})));
 let nodes=0,found=0;function dfs(sel,pool,m){
  nodes++;let need=n-4-sel.length;if(!need){found++;let F=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i==j?7:i<4&&j<4?B[i][j]:i<4?v[sel[j-4]].p[i]:j<4?v[sel[i-4]].p[j]:e[sel[i-4]][sel[j-4]]));if(!psdReal(F)||!psdReal(F.map((r,i)=>r.map((z,j)=>i===j?35:Math.abs(z)===1?-1:-10))))return;let z=F.map(r=>r.map((x,j)=>Math.sign(x)*Math.abs(x)).join(',')).join(';');hist[m]=(hist[m]||0)+1;let am=F.map((r,i)=>r.map((v,j)=>+(i!==j&&Math.abs(v)===2)));types.add(canonical(am));return}if(pool.length<need)return;
  let costs=pool.map(i=>v[i].m+sel.reduce((s,j)=>s+ +(Math.abs(e[i][j])===2),0)),bounds=[...costs].sort((a,b)=>a-b);if(m+bounds.slice(0,need).reduce((s,x)=>s+x,0)>MAX)return;
  for(let i=0;i<=pool.length-need;i++){let p=pool[i],m1=m+costs[i];if(m1>MAX)continue;let next=[];
   for(let t=i+1;t<pool.length;t++){let q=pool[t],r=e[p][q];if(!r)continue;if(m1+costs[t]+ +(Math.abs(r)===2)>MAX)continue;if(sel.some(k=>forbid(e[q][k],e[p][k],r)))continue;
    // Overlap with the all-light seed is allowed; the canonical output removes duplicates.
    next.push(q)}
   dfs([...sel,p],next,m1)}}
 dfs([],v.map((_,i)=>i),heavy);boards.push([heavy,signs,det,size,nodes,found])
}return [...types].sort()})();
const assert=require("node:assert/strict");
assert.deepEqual(charts,["000000000000011001010001100011000111","000000000000011001010010100101100100","000000000000101001100010010110010101","000000000100100010000000011100110010","000000000100100010000011100010001110","000000000100100010000011100010001111","000000000100100010000100000000001111","000000000100101010001010010010110011","000000000101000100000000101100101110","000000010000011001010100001101110001","000001001001001010100100010110010100","000001010000000100000000111101100110","000001010000101010100000110010000111","000010100000011000001011010110110010","011000000000000000011000101000011000","110001010000000000000000001100011111"]);const ret=[];
(()=>{const n=9,sz=1<<n;function psdReal(G){let a=G.map(r=>r.map(x=>BigInt(x))),p=1n;for(let i=0;i<a.length;i++){let d=a[i][i];if(d<0n)return false;if(!d){if(a[i].slice(i+1).some(x=>x))return false;continue}for(let u=i+1;u<a.length;u++)for(let v=u;v<a.length;v++){let t=d*a[u][v]-a[u][i]*a[v][i];if(t%p)throw Error('noninteger LDL');a[u][v]=a[v][u]=t/p}p=d}return true}

const four=[0,1,2,3],pr=[];for(let i=1;i<4;i++)for(let j=0;j<i;j++)pr.push([i,j]);
let allsign=[];for(let k=1;k<81;k++){let i=k,s=[];for(let v of four){s.push([0,1,-1][i%3]);i=Math.floor(i/3)}if(s.find(x=>x!==0)!==1)continue;allsign.push(s)}allsign.sort((a,b)=>b.reduce((s,x)=>s+Math.abs(x),0)-a.reduce((s,x)=>s+Math.abs(x),0));
function solve(id,ch){let q=0,F=Array.from({length:n},()=>Array(n).fill(14));for(let i=0;i<n;i++)for(let j=0;j<i;j++)F[i][j]=F[j][i]=2+2*+ch[q++];let wt=[],masks=[],fw=[];for(let m=0;m<sz;m++){let ix=F.map((_,i)=>i).filter(i=>m>>i&1);masks[m]=ix;fw[m]=F.map(row=>ix.reduce((s,j)=>s+row[j],0));wt[m]=ix.reduce((s,i)=>s+fw[m][i],0)}
let totalCuts=0,totalMats=0,totalPsd=0,example=null;
for(let a=-1;a<n;a++)for(let b=a;b<n;b++)for(let d=b;d<n;d++)for(let e=d;e<n;e++){let om=[a,b,d,e];if(n-new Set(om.filter(z=>z>=0)).size>=7)continue;let P=om.map(u=>F.map((_,i)=>+(u!==i))),c=F.map((_,j)=>P.reduce((s,r)=>s+r[j],0));
let top=-9999,nonz=false;for(let m=0;m<sz;m++){let v=14*masks[m].reduce((s,i)=>s+c[i],0)-wt[m];if(v<top)continue;if(v>top){top=v;nonz=false}if(fw[m].some((z,i)=>z!==7*c[i]))nonz=true}if(top>156&&(nonz||top>168))continue;
let cut=allsign.map(s=>{let v=F.map((_,j)=>P.reduce((r,p,i)=>r+s[i]*p[j],0)),ml=[];for(let m=0;m<sz;m++)for(let z of [-1,1]){if(!m&&z<0)continue;let score=14*z*masks[m].reduce((t,j)=>t+v[j],0)-wt[m];
let r=fw[m].map((x,i)=>7*v[i]-z*x),isZero=r.every(x=>!x),isF=isZero?false:F.some(row=>row.every((x,i)=>x===r[i])||row.every((x,i)=>x===-r[i]));
let minNZ=isZero?0:(isF?14:16);
let minY=0;ml.push([score,minNZ,isZero,isF,m,z])}
let mx=Math.max(...ml.map(x=>x[0]));return {s,raw:s.reduce((w,a)=>w+23*a*a,0),mx,n0:Math.max(...ml.map(x=>x[0]+x[1])),key:ml.filter(x=>x[0]+20>=mx).sort((a,b)=>b[0]-a[0])}});
for(let bits=0;bits<8;bits++){let eps=[1,...[0,1,2].map(i=>(bits>>i&1)?-1:1)],range=pr.map(([i,j])=>eps[i]===eps[j]?[2,9]:[-5,2]);for(let u=0;u<64;u++){let O=Array.from({length:4},(_,i)=>four.map(j=>i===j?23:0));pr.forEach(([i,j],k)=>O[i][j]=O[j][i]=eps[i]*eps[j]*range[k][u>>k&1]);let ok=true;
for(let {s,raw,mx,n0,key} of cut){let chg=Math.abs(s.reduce((r,a,i)=>r+a*eps[i],0)),norm=pr.reduce((r,[i,j])=>r+2*s[i]*s[j]*O[i][j],raw),lo=chg===1?21:11*chg; if(norm<(chg===0?n0:mx+lo)){ok=false;break}
if(chg===0){for(let [sc,,izz,isf,m,sg] of key){let w=norm-sc;if(w>18)break;let dots=O.map((row,i)=>row.reduce((z,x,j)=>z+x*s[j],0)-sg*7*masks[m].reduce((r,j)=>r+P[i][j],0));if(w===18||(w===0&&(!izz||dots.some(x=>x)))||(w===14&&!isf)||(w===16&&dots.some(x=>x))){ok=false;break}}if(!ok)break}}
if(!ok)continue;totalMats++;let h=[...F.map((r,i)=>[...r.map(x=>9*x),...four.map(k=>63*P[k][i])]),...four.map(i=>[...P[i].map(v=>63*v),...O[i].map((x,j)=>9*x-11*eps[i]*eps[j])])];if(!psdReal(h))continue;totalPsd++;ret.push([id,om,eps,O]);if(!example)example=[om,eps,O];
}}totalCuts++}
}
for(let id=0;id<charts.length;id++)solve(id,charts[id]);})();
const moms=[[0,[0,1,2,6],[1,1,1,1]],[2,[0,1,3,4],[1,1,1,1]],[2,[0,1,3,6],[1,1,1,1]],[7,[0,1,2,3],[1,1,1,1]],[7,[0,1,2,3],[-1,1,1,1]],[7,[0,1,2,6],[1,1,1,1]],[7,[0,1,2,7],[1,1,1,1]],[7,[0,2,3,4],[1,1,1,1]],[7,[0,2,5,6],[1,1,1,1]],[8,[0,1,2,4],[1,1,1,1]],[8,[0,2,3,4],[1,1,1,1]],[9,[0,1,2,6],[1,1,1,1]],[9,[0,1,2,8],[1,1,1,1]],[9,[0,2,3,5],[1,1,1,1]],[9,[0,2,3,8],[1,1,1,1]],[10,[0,1,5,8],[1,1,1,1]],[11,[0,1,4,5],[1,1,1,1]],[11,[1,2,3,4],[1,1,1,1]],[12,[0,1,2,5],[1,1,1,1]],[12,[0,1,3,6],[1,1,1,1]],[12,[0,1,4,5],[1,1,1,1]],[12,[0,1,4,7],[1,1,1,1]],[13,[0,1,2,3],[1,1,1,1]],[13,[0,1,2,3],[1,-1,1,1]],[13,[0,1,2,5],[1,1,1,1]],[13,[0,1,2,6],[1,1,1,1]],[13,[0,1,2,7],[1,1,1,1]],[13,[0,1,3,4],[1,1,1,1]],[13,[0,1,5,6],[1,1,1,1]],[13,[0,2,4,5],[1,1,1,1]],[13,[0,2,4,7],[1,1,1,1]],[13,[0,2,5,6],[1,1,1,1]],[13,[0,2,6,8],[1,1,1,1]],[13,[0,4,5,6],[1,1,1,1]]];
function colors(om,eps){
 assert(om.length===4&&new Set(om).size===4&&om.every(x=>x>=0));
 let neg=eps.filter(x=>x<0).length;assert([0,1,3].includes(neg));
 return Array.from({length:9},(_,i)=>{let k=om.indexOf(i);return k<0?0:neg>0&&eps[k]===(neg===1?-1:1)?2:1});
}
function adj(ch){let F=Array.from({length:9},()=>Array(9).fill(0)),u=0;for(let i=0;i<9;i++)for(let j=0;j<i;j++)F[i][j]=F[j][i]=Number(ch[u++]);return F}
function equiv(g,c,d){let a=adj(charts[g]),p=[],seen=new Set; function go(i){if(i===9)return true;for(let j=0;j<9;j++)if(!seen.has(j)&&c[i]===d[j]&&a[i].reduce((a,b)=>a+b)===a[j].reduce((a,b)=>a+b)&&p.every((x,k)=>a[k][i]===a[x][j])){p.push(j);seen.add(j);if(go(i+1))return true;seen.delete(j);p.pop()}return false}return go(0)}
let hit=new Set,norm=0,mix=0;
for(let [g,o,e,A]of ret){const c=colors(o,e);for(let i=0;i<4;i++)for(let j=0;j<4;j++)assert.equal(A[i][j],i===j?23:e[i]===e[j]?9:5);if(c.includes(2))mix++;else norm++;
 let matches=moms.map(([h,p,q],i)=>g===h&&equiv(g,c,colors(p,q))?i:-1).filter(i=>i>=0);assert.equal(matches.length,1);hit.add(matches[0]);}
assert.equal(ret.length,66);assert.equal(norm,63);assert.equal(mix,3);assert.equal(hit.size,34);console.log('PASS 16 balanced nine-Fano charts, 66 labels = 63 unanimous + 3 mixed, 34 inequivalent boards');
if(process.argv.includes('--json')) console.log(JSON.stringify({charts,mothers:moms}));
if(typeof __dirname!=="undefined"){const fs=require("node:fs"),p=require("node:path").join(__dirname,"boards.json");if(fs.existsSync(p))assert.deepEqual(JSON.parse(fs.readFileSync(p,"utf8")),{charts,mothers:moms});}
