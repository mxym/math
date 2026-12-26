function ba(G){
 const n=G.length;let best=0,counts=Array(n+1).fill(0),ks=[];for(let a=0;a<n;a++){
 const pool=[];for(let i=a+1;i<n;i++)pool.push(i);
 function go(p,ss){counts[ss.length]++;if(ss.length>best){best=ss.length;ks=[ss]}else if(ss.length==best)ks.push(ss);
  for(let j=0;j<p.length;j++){let u=p[j],nx=[];for(let h=j+1;h<p.length;h++){let v=p[h];if(G[a][u]*G[a][v]*G[u][v]>0)nx.push(v)}go(nx,[...ss,u])}}
 go(pool,[a]);
 }return [best,counts[best],ks]
}function perm(z){return z.length?z.flatMap((v,i)=>perm([...z.slice(0,i),...z.slice(i+1)]).map(a=>[v,...a])):[[]]} const mod=x=>(x%7+7)%7,inv=[0,1,4,5,2,3,6],Q=perm([0,1,2,3,4]);let uniq=new Map();const orders=Q;const pat=M=>{let sc=0;for(let i=0;i<5;i++)for(let j=0;j<i;j++)sc=sc*4+[1,-1,2,-2].indexOf(M[i][j]);return sc};for(let edge of (()=>{let rr=new Set(),out=[];for(let n=0;n<1024;n++){let E=[],k=0;for(let i=1;i<5;i++)for(let j=0;j<i;j++,k++)if(n>>k&1)E.push([j,i]);if(E.length>2)continue;let key=Math.min(...Q.map(pi=>E.reduce((a,[i,j])=>{let u=Math.max(pi[i],pi[j]),v=Math.min(pi[i],pi[j]);return a+(1<<(u*(u-1)/2+v))},0)));if(!rr.has(key)){rr.add(key);out.push(E)}}return out})())for(let m=0;m<64;m++){let x=0,G=Array.from({length:5},()=>Array(5).fill(0));for(let i=0;i<5;i++)for(let j=0;j<i;j++){let s=(j==0?1:m>>x++&1?-1:1)*(edge.some(([x,y])=>x==j&&y==i)?2:1);G[i][j]=G[j][i]=s}let s2=0,skip=false;for(let i=0;i<5;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++){let v=[G[i][j],G[j][k],G[k][i]];if(v[0]*v[1]*v[2]<0&&v.filter(t=>Math.abs(t)==2).length==1)skip=true}if(skip)continue;let v=Infinity,M;for(let pi of Q){let z=pi.map((u,i)=>pi.map((v,j)=>i==j?0:G[u][v]*Math.sign(G[u][pi[0]]||1)*Math.sign(G[v][pi[0]]||1)));let t=pat(z);if(t<v){v=t;M=z}}uniq.set(v,M)}
function invert(M){let Z=M.map((r,i)=>[...r,...M.map((_,j)=>+(i==j))]),det=1;for(let i=0;i<M.length;i++){let j=Z.findIndex((r,j)=>j>=i&&mod(r[i]));if(j<0)return null;if(i!=j){[Z[i],Z[j]]=[Z[j],Z[i]];det=-det}let a=mod(Z[i][i]);det=mod(det*a);Z[i]=Z[i].map(u=>mod(u*inv[a]));for(let j=0;j<M.length;j++)if(i!=j){let b=Z[j][i];Z[j]=Z[j].map((u,k)=>mod(u-b*Z[i][k]))}}return [Z.map(z=>z.slice(M.length)),det]};
const N=8,which=-1,cap=6,signed=[100,1,2,100,100,-2,-1];let total=0, stats={},graphs=new Set(),rows=[];
function psdReal(G){let a=G.map(r=>r.map(x=>BigInt(x))),p=1n;for(let i=0;i<a.length;i++){let d=a[i][i];if(d<0n)return false;if(!d){if(a[i].slice(i+1).some(x=>x))return false;continue}for(let u=i+1;u<a.length;u++)for(let v=u;v<a.length;v++){let t=d*a[u][v]-a[u][i]*a[v][i];if(t%p)throw Error('noninteger LDL');a[u][v]=a[v][u]=t/p}p=d}return true}
const bad=(a,b,c)=>a*b*c<0&&((Math.abs(a)==2)+(Math.abs(b)==2)+(Math.abs(c)==2)==1);function goBoard(ca,C,J,lambda,pin,idZ){let C0=pin?Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i==j?0:(i<C.length&&j<C.length?C[i][j]:pin[0][i==C.length?j:i]))):C;const fee=C0.reduce((s,row,i)=>s+row.slice(0,i).filter(x=>Math.abs(x)===2).length,0);
const k=C.length,R=6-k,ps=[];const A1=[1,2],All=[1,-1,2,-2];function gen(z){if(z.length===k){let c0=Array.from({length:k},(_,j)=>mod(z.reduce((s,x,i)=>s+x*J[i][j],0)));for(let q=0;q<7;q++)for(let t=0;t<(R===2?7:1);t++){let dot=(r,z2,w)=>mod(c0.reduce((s,x,i)=>s+x*r[i],0)+(R==1?lambda*q*z2:q*z2+lambda*t*w));if(dot(z,q,t))continue;let ah=[...z];if(pin){let z0=signed[dot(pin[0],pin[1],pin[2])];if(Math.abs(z0)>2)continue;ah.push(z0)}if(ah.some((v,i)=>ah.slice(0,i).some((w,j)=>bad(v,w,C0[i][j]))))continue;let cost=ah.filter(x=>Math.abs(x)==2).length;ps.push([z,c0,q,t,cost,ah])}return}for(let a of (z.length?All:A1))gen([...z,a]);}gen([]);
let n=ps.length,D=ps.map(([v,w,i,j])=>Int8Array.from(ps.map(([v1,w1,q,t])=>signed[mod(w.reduce((s,a,h)=>s+a*v1[h],0)+(R==1?lambda*i*q:i*q+lambda*j*t))])));
for(let u=0;u<n;u++)for(let v=0;v<u;v++)if(Math.abs(D[u][v])<=2&&ps[u][5].some((x,i)=>bad(x,ps[v][5][i],D[u][v])))D[u][v]=D[v][u]=100;
// int8 sentinel 100
let nodes=0,legal=0,sig=0,yes=0,witness, hist={};let begin=Date.now();
function visit(pool,sel,m){nodes++;let r=N-5-sel.length;if(r===0){legal++;let ix=Array.from({length:N},(_,i)=>i);let f=ix.map(i=>ix.map(j=>i===j?7:i<5&&j<5?C0[i][j]:i<5?ps[sel[j-5]][5][i]:j<5?ps[sel[i-5]][5][j]:D[sel[i-5]][sel[j-5]]));if(!psdReal(f))return;sig++;if(!psdReal(f.map((z,i)=>z.map((s,l)=>i==l?35:Math.abs(s)==1?-1:-10))))return;yes++;let [best,bc]=ba(f),bad2=false,bad3=false;for(let i=0;i<N;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++){let v=[f[i][j],f[j][k],f[k][i]];if(v[0]*v[1]*v[2]<0){let h=v.filter(x=>Math.abs(x)===2).length;if(h===2)bad2=true;if(h===3)bad3=true}}let key=[m,best,+bad2,+bad3].join(',');stats[key]=(stats[key]??0)+1;if(!bad3)graphs.add(f.map((z,i)=>z.slice(0,i).map(v=>'abcd'[[1,-1,2,-2].indexOf(v)]).join('')).join(''));hist[m]=(hist[m]??0)+1;if(!witness)witness=[sel,m];return}
if(pool.length<r)return;
let freq=new Int32Array(N+5);for(let s of pool)freq[s[1]]++;let lo=m,ct=r;for(let i=0;ct&&i<freq.length;i++){let take=Math.min(ct,freq[i]);lo+=i*take;ct-=take}if(lo>cap)return;
for(let j=0;j<=pool.length-r;j++){let [u,v]=pool[j];if(m+v>cap)continue;let nxt=[];for(let t=j+1;t<pool.length;t++){let [z,x]=pool[t],c=Math.abs(D[u][z]);if(c<3&&m+v+x+c-1<=cap&&!sel.some(h=>bad(D[h][u],D[h][z],D[u][z])))nxt.push([z,x+c-1])}visit(nxt,[...sel,u],m+v)}}
let start=ps.map((u,i)=>[i,u[4]]).sort((a,b)=>a[1]-b[1]||a[0]-b[0]);visit(start,[],fee);rows.push([ca,idZ,n,nodes,legal,sig,yes]);total+=yes
}
for(let [ca,g]of uniq){if(which>=0&&which!=ca)continue;let z=invert(g);if(z){let [J,d]=z;goBoard(ca,g,J,[1,2,4].includes(d)?1:3,null,-1)}else{let q=g.findIndex((_,h)=>invert(g.filter((_,j)=>j!=h).map(r=>r.filter((_,j)=>j!=h))));if(q==-1){throw Error('unexpected rank3');}let ix=[0,1,2,3,4].filter(h=>h!=q),C=ix.map(h=>ix.map(j=>g[h][j])),a=ix.map(h=>g[h][q]),[J,d]=invert(C),lambda=[1,2,4].includes(d)?1:3;
let zz=mod(a.reduce((s,v,i)=>s+v*J[i].reduce((s,w,j)=>s+w*a[j],0),0));let id=0;for(let u=0;u<7;u++)for(let v=0;v<7;v++)if(!mod(zz+u*u+lambda*v*v)){goBoard(ca,C,J,lambda,[a,u,v],id++);}}
}console.log('total',N,total,JSON.stringify(stats));
function dec(word){let g=Array.from({length:N},()=>Array(N).fill(7));for(let i=0,k=0;i<N;i++)for(let j=0;j<i;j++,k++)g[i][j]=g[j][i]=[1,-1,2,-2]['abcd'.indexOf(word[k])];return g}
function normalize(g,root){const st=g[root].map(Math.sign);return g.map((r,i)=>r.map((x,j)=>x*st[i]*st[j]))}
function canon(g){let best='z';for(let root=0;root<N;root++){
 let z=normalize(g,root),col=z.map((_,i)=>+(i===root));
 for(let t=0;t<4;t++){let v=z.map((r,i)=>col[i]+'|'+r.map((x,j)=>x+':'+col[j]).sort().join('.'));let vs=[...new Set(v)].sort();col=v.map(c=>vs.indexOf(c))}
 let order=[...new Set(col)].sort((a,b)=>a-b).map(x=>col.flatMap((c,i)=>c==x?[i]:[]));
 function rec(used,idx){if(idx==order.length){let w='';for(let i=0;i<N;i++)for(let j=0;j<i;j++)w+='abcd'[[1,-1,2,-2].indexOf(z[used[i]][used[j]])];if(w<best)best=w;return}
 for(let s of perm(order[idx]))rec([...used,...s],idx+1)}rec([],0)}return best}
let out=new Set();for(let w of graphs)out.add(canon(dec(w)));console.log('INPUT',graphs.size,'CLASS',out.size);console.log('CLASSES',JSON.stringify([...out].sort()))



const a=[...out].sort().map(w=>{const g=dec(w);const m=g.reduce((s,row,i)=>s+row.slice(0,i).filter(x=>Math.abs(x)==2).length,0), d=Math.max(...g.map(r=>r.filter(x=>Math.abs(x)==2).length));return [m,d,ba(g)[0]]});
if(graphs.size!==397 || a.length!==10 || a.some(([m,d,k])=>![0,2,4,6].includes(m)||(m===0&&k>4)||(m===4&&d>2)))throw Error('unexpected low-heavy census');
console.log('m,Delta,largest coherent subset',JSON.stringify(a));
for(const m of [0,2,4,6])console.log('G228 >=',2*m,'=> U-N <=',20+Math.floor((3138-247*2*m)/164));
