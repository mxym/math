
function pc(x){let c=0;while(x){x&=x-1;c++}return c}
const I=[0,1,2,3,4,5,6,7],Q=Array.from({length:256},(_,i)=>i).filter(m=>pc(m)==4),C=Array.from({length:256},(_,m)=>I.filter(i=>m>>i&1));
const pairs=[];for(let i of I)for(let j=i+1;j<8;j++)if(j>=4)pairs.push([i,j]);
let N=[10,5,10,5,0,0,0,0],hist=[{},{}],max=[0,0],ng=0,op=[null,null];

function compcheck(fam){
 let ar=Array(1<<fam.length).fill(0),full=ar.length-1,hh=0,cross=0;
 const sign=m=>fam.reduce((a,q,i)=>a+((m&q?1:0)<<i),0);
 for(let i=0;i<8;i++){let e=4-pc(N[i]);ar[sign(1<<i)]+=e;cross+=e;
 for(let j=i+1;j<8;j++)if(N[i]>>j&1){ar[sign((1<<i)+(1<<j))]++;hh++}}
 ar[0]+=22-cross-hh;
 let k=0;for(let j=0;j<ar.length/2;j++)k+=Math.min(ar[j],ar[full^j]);
 return k>=4
}

function evalg(){
 let q=Q.filter(m=>C[m].every(i=>pc(N[i]&m)==2));if(q.length<1)return;ng++;
 let ax=q.map(L=>q.map(R=>{
  let rem=L&~R,add=R&~L,U=L&R,n=pc(U),
      e=C[add].reduce((s,i)=>s+pc(add&N[i]),0)/2,cr=C[add].reduce((s,i)=>s+pc(rem&N[i]),0),
      nz=C[U].reduce((s,i)=>s+pc(U&N[i]),0)/2,k=n*(n-1)/2-nz;
  return 12+n+k-2*pc(add)-e+cr;
 }));
 for(let cond=0;cond<2;cond++){
  let ok=(i,j)=>ax[i][j]>=6&&ax[i][j]<=10&&(!cond||![8,10].includes(ax[i][j]));
  let win=[q[0]];
  function rec(k,L,c){if(!compcheck(c))return;if(c.length>win.length)win=[...c];while(L.length+c.length>win.length){let u=L.pop();rec(k+1,L.filter(v=>ok(u,v)),[...c,q[u]])}}
  rec(1,q.map((v,i)=>i).filter(i=>i&&ok(0,i)),[15]);
  hist[cond][win.length]=(hist[cond][win.length]||0)+1;
  if(win.length>max[cond]){max[cond]=win.length;op[cond]=[[...N],win]}
 }
}
function go(k,m){
 if(k===pairs.length){if(m>=10&&m<=16)evalg();return}
 if(m+pairs.length-k<10)return;go(k+1,m);
 let [i,j]=pairs[k];if(pc(N[i])<4&&pc(N[j])<4){N[i]^=1<<j;N[j]^=1<<i;go(k+1,m+1);N[i]^=1<<j;N[j]^=1<<i}
}
go(0,4);console.log(JSON.stringify({pairs:pairs.length,ng,max,hist,op}));
const want=[[4,3],[175681,241482,108024,13080],[327181,194190,16896]];require('node:assert/strict').deepEqual([max,Object.values(hist[0]),Object.values(hist[1])],want);require('node:assert/strict').equal(ng,538267);