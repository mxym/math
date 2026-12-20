function perm(z){return z.length?z.flatMap((x,i)=>perm(z.filter((_,j)=>j!==i)).map(a=>[x,...a])):[[]]}
const ps=perm([0,1,2,3]), ms=[[1,0,3,2],[2,3,0,1],[3,2,1,0]],axis=perm([0,1,2]);
function g(i,j,p){let G=Array.from({length:12},()=>new Set());let e=(s,t)=>{G[s].add(t);G[t].add(s)};
for(let k=0;k<4;k++){e(k,ms[0][k]);e(4+k,4+ms[i][k]);e(8+k,8+ms[j][k]);e(k,k+4);e(k+4,k+8);e(k+8,p[k])}return G}
function cn(G,i,j){return [...G[i]].filter(z=>G[j].has(z)).length}
function code(G){let K;for(let[a,b,c]of axis)for(let o of ps){let t=o.map(i=>4*a+i),s=t.map(i=>[...G[i]].find(j=>Math.floor(j/4)===b)),u=s.map(i=>[...G[i]].find(j=>Math.floor(j/4)===c)),p=[...t,...s,...u],v='';for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)v+=G[p[i]].has(p[j])?'1':'0';if(!K||v<K)K=v}return K}
function det(G){let a=G.slice(0,11).map((v,i)=>Array.from({length:11},(_,j)=>BigInt(i===j?3:(v.has(j)?-1:0))));let k0=1n;for(let j=0;j<10;j++){let k=a[j][j];if(!k)throw 'SPD';for(let i=j+1;i<=10;i++)for(let s=j+1;s<=10;s++)a[i][s]=(a[i][s]*k-a[i][j]*a[j][s])/k0;k0=k}return Number(a[10][10])}
let bad=[code(g(0,0,[0,2,1,3])),code(g(0,1,[0,1,2,3]))],H=new Map;
for(let i=0;i<3;i++)for(let j=0;j<3;j++)for(let p of ps){let G=g(i,j,p),st=[0],v=new Set(st);while(st.length){let h=st.pop();for(let x of G[h])if(!v.has(x)){st.push(x);v.add(x)}}if(v.size!==12)continue;
if(G.some((_,k)=>G.some((_,l)=>l>k&&cn(G,k,l)+Number(G[k].has(l))+Number(Math.floor(k/4)===Math.floor(l/4))>2)))continue;let k=code(G);if(bad.includes(k)||H.has(k))continue;let t=det(G);H.set(k,[i,j,p.join(''),t,t%7])}
console.log(JSON.stringify([...H.values()]));for(let [i,j,p,t,r]of H.values()){let G=g(i,j,[...p].map(Number)),m=5;for(let mask=1;mask<(1<<11);mask++){let b=0;for(let u=0;u<12;u++)if(mask>>u&1)for(let v of G[u])if(!(mask>>v&1))b++;m=Math.min(m,b)}console.log(i,j,p,t,r,m)}