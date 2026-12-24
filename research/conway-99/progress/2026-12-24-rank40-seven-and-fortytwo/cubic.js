
const assert=require('assert');const pc=n=>{let c=0;while(n){c++;n&=n-1}return c};
let total=0,allnodes=0,allsingle=0,last=[];
function check(B){const F=B[5],n=F.length,md=B[4],L=B[6],ma=Array(14);for(let[a,b]of md){ma[a]=b;ma[b]=a}
 const lu=[],T=[];for(let i=0;i<14;i++)for(let j=i+1;j<14;j++)if(ma[i]!==j){lu.push([i,j]);T.push((1<<i)|(1<<j))}
 const bs=Array.from({length:84},(_,i)=>1n<<BigInt(i)),P=[],N=[];
 for(let i=0;i<n;i++){P.push(T.flatMap((q,u)=>(F[i]&q)===q?[u]:[]));N.push(L[i].map(([a,b])=>T.indexOf((1<<a)|(1<<b))))}
 const pm=P.map(row=>row.reduce((s,i)=>s|bs[i],0n)),nm=N.map(row=>row.reduce((s,i)=>s|bs[i],0n));
 const W=F.map((s,i)=>T.map((m,k)=>((s&m)||(nm[i]&bs[k]))?0:-1)); const E=T.map(()=>T.map(()=>0)); const counts={nodes:0,join:0};const D=[];
 for(let f=0;f<n;f++){
  let ds=[],fcon=[]; for(let j=0;j<n;j++)if(j!==f){
   let m=pc(F[f]&F[j]);fcon.push([m,P[j],N[j],j])}
  let val=W[f].slice(),inc=Array.from({length:14},(_,t)=>T.flatMap((m,i)=>m>>t&1?[i]:[]));
  function rec(){
   counts.nodes++;
   for(let [m,A,C,j]of fcon){let p1=0,p2=0,n1=0,n2=0;for(let x of A){if(val[x]===1)p1++;if(val[x]!==0)p2++}for(let x of C){if(val[x]===1)n1++;if(val[x]!==0)n2++}
    const fits=(p,n)=>p>=p1&&p<=p2&&n>=n1&&n<=n2;
    if(!(m===0?fits(3,0):m===1?fits(1,1):fits(0,0)||fits(1,1)))return
   }
   let best=null,score=1e20,k0=0;
   for(let t=0;t<14;t++){
    let left=F[f]>>t&1?0:3,unk=[];
    for(let u of inc[t]){if(val[u]===1)left--;if(val[u]===-1)unk.push(u)}
    if(left<0||left>unk.length)return;
    if(unk.length){let c=1;for(let j=1;j<=left;j++)c=c*(unk.length+1-j)/j;if(c<score){best=unk;score=c;k0=left}}
   }
   if(!best){let a=0n;for(let u=0;u<84;u++)if(val[u]===1){a|=bs[u];for(let v=0;v<u;v++)if(val[v]===1&&E[u][v])return}ds.push(a);return}
   function choose(i,k){if(i===best.length){if(!k)rec();return}let u=best[i];if(best.length-i>k){val[u]=0;choose(i+1,k)}if(k){val[u]=1;choose(i+1,k-1)}val[u]=-1}
   choose(0,k0)
  }rec();D.push(ds);if(!ds.length)break
 }
 const pop=(v)=>{let s=0;while(v){v&=v-1n;++s}return s};
 function compatible(i,a,j,b){let m=pc(F[i]&F[j]),w=pop(a&b);if(m===0)return w===3;if(m===1)return w===2;let da=+(!!(a&pm[j])),db=+(!!(b&pm[i]));return da===db&&w===5*da}
 function join(Q){counts.join++;if(!Q.length)return true;Q.sort((a,b)=>a[1].length-b[1].length);let [v,A]=Q[0];if(!A.length)return false;for(let x of A){let R=Q.slice(1).map(([i,C])=>[i,C.filter(y=>compatible(v,x,i,y))]);if(R.every(t=>t[1].length)&&join(R))return true}return false}
 let live=D.length===n&&D.every(r=>r.length)&&join(D.map((r,i)=>[i,r]));
 if(live)throw Error('live blind chart '+B[3]);total++;allnodes+=counts.nodes;if(D.length===n&&D.every(r=>r.length))last.push([B[3],D.map(r=>r.length),counts.join]);else allsingle++;
}
require('readline').createInterface({input:process.stdin}).on('line',s=>check(JSON.parse(s))).on('close',()=>{console.log('PASS',total,allsingle,allnodes,JSON.stringify(last));assert.equal(total,156);assert.equal(allsingle,155);assert.equal(allnodes,4378407);assert.deepStrictEqual(last,[[77,[3,3,3,3,3,3,3,3],1]])});
