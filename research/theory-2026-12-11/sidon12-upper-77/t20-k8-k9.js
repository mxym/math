const DATA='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';
/* Pinned binary Sidon source atlas; see README.md for certification and exact digests. */

const zlib=require('node:zlib');
const lines=zlib.inflateRawSync(Buffer.from(DATA,'base64')).toString().trim().split(/\n/).map(s=>s.trim().split(/\s+/).map(Number));
const D=512,Z=1n,FULL=(1n<<512n)-1n;
const BIT=Array.from({length:1024},(_,i)=>1n<<BigInt(i)),ix=new Map(BIT.map((b,i)=>[b,i]));
const lo=s=>s&-s;
const each=(s,f)=>{while(s){let a=lo(s);s^=a;f(ix.get(a))}};
const short=(p,n)=>{while(p&&n>0){p^=lo(p);n--;}return n>0;};
const pc=s=>{let n=0;while(s){s^=lo(s);n++}return n};
const po=(p)=>{p^=p>>>8;p^=p>>>4;return (0x6996>>>(p&15))&1};
const SG=Array.from({length:1024},(_,i)=>Int8Array.from({length:1024},(_,j)=>1-2*po(i&j)));
function solve(C,loK=8,hiK=10){
 const L=C.filter(x=>x<512),R=C.filter(x=>x>=512).map(x=>x^512);
 if(L.length!==20||C.length!==30)throw C;
 let ban=1n; for(let P of [L,R])for(let i=0;i<P.length;i++)for(let j=0;j<i;j++)ban|=BIT[P[i]^P[j]];
 const allowed=Int8Array.from({length:512},(_,i)=>+(!(ban&BIT[i])));
 const aW=Int8Array.from({length:1024},(_,i)=>C.reduce((q,x)=>q+SG[x][i],0));
 const wL=Int8Array.from({length:512},(_,i)=>L.reduce((q,x)=>q+SG[x][i],0));
 let AU=new Set;for(let x of L)for(let y of R)AU.add(x^y);
 const hole=Array.from({length:512},(_,x)=>{let p=FULL;for(let y of AU)p^=BIT[x^y];return p;});
 const searchAdj=Array.from({length:512},(_,x)=>{let g=0n;for(let y=0;y<512;y++)if(allowed[x^y])g|=BIT[y];return g;});
 let entries=new Map(), counts=[],op=[];
 for(let K=loK;K<=hiK;K++){
  let nodes=0, leaves=0, both=0,tailsteps=0,legal=0,graph=searchAdj.slice(),A=[],B=[],goal=16-K,cap=K===10?10:14,t0=Date.now();
  const v=sum=>sum===0?0:sum;
  const workR=(p,need,ud)=>{
   tailsteps++; if(!need){
    both++;let pts=[...A,...B.map(x=>512+x)];
    for(let u=1;u<1024;u++){
     let w=0;for(let y of pts)w+=SG[y][u];
     if(Math.abs(w)+Math.abs(aW[u])>14)return;
    }
    let d=0n;for(let i=0;i<pts.length;i++)for(let j=0;j<i;j++)d|=BIT[pts[i]^pts[j]];
    if(pc(d)!==120)throw 'double';
    if((d&ban)!==0n)throw 'bad';
    legal++;if(!entries.has(d))entries.set(d,pts);
    return;
   }
   while(p){
    if(short(p,need))break;
    const v=lo(p),x=ix.get(v);p^=v;let d=ud,ok=true;
    for(let y of B){const b=BIT[x^y]; if(d&b){ok=false;break}d|=b;}
    if(!ok)continue;
    let nP=0n;each(p,z=>{if((BIT[x^z]&d)!==0n)return;for(let y of B)if((BIT[y^z]&d)!==0n)return;nP|=BIT[z]});
    B.push(x);workR(nP,need-1,d);B.pop();
   }
  };
  const dfs=(p,left,hp,reg,dif)=>{
   nodes++;
   if(!left){leaves++;if(A[1]!==0){
     let tx=A.map(x=>x^A[1]).sort((a,b)=>a-b);let ys=[...A].sort((a,b)=>a-b);
     for(let i=0;i<ys.length;i++)if(ys[i]!==tx[i]){if(ys[i]>tx[i])return;else break;}
    }
    workR(hp,goal,ban|dif);return;}
   if(!p||short(p,left)||short(hp,goal))return;
   const Ls=[],cs=[];let av=p,color=0;
   while(av){
    color++;let q=av;
    while(q){
     let b=lo(q),x=ix.get(b);av^=b;q^=b;q&=~graph[x];
     Ls.push(x);cs.push(color)
    }
   }
   for(let i=Ls.length-1;i>=0;i--){
    if(cs[i]<left)return;
    const x=Ls[i],bit=BIT[x];p^=bit;
    let nh=hp&hole[x];if(short(nh,goal))continue;
    let r=new Int8Array(512),ok=true,thr=left-1;
    for(let j=1;j<512;j++){r[j]=reg[j]+SG[x][j];if(Math.abs(r[j])+Math.abs(wL[j])>cap+thr){ok=false;break;}}
    if(!ok)continue;
    let q=p&graph[x],diff=dif;
    for(let j=0;j<A.length;j++){
     diff|=BIT[x^A[j]];
     for(let k=0;k<j;k++)q&=~BIT[x^A[j]^A[k]];
    }
    A.push(x);dfs(q,left-1,nh,r,diff);A.pop();
   }
  };
  for(let d=1;d<512;d++)if(allowed[d]){
   let p=graph[d]&~((1n<<BigInt(d+1))-1n)&~ban;
   if(p){
    let h=hole[0]&hole[d],reg=new Int8Array(512),ok=true;
    for(let j=1;j<512;j++){reg[j]=1+SG[d][j];if(Math.abs(reg[j])+Math.abs(wL[j])>cap+K-2){ok=false;break;}}
    if(ok){A=[0,d];dfs(p,K-2,h,reg,BIT[d]);}
   }
   for(let x=d+1;x<512;x++){let y=x^d;if(y>d)graph[x]&=~BIT[y];}
  }
  counts.push({K,nodes,leaves,both,tailsteps,legal,ms:Date.now()-t0,entries:entries.size});
 }
 let v=[...entries.keys()], triangle=false;
 for(let i=0;i<v.length&&!triangle;i++)for(let j=0;j<i&&!triangle;j++)if(!(v[i]&v[j]))for(let k=0;k<j&&!triangle;k++)if(!((v[i]|v[j])&v[k]))triangle=[entries.get(v[i]),entries.get(v[j]),entries.get(v[k])];
 return {counts,triangle};
}
const k0=Number(process.env.K0||8),k1=Number(process.env.K1||10);
const start=Number(process.env.START||0),limit=Number(process.env.LIMIT||1);
for(let i=start;i<start+limit;i++)console.log(i,JSON.stringify(solve(lines[i],k0,k1)));
