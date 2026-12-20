'use strict';
// Five labelled V-squares. Vertex tags are nonempty subsets of the five squares.
// No mathematical library or graph-isomorphism package is used.
const assert = x => {if(!x) throw Error('failed assertion');};
const pop = x => {let c=0;while(x){x&=x-1;c++;}return c;};
const W=[0,124,134,0,40,210], lim=872, tags=[];
for(let s=1;s<32;s++)if(pop(s)>=2)tags.push(s);
tags.sort((a,b)=>pop(b)-pop(a));
const labels=[],size=Array(5).fill(0),profiles=new Map();
let smallTables=0, embeddings=0;
function can(s) {
  for(let i=0;i<5;i++)if((s>>i)&1){
    if(size[i]===4)return false;
    for(let j=0;j<i;j++)if((s>>j)&1){
      let used=0;for(const t of labels)if((t>>i)&(t>>j)&1)used++;
      if(used===2)return false;
    }
  }
  return true;
}
function graphOK(A){
  for(let i=0;i<A.length;i++)for(let j=0;j<i;j++)
    if(pop(A[i]&A[j])>2-((A[i]>>j)&1))return false;
  return true;
}
function squares(k,base) {
  if(base>lim)return;
  if(k<tags.length){
    const s=tags[k];
    squares(k+1,base);
    let taken=0;
    while(can(s)){
      labels.push(s);taken++;
      for(let i=0;i<5;i++)size[i]+=(s>>i)&1;
      squares(k+1,base+taken*W[pop(s)]);
    }
    while(taken-->0){
      labels.pop();for(let i=0;i<5;i++)size[i]-=(s>>i)&1;
    }
    return;
  }
  const vs=labels.slice();let c=base;
  for(let i=0;i<5;i++)for(let j=size[i];j<4;j++){vs.push(1<<i);c+=W[1];}
  if(c>lim)return;
  smallTables++;
  const n=vs.length, zero=()=>Array(n).fill(0);
  const faces=Array.from({length:5},(_,i)=>vs.map((s,j)=>(s>>i)&1?j:-1).filter(j=>j>=0));
  orders(0,zero(),zero(),[]);
  function orders(i,A,forbid,O){
    if(i<5){
      const [a,b,c,d]=faces[i];
      for(const f of [[a,b,c,d],[a,b,d,c],[a,c,b,d]]){
        const G=A.slice(),Z=forbid.slice();let ok=true;
        for(let j=0;j<4;j++){
          const x=f[j],y=f[(j+1)%4],w=f[(j+2)%4];
          if(((G[x]>>w)&1)||((Z[x]>>y)&1)){ok=false;break;}
          G[x]|=1<<y;G[y]|=1<<x;Z[x]|=1<<w;Z[w]|=1<<x;
        }
        if(ok&&graphOK(G))orders(i+1,G,Z,O.concat([f]));
      }
      return;
    }
    const nu=Array.from({length:n},zero);
    for(const f of O)for(let i=0;i<4;i++){
      const x=f[i],y=f[(i+1)%4];nu[x][y]++;nu[y][x]++;
    }
    let cost=0;const triples=[];
    for(let x=0;x<n;x++){
      const v=pop(vs[x]),deg=pop(A[x]),mx=Math.max(...nu[x]);let w=W[v];
      let summed=mx;
      for(let a=0;a<n;a++)for(let b=0;b<a;b++)
        if(nu[x][a]&&nu[x][b]&&((A[a]>>b)&1))summed=Math.max(summed,nu[x][a]+nu[x][b]);
      if(v===2){
        if(mx===2 && summed>2)return;
        // If the two single V neighbours are mates, both faces use the
        // same pair of unsigned axes (the repeated side and this mate axis).
        if(mx===2){
          const u=nu[x].map((d,i)=>d===1?i:-1).filter(i=>i>=0);
          if(u.length!==2 || ((A[u[0]]>>u[1])&1))return;
        } else if(deg===4)w=248;
      }
      if(v===3){
        if(mx>2 || summed>=3)w=282;
        else if(deg===3){w=0;triples.push(x);}
        else if(deg===4)w=114;
        else w=138;
      }
      cost+=w;
    }
    if(cost>lim)return;
    // Every actual extra internal edge must pass graphOK when inserted
    // alone into the mandatory graph and cannot be a square diagonal.
    const poss=A.slice();
    for(let x=0;x<n;x++)for(let y=0;y<x;y++){
      if(((A[x]|forbid[x])>>y)&1)continue;
      const G=A.slice();G[x]|=1<<y;G[y]|=1<<x;
      if(graphOK(G)){poss[x]|=1<<y;poss[y]|=1<<x;}
    }
    const external=triples.map(x=>nu[x].filter((mult,j)=>mult===2 && !(poss[x]&poss[j])).length).sort();
    if(cost===536) {
      assert(n===8 && A.every(m=>pop(m)===3) && A.every((m,i)=>m===poss[i]));
      const color=Array(n).fill(-1),q=[0];color[0]=0;
      while(q.length){const x=q.pop();for(let j=0;j<n;j++)if((A[x]>>j)&1){
        if(color[j]<0){color[j]=1-color[x];q.push(j);}else assert(color[j]!==color[x]);
      }}
      assert(color.every(x=>x>=0)); // cubic connected bipartite on 8 => cube
    }
    const key=[cost,n,external.join('')].join(':');
    profiles.set(key,1+(profiles.get(key)||0));embeddings++;
  }
}
squares(0,0);
console.log('low tables',smallTables,'marked embeddings',embeddings,[...profiles]);
assert(profiles.size===2 && profiles.get('536:8:3333')===15 && profiles.get('764:9:223')===60);