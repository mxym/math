
const A=[0,1,2,4,8,16,32,64,15,51,85,106,128,150,172,216,225,255], P0=[0,41,196,250],P1=[0,52,194,250],P2=[0,29,206,250];
const set=new Set(A), C=Uint8Array.from({length:256},(_,x)=>+set.has(x));
let prefix=[[0]], basis=[];
for(let k=0;k<8;k++){
  let pre=prefix[k], avail=new Set(pre), b=-1, m=-1;
  for(let x of A)if(!avail.has(x)){let n=pre.reduce((t,y)=>t+C[x^y],0);if(n>m){m=n;b=x;}}
  if(b<0)throw Error('rank');basis.push(b);prefix.push([...pre,...pre.map(v=>v^b)]);
}
const req=prefix.map((f,i)=>f.slice(i?2**(i-1):0).map(v=>C[v]));
const grp=[];let shifts=[],total=[],nodecounts=[];
for(let p of A){
 let visited=0, nn=0, seen=new Uint8Array(256),mem=Uint8Array.from({length:256},(_,y)=>C[y^p]),vals=A.map(x=>x^p);
 let t=new Uint8Array(256);seen[0]=1;
 function dfs(j){
  visited++;
  if(j===8){
   const map=new Uint8Array(256);prefix[8].forEach((x,i)=>map[x]=t[i]);
   grp.push({p,map});nn++;return;
  }
  const m=1<<j;const R=req[j+1];
  for(let z of vals)if(!seen[z]){
   let ok=true;for(let i=0;i<m;i++)if(mem[t[i]^z]!==R[i]){ok=false;break;}
   if(!ok)continue;
   for(let i=0;i<m;i++){const y=t[i]^z;t[m+i]=y;seen[y]=1;}
   dfs(j+1);for(let i=0;i<m;i++)seen[t[m+i]]=0;
  }
 }
 dfs(0);nodecounts.push(visited);total.push(nn);
}
if(grp.length!==2448)throw Error('unexpected group');
function imageSupport(S){let d=[];for(let i=0;i<S.length;i++)for(let j=0;j<i;j++)d.push(S[i]^S[j]);return d.sort((a,b)=>a-b).join(',');}
const us=[P0,P1,P2];
const groups=us.map(U=>{const d=imageSupport(U);return grp.filter(g=>imageSupport(U.map(x=>g.map[x]))===d);});
console.log(JSON.stringify({basis,total,nodecounts,groups:groups.map(X=>X.length),groupdata:groups.map(g=>g.map(({p,map})=>[p,String.fromCharCode(...map)]))}));
