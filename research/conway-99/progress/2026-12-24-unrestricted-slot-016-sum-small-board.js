function pc(x){let c=0;while(x){x&=x-1;c++}return c}
const V=Array.from({length:16},(_,i)=>i),I=V.slice(0,8),T=Array.from({length:256},(_,i)=>i);
const N0=(()=>{let col=[53,77,83,106,154,166,169,212];return [...I.map(i=>col.reduce((s,m,j)=>s+((m>>i&1)<<(j+8)),0)),...col]})();
function subsets(s){let res=[];for(let a=s;;a=(a-1)&s){res.push(a);if(!a)return res}}
let Js=[];for(let j=0;j<8;j++)for(let k=j+1;k<8;k++)for(let t=8;t<16;t++){let J=(1<<j)|(1<<k)|(1<<t),a=pc(N0[t]&J);if(j!==0)continue;let C=pc(N0[j]&N0[k]);Js.push({J,a,C,j,k,t})}
function sameSide(A,B,sign,e){let L=V.filter(i=>i>>3===sign&&!(A.J>>i&1)),R=V.filter(i=>i>>3!==sign&&!(B.J>>i&1)),Jf=[A.j,A.k,A.t],Jh=[B.j,B.k,B.t];
let am=L.map(i=>Jf.reduce((s,u,l)=>s+((N0[i]>>u&1)<<Jh[l]),0)),bm=R.map(i=>Jh.reduce((s,u,l)=>s+((N0[i]>>u&1)<<Jf[l]),0));
let cells=[];for(let p=0;p<L.length;p++)for(let q=0;q<R.length;q++)cells.push([p,q]);let sols=[];
function rec(start,acc,rem){if(!rem){let HLA=0,HRB=0,Z=0,aa=new Set(),bb=new Set();for(let [i,k] of am.entries()){if(pc(k)===2){if(aa.has(k))return;aa.add(k);HLA|=1<<L[i]}if(k===0)Z++}for(let [i,k] of bm.entries()){if(pc(k)===2){if(bb.has(k))return;bb.add(k);HRB|=1<<R[i]}if(k===0)Z++}sols.push([Z,HLA,HRB]);return}
for(let it=start;it<cells.length;it++){let [i,j]=cells[it],ka=am[i]|1<<R[j],kb=bm[j]|1<<L[i];if(pc(ka)>2||pc(kb)>2)continue;
function legal(k){if(pc(k)<2)return true;let low=31-Math.clz32(k&-k),hi=31-Math.clz32(k^(k&-k));return pc(N0[low]&N0[hi])===1}
if(!legal(ka)||!legal(kb))continue;let a=am[i],b=bm[j];am[i]=ka;bm[j]=kb;rec(it+1,acc,rem-1);am[i]=a;bm[j]=b}}
rec(0,[],e);let out=new Map();for(let [z,a,b]of sols){let k=a*65536+b;if(!out.has(k)||out.get(k)[0]<z)out.set(k,[z,a,b])}return Array.from(out.values())}
function run(A,B,e){let s=[0,1].map(j=>sameSide(A,B,j,e));let best=-1;for(let [q,a,b] of s[0])for(let [t,c,d] of s[1])if(q+t>best&&V.every(i=>!(a>>i&1)||!(N0[i]&c))&&V.every(i=>!(b>>i&1)||!(N0[i]&d)))best=q+t;return [best,s[0].length,s[1].length]}
let col=N0.slice(8);for(let mask of col){let rot=((mask<<1)&255)|(mask>>>7);if(!col.includes(rot))throw Error('missing 8-cycle relabeling')}
let H={},best={},np={};for(let A of Js)for(let B of Js){if(A.a!==B.a||((N0[A.t]>>A.j&1)!==(N0[B.t]>>B.j&1)))continue;if(A.C+B.C>2+(A.a===2))continue;np[A.a]=(np[A.a]||0)+1;for(let e=0;e<=3;e++){let z=run(A,B,e);let k=[A.a,e];if(!H[k])H[k]={};H[k][z[0]]=(H[k][z[0]]||0)+1;best[k]=Math.max(best[k]??-1,z[0])}}let want=[[4,4,-1,-1],[8,8,6,2],[11,10,8,6]];for(let a=0;a<=2;a++)for(let k=0;k<4;k++)if(best[[a,k]]!==want[a][k])throw Error('uncertified price');console.log('PASS normalized pairs',np,'row maxima a=0,1,2 each e=0,1,2,3',want,'-1 means empty');
