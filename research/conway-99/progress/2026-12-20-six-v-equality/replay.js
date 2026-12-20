const bit=n=>n?1+bit(n&(n-1)):0;
const n=8,G=Array(n).fill(0),all=[];const edges=(a,b)=>{G[a]^=1<<b;G[b]^=1<<a;};
for(const [a,b] of [[0,1],[1,2],[2,3],[0,3]])edges(a,b);
for(let i=0;i<8;i++)for(let j=0;j<i;j++)if(i>=4)all.push([i,j]);
let ct=[0,0,0], hist={};
function leaf(){ if(Math.min(...G.map(bit))<3)return;ct[0]++;
let list=[],F=[];for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)for(let d=c+1;d<n;d++){let mask=1<<a|1<<b|1<<c|1<<d; if([a,b,c,d].every(i=>bit(G[i]&mask)===2))list.push(mask);}
if(list.length<6)return;ct[1]++;
let f=list.indexOf(15);if(f<0)return;list.splice(f,1);let vv=[1,1,1,1,0,0,0,0];
function choose(start,k){if(k==0){if(vv.every(x=>x==3)){ct[2]++;if (list.length!=5||G.some(g=>bit(g)!=3))throw Error("not six/cubic");let color=Array(8).fill(-1),q=[0];color[0]=0;for(let j=0;j<q.length;j++){let u=q[j];for(let a=0;a<8;a++)if(G[u]>>a&1){if(color[a]<0){color[a]=1-color[u];q.push(a);}else if(color[a]==color[u])throw Error("not bipartite");}}if(q.length!=8)throw Error("disconnected");let val=G.map(bit).sort().join("");hist[val]=(hist[val]||0)+1;}return;}for(let i=start;i+k<=list.length;i++){let m=list[i];if(vv.some((d,j)=>d>=3&&(m>>j&1)))continue;for(let j=0;j<8;j++)vv[j]+=m>>j&1;choose(i+1,k-1);for(let j=0;j<8;j++)vv[j]-=m>>j&1;}}
choose(0,5);}
function rec(i){if(i==all.length){leaf();return;}rec(i+1);const [a,b]=all[i];edges(a,b);let ok=true;for(let i=0;i<8&&ok;i++)for(let j=0;j<i;j++)if(bit(G[i]&G[j])>2-(G[i]>>j&1)){ok=false;break;} if(ok)rec(i+1);edges(a,b);}
rec(0);console.log(ct,hist);if(ct.join()!=[1344,24,24].join())throw Error('counts');