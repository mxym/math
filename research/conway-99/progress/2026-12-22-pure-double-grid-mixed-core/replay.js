function pc(x){x-=(x>>>1)&0x55555555;x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24;}
function ok(adj){
 for(let i=0;i<adj.length;i++)for(let j=i+1;j<adj.length;j++) if(pc(adj[i]&adj[j])+((adj[i]>>>j)&1)>2)return false;
 return true;
}
function remask(mask,p) {
 let out=0;
 while(mask){let i=31-Math.clz32(mask&-mask);mask^=1<<i;out|=1<<p[i]}
 return out;
}

function dbase(r,s){
 let adj=new Int32Array(28);
 function add(i,j){adj[i]|=1<<j;adj[j]|=1<<i;}
 for(let k=0;k<16;k+=2)add(k,k+1);
 // signs: A1=0..3, B1=4..7, A2=8..11, B2=12..15
 for(let u=0;u<2;u++)for(let v=0;v<2;v++)
  for(let k=0;k<2;k++){add(2*u+k,12+2*v+(k^(u*v*r)));add(4+2*u+k,8+2*v+(k^(u*v*s)));}
 return adj;
}
function deck(adj,X,Y){
 let count=[2,2,2,2]; 
 for(let k of Y){
    let a=+(!!(adj[k]>>(X+1)&1)),b=+(!!(adj[k]>>(X+3)&1));
    count[2*a+b]--;
 }
 let L=[3<<X,12<<X];
 for(let k=0;k<4;k++)for(let n=0;n<count[k];n++)L.push((1<<(X+(k>>1)))|(1<<(X+2+(k&1))));
 return L;
}
function dvisit(r,s,cb){
 let a=dbase(r,s),stats=[0,0,0,0];
 function place(t,X,steps){
 if(t===2){stats[3]++;cb(a);return;}
 const orig=t?22:16;
 let X1=t?0:4, X2=t?8:12, Y1=t?[12,13,14,15]:[8,9,10,11],Y2=t?[4,5,6,7]:[0,1,2,3];
 let L=deck(a,X1,Y1),R=deck(a,X2,Y2);
 let used=0,labels=Array(6).fill(0);
 function dfs(k){
  if(k===6){stats[t]++;place(t+1);return;}
  let seen=new Set();
  for(let j=0;j<6;j++)if(!(used>>j&1)&&!seen.has(R[j])){
   seen.add(R[j]);
   if(k<2&&j<2)continue;
   if(k>0&&L[k]===L[k-1]&&labels[k-1]>R[j])continue;
   let n=L[k]|R[j],ind=orig+k;
   a[ind]=n;let cur=n;
   while(cur){let b=cur&-cur;cur^=b;a[31-Math.clz32(b)]|=1<<ind}
   if(ok(a)){used|=1<<j;labels[k]=R[j];dfs(k+1);used^=1<<j;}
   cur=n;while(cur){let b=cur&-cur;cur^=b;a[31-Math.clz32(b)]^=1<<ind}a[ind]=0;
  }
 }
 dfs(0);
 }
 place(0);
 return stats;
}

function dSym(r,s,swapAll=false){
 const base=dbase(r,s),A=[],P=[];
 for(let flip=0;flip<2;flip++)for(let a=0;a<2;a++)for(let b=0;b<2;b++)P.push([2*flip+a,2*flip+(a^1),2*(1^flip)+b,2*(1^flip)+(b^1)]);
 for(let p of P)for(let q of P)for(let x of P)for(let y of P)for(let sw of [0,1]) {
   let a=[p,q,x,y].flatMap((l,i)=>l.map(j=>4*(i^(sw?2:0))+j));
   if(base.slice(0,16).some((m,i)=>remask(m,a)!==base[a[i]]))continue;
   A.push(a);
 }
 return A;
}
function dorbs(r,s,cb) {
 let S=dSym(r,s),seen=new Set(),c=0;
 dvisit(r,s,a=>{
   let K=Array.from(a.slice(16)).sort((x,y)=>x-y).join(",");
   if(seen.has(K))return;
   for(let p of S) {
     let k=Array.from(a.slice(16),m=>remask(m,p)).sort((x,y)=>x-y).join(",");
     seen.add(k);
   }
   cb(a,++c);
 });
 console.error("orbits",r,s,S.length,c,seen.size)
}

function directD(a){
 let rem=Array.from({length:28},(_,i)=>Array.from({length:28},(_,j)=>i===j?-1:2-((a[i]>>j)&1)-pc(a[i]&a[j])));
 function ok4(m){for(let i=0;i<16;i++)if(m>>i&1)for(let j=i+1;j<16;j++)if((m>>j&1)&&rem[i][j]<=0)return false;return true;}
 let V=[];
 for(let i=0;i<8;i++)for(let j=8;j<16;j++)if((a[i]>>j&1)&&rem[i][j]===1){
   let m=(1<<i)|(1<<j),U=[];
   for(let x=(i<4?4:0);x<(i<4?8:4);x++)for(let y=(j<12?12:8);y<(j<12?16:12);y++){
     let q=m|(1<<x)|(1<<y);if(ok4(q))U.push(q);
   }
   if(!U.length)return {old:[[i,j]],forced:0};
   V.push({p:[i,j],U,I:U.reduce((r,d)=>r&d,0xffff)});
 }
 for(let n=0;n<V.length;n++)for(let m=n+1;m<V.length;m++){
   let u=V[n],v=V[m];if(u.U.some(x=>v.U.includes(x)))continue;
   let C=u.I&v.I;
   for(let i=0;i<16;i++)if(C>>i&1)for(let j=i+1;j<16;j++)if((C>>j&1)&&rem[i][j]<2)return {old:[u.p,v.p],forced:[i,j]};
 }
 return null;
}

function capD(a){
 let rem=Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>i===j?-1:2-((a[i]>>j)&1)-pc(a[i]&a[j])));
 let lhs=[],rhs=[];
 for(let i=0;i<4;i++)for(let j=12;j<16;j++){
  if(a[i]>>j&1){if(rem[i][j]!==1)return {pre:"cap"};lhs.push([i,j]);}
  else if(rem[i][j]!==0)return {pre:"nonedge"};
 }
 for(let i=4;i<8;i++)for(let j=8;j<12;j++){
  if(a[i]>>j&1){if(rem[i][j]!==1)return {pre:"cap"};rhs.push([i,j]);}
  else if(rem[i][j]!==0)return {pre:"nonedge"};
 }
 if(lhs.length!==8||rhs.length!==8)throw Error("8+8")
 const weights=(i,j)=>[[i[0],j[0]],[i[0],j[1]],[j[0],i[1]],[j[1],i[1]]];
 let links=lhs.map(i=>rhs.map((j,k)=>[weights(i,j),k]).filter(([S,k])=>S.every(([i,j])=>rem[i][j]>0)));
 if(links.some(l=>l.length===0))return {pre:"no link"}
 let sol=0,rows=[],Sols=[];;
 function dfs(k,used){
  if(k===8){
   for(let x=0;x<4;x++)for(let y=8;y<12;y++)if(rem[x][y]!==0)return;
   for(let x=4;x<8;x++)for(let y=12;y<16;y++)if(rem[x][y]!==0)return;
   sol++;Sols.push(rows.slice());return;
  }
  for(let [S,j] of links[k])if(!((used>>j)&1)&&S.every(([u,v])=>rem[u][v]>0)){
     for(let [u,v] of S)rem[u][v]--;
     rows.push((1<<lhs[k][0])|(1<<lhs[k][1])|(1<<rhs[j][0])|(1<<rhs[j][1])); dfs(k+1,used|(1<<j));rows.pop();
     for(let [u,v] of S)rem[u][v]++;
  }
 }
 dfs(0,0);
 return {pre:"dfs",sol,Sols};
}

for (let [r,s] of [[0,0],[0,1],[1,0],[1,1]]) {
  let c=0,d=0,wives=0, witness=[], surviving=[];
  dorbs(r,s,(a,i)=>{
    c++;
    let h=directD(a),j=capD(a);
    if(h){d++;witness.push([i,h]);}
    if(j.sol){wives+=j.sol;surviving.push([i,j.sol]);}
  });
  const expected = (r===0&&s===0)?[0,0,0,0]:(r!==s)?[2,2,0,0]:[175,153,22,32];
  const actual=[c,d,surviving.length,wives];
  if(JSON.stringify(actual)!==JSON.stringify(expected))throw Error(JSON.stringify({r,s,actual,expected}));
  console.log(JSON.stringify({r,s,actual, mixedWitness:r!==s?witness:[], surviving}));
}
