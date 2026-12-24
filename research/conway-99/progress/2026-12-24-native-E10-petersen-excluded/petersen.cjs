const E=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)E.push([i,j]);const loud=E.map(([a,b])=>[1,4].includes(b-a));let K=[],V=[];
for(const [i,[a,b]] of E.entries())for(let [p,z] of [[1,1],[-1,-1],...(loud[i]?[[1,-1],[-1,1]]:[])]){let v=Array(5).fill(0);v[a]=p;v[b]=z;let h=(p+z)/2;K.push([i,p,z]);V.push([...v,...E.map(([i,j])=>v[i]+v[j]-h),...v.map(x=>x-h)])}
let profiles=[];function recpro(i,br,x){if(i==10){if(br.every(c=>c==6))profiles.push(x);return}let[a,b]=E[i];for(let k=0;k<=(loud[i]?4:2)&&br[a]+k<=6&&br[b]+k<=6;k++){let z=[...br];z[a]+=k;z[b]+=k;recpro(i+1,z,[...x,k])}}recpro(0,[0,0,0,0,0],[]);function orbit(x){let a=[];for(let r=0;r<5;r++)for(let s of [-1,1]){let z=Array(10);for(let i=0;i<10;i++){let [aa,b]=E[i].map(t=>(r+5+t*s)%5).sort((m,n)=>m-n);z[E.findIndex(([k,l])=>k==aa&&l==b)]=x[i]}a.push(z.join(''));a.push(z.map((v,i)=>(loud[i]?4:2)-v).join(''))}return a.sort()[0]}
const reps=[...new Set(profiles.map(orbit))].sort().map(s=>s.split('').map(Number));const mult=x=>K.map(([i,p,z])=>p!=z?1:p==1?x[i]:(loud[i]?4:2)-x[i]);
const G=V.map((v,i)=>V.map((w,j)=>v.slice(0,15).every((c,l)=>c*w[l]<=0)?j:-1).filter(k=>k>=0))
const pops=x=>{let z=0;for(;x;x&=x-1)z++;return z};
const C8=[53,77,83,106,154,166,169,212];const nb=Array(16);for(let i=0;i<8;i++)nb[i]=C8[i]<<8;for(let i=0;i<8;i++)nb[i+8]=C8.reduce((r,a,j)=>r+((a>>i&1)<<j),0);
const H16=[];for(let h=0;h<65536;h++){if(pops(h&255)!=4||pops(h>>8)!=4)continue;const e=C8.reduce((r,v,i)=>r+((h>>i&1)?pops(v&(h>>8)):0),0);if(![11,12].includes(e)||nb.some((v,i)=>pops(v&(h>>i&1?h:65535^h))>3))continue;H16.push(h)}
function key(r){return r.join(',')};let triPr=new Set();for(let a of H16)for(let b of H16)for(let c of H16){let rows=Array(16).fill(0);for(let i=0;i<16;i++)rows[(i>=8?8:0)+(a>>i&1)+2*(b>>i&1)+4*(c>>i&1)]++;triPr.add(key(rows));}
function partitions(i){let J=[0,1,2,3,4].filter(k=>k!=i);return J.slice(1).map(j=>E.findIndex(([a,b])=>a==J[0]&&b==j))}
function hist(x,i){let n=mult(x);let ts=partitions(i);let ans=Array(16).fill(0);for(let j=0;j<K.length;j++)if(V[j][i]){let bit=ts.reduce((r,k,l)=>r+((V[j][5+k]!=0)<<l),0);ans[bit+(V[j][i]>0?0:8)]+=n[j];}return ans;}
function failpr(x,i){return !triPr.has(key(hist(x,i)))}

const ok=reps.filter(x=>[0,1,2,3,4].every(i=>!failpr(x,i)));console.log("all signed multiplicity profiles, orbits, survivors",profiles.length,reps.length,ok.map(x=>x.join("")));
if(H16.length!==18||triPr.size!==299||profiles.length!==183||reps.length!==17||ok.length!==1||ok[0].join("")!=="2112211212")throw Error("profile census");
let n=mult(reps.at(-1)),S=[],ty=[];for(let j=0;j<30;j++)for(let c=0;c<n[j];c++){S.push(V[j]);ty.push(j);}
function getcores(i){
let ts=partitions(i), id=S.map((v,j)=>v[i]?j:-1).filter(j=>j>=0).sort((a,b)=>S[b][i]-S[a][i]||a-b),keys=id.map(j=>ts.reduce((r,k,l)=>r+((S[j][5+k]!=0)<<l),0)+(S[j][i]<0?8:0)),target=hist(reps.at(-1),i).join(','),out=new Map(),raw=0,forbid=0;
function cycle(M,core,keyL){if(M.length==16){
raw++;let b=id.map(()=>0);for(let r=0;r<16;r++)for(let s=0;s<16;s++)if(nb[M[r]]>>M[s]&1){if(!G[ty[id[r]]].includes(ty[id[s]])){forbid++;return}b[r]|=1<<s}
const k=b.join(',');if(!out.has(k))out.set(k,b);return}let p=M.length;
for(let j=0;j<16;j++)if(!M.includes(j)&&keyL[j]==keys[p])cycle([...M,j],core,keyL)}
for(let a of H16)for(let b of H16)for(let c of H16){let core=[a,b,c],l=Array.from({length:16},(_,j)=>(j>=8?8:0)+core.reduce((v,x,k)=>v+((x>>j&1)<<k),0)),hl=Array(16).fill(0);l.forEach(x=>hl[x]++);if(hl.join(',')!=target)continue;cycle([],core,l)}
console.log('core',i,raw,forbid,out.size);return {id,bs:[...out.values()]}}
const CO=Array.from({length:5},(_,i)=>getcores(i));
const worlds=CO.map(({id,bs})=>bs.map(b=>{
let val=Array(40).fill(0n),mask=Array(40).fill(0n);id.forEach((t,i)=>{for(let [j,u] of id.entries()){mask[t]|=1n<<BigInt(u);if(b[i]>>j&1)val[t]|=1n<<BigInt(u)}});
return {val,mask}}));
let nodes=[0,0,0,0,0,0],popsB=x=>{let n=0;for(;x;x&=x-1n)n++;return n},dense6=[];
function recJoin(pos,known,adj){nodes[pos]++;if(pos==5){dense6.push([known,adj]);return}for(let w of worlds[pos]){
if(adj.some((a,i)=>((a^w.val[i])&known[i]&w.mask[i])!==0n))continue;let A=adj.map((a,i)=>a|w.val[i]),K=known.map((a,i)=>a|w.mask[i]);let bad=false;for(let i=0;i<40&&!bad;i++)for(let j=0;j<i;j++)if(popsB(A[i]&A[j])>2-Number(A[i]>>BigInt(j)&1n)){bad=true;break}
if(!bad)recJoin(pos+1,K,A);}}
recJoin(0,Array(40).fill(0n),Array(40).fill(0n));console.log('physical joins',nodes);

if(CO.some(k=>k.bs.length!==32)||nodes.join(",")!=="1,32,1024,0,0,0")throw Error("physical cores");console.log("PASS: no actual balanced five-axis board");
