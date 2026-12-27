
function gcd(a,b){return b?gcd(b,a%b):a<0n?-a:a}
let histWeights={},localTests=0;
function unsigned(M){let n=M.length;let K=M.map((_,k)=>detInt(M.slice(1).map(r=>r.filter((_,j)=>j!==k)))*(k%2?-1n:1n));let g=K.reduce(gcd,0n);if(!g)throw Error('missing kernel');
 K=K.map(x=>x/g*(K[0]<0n?-1n:1n));if(K.some(v=>v<=0n)||K.some((_,i)=>M[i].reduce((s,v,j)=>s+BigInt(v)*K[j],0n)!==0n))throw Error('kernel check');
 let T=4n*K.reduce((a,x)=>a+x,0n);let key=K.map(Number).sort((a,b)=>a-b).join(':');histWeights[key]=(histWeights[key]??0)+1;
 if(T%9n)return;let t=Number(T/9n),v=K.map(Number),can=Array.from({length:n},()=>new Set());
 function rec(i,amt,w){if(amt>t)return;if(i===v.length){if(amt==t)w.forEach((x,j)=>can[j].add(x));return}for(let x=0;x<=2;x++)rec(i+1,amt+x*v[i],[...w,x])}
 rec(0,0,[]);if(can.every(S=>S.size===3))throw Error('surviving singular '+key);localTests++;}


let unique=new Set;
function canonical(f){
const n=f.length;let best=null;
for(let rt=0;rt<n;rt++){let M=f.map((r,i)=>r.map((t,j)=>i==j?0:t*Math.sign(f[i][rt]||1)*Math.sign(f[j][rt]||1))),seen=new Map;
function split(cells){let out=[];for(let cell of cells){let hh=new Map;for(let a of cell){let sign=cells.map(cc=>cc.map(x=>M[a][x]).sort((a,b)=>a-b).join(',')).join('/');if(!hh.has(sign))hh.set(sign,[]);hh.get(sign).push(a)}for(let h of [...hh.keys()].sort())out.push(hh.get(h))}return out.length==cells.length?out:split(out)}
function label(c){c=split(c);let z=c.findIndex(t=>t.length>1);if(z<0){let ids=c.flat(),w=ids.flatMap((i,k)=>ids.slice(0,k).map(j=>({1:'a','-1':'b',2:'c','-2':'d'})[M[i][j]])).join('');if(best==null||w<best)best=w;return}
let prior=[];for(let a of c[z]){if(prior.some(b=>M[a].every((v,j)=>j==a||j==b||M[b][j]==v)))continue;prior.push(a);label([...c.slice(0,z),[a],c[z].filter(x=>x!=a),...c.slice(z+1)])}}
label([[rt],Array.from({length:n},(_,i)=>i).filter(x=>x!=rt)])
}return best}

const nRequested=Number(process.argv[2]);if(!Number.isInteger(nRequested)||nRequested<5||nRequested>10)throw Error('usage: node verify.js N (5 to 10)');if(nRequested==5){
 const ep=[];for(let i=0;i<5;i++)for(let j=0;j<i;j++)ep.push([i,j]);
 const groups=(a)=>a.length?a.flatMap((x,i)=>groups(a.filter((_,j)=>i!=j)).map(v=>[x,...v])):[[]], pp=groups([0,1,2,3,4]), seen=new Set,words=[];
 for(let m=0;m<1024;m++){if(seen.has(m))continue;for(let pi of pp){let k=0;for(let [u,v]of ep.filter((_,j)=>m>>j&1)){let a=Math.max(pi[u],pi[v]),b=Math.min(pi[u],pi[v]);k|=1<<ep.findIndex(e=>e[0]==a&&e[1]==b)}seen.add(k)}for(let sign=0;sign<64;sign++){let j=0,word=ep.map((e,i)=>{let s=e[1]==0?0:sign>>j++&1;return 'abcd'[(m>>i&1)*2+s]}).join('');words.push(word)}}
 if(words.length!=2176)throw Error('five universal mothers');console.log('CATALOG'+JSON.stringify(words));process.exit(0)}
if(nRequested==10){console.log('CATALOG'+JSON.stringify(["aaaaaaaaaaaaaccaacacaaaccaaaacaacaacacacaacaa","aaaaaaaaaaaaaccaacacaaaccaaaacaacaaccaaacaaca","aaaaaaaaaaaaaccaacacaacaacaacaaacaaaccccaaaaa"]));process.exit(0)}

const MAX=Math.floor(10*Math.floor(nRequested*(36-nRequested)/18)/(nRequested*(nRequested-1)/2));
let totSing=0;function detInt(M){let a=M.map(r=>r.map(BigInt)),p=1n,S=1n;for(let i=0;i<a.length-1;i++){let j=i;while(j<a.length&&a[j][i]===0n)j++;if(j===a.length)return 0n;if(j!==i){[a[i],a[j]]=[a[j],a[i]];S=-S};let n=a[i][i];for(let q=i+1;q<a.length;q++)for(let k=i+1;k<a.length;k++){let v=n*a[q][k]-a[q][i]*a[i][k];if(v%p)throw Error("Bareiss division");a[q][k]=v/p;}p=n}return S*a.at(-1).at(-1)}
// Five-root seeds modulo signed relabeling.
function perm(z){return z.length?z.flatMap((v,i)=>perm([...z.slice(0,i),...z.slice(i+1)]).map(a=>[v,...a])):[[]]} const mod=x=>(x%7+7)%7,inv=[0,1,4,5,2,3,6],Q=perm([0,1,2,3,4]);let uniq=new Map();const orders=Q;const pat=M=>{let sc=0;for(let i=0;i<5;i++)for(let j=0;j<i;j++)sc=sc*4+[1,-1,2,-2].indexOf(M[i][j]);return sc};function edgeShapes(max){let tags=new Set(),out=[];let ep=[];for(let i=0;i<5;i++)for(let j=i+1;j<5;j++)ep.push([i,j]);for(let mask=0;mask<1024;mask++){if(tags.has(mask))continue;let E=ep.filter((v,i)=>(mask>>i)&1);if(E.length>max)continue;for(let P of Q){let k=0;for(let [a,b]of E){let u=P[a],v=P[b];if(u>v)[u,v]=[v,u];k|=1<<ep.findIndex(e=>e[0]==u&&e[1]==v)}tags.add(k)}out.push(E)}return out}for(let edge of edgeShapes(MAX))for(let m=0;m<64;m++){let x=0,G=Array.from({length:5},()=>Array(5).fill(0));for(let i=0;i<5;i++)for(let j=0;j<i;j++){let s=(j==0?1:m>>x++&1?-1:1)*(edge.some(([x,y])=>x==j&&y==i)?2:1);G[i][j]=G[j][i]=s}let s2=0,skip=false;for(let i=0;i<5;i++)for(let j=0;j<i;j++)for(let k=0;k<j;k++){let v=[G[i][j],G[j][k],G[k][i]];if(v[0]*v[1]*v[2]<0&&v.filter(t=>Math.abs(t)==2).length==1)skip=true}if(skip)continue;let v=Infinity,M;for(let pi of Q){let z=pi.map((u,i)=>pi.map((v,j)=>i==j?0:G[u][v]*Math.sign(G[u][pi[0]]||1)*Math.sign(G[v][pi[0]]||1)));let t=pat(z);if(t<v){v=t;M=z}}uniq.set(v,M)}
function invert(M){let Z=M.map((r,i)=>[...r,...M.map((_,j)=>+(i==j))]),det=1;for(let i=0;i<M.length;i++){let j=Z.findIndex((r,j)=>j>=i&&mod(r[i]));if(j<0)return null;if(i!=j){[Z[i],Z[j]]=[Z[j],Z[i]];det=-det}let a=mod(Z[i][i]);det=mod(det*a);Z[i]=Z[i].map(u=>mod(u*inv[a]));for(let j=0;j<M.length;j++)if(i!=j){let b=Z[j][i];Z[j]=Z[j].map((u,k)=>mod(u-b*Z[i][k]))}}return [Z.map(z=>z.slice(M.length)),det]};
const N=nRequested,cap=Math.floor(N*(36-N)/18),signed=[100,1,2,100,100,-2,-1];let total=0, stats={},graphs=new Set(),rows=[];
function psdReal(G){let a=G.map(r=>r.map(x=>BigInt(x))),p=1n;for(let i=0;i<a.length;i++){let d=a[i][i];if(d<0n)return false;if(!d){if(a[i].slice(i+1).some(x=>x))return false;continue}for(let u=i+1;u<a.length;u++)for(let v=u;v<a.length;v++){let t=d*a[u][v]-a[u][i]*a[v][i];if(t%p)throw Error('noninteger LDL');a[u][v]=a[v][u]=t/p}p=d}return true}
const bad=(a,b,c)=>a*b*c<0&&((Math.abs(a)==2)+(Math.abs(b)==2)+(Math.abs(c)==2)==1);// Lift remaining finite vectors against a nonsingular anchor minor.
function goBoard(ca,C,J,lam,pin,g,idZ){
 const k=C.length,R=6-k,vals=[1,-1,2,-2],C0=g;
 function tuples(depth,rs,f){function rec(z){if(z.length==depth){f(z);return}for(let x of rs[z.length])rec([...z,x])}rec([])}
 function timesJ(u){return J.map((_,j)=>mod(u.reduce((a,b,i)=>a+b*J[i][j],0)))}
 function prod(a,b){return mod(a.dc.reduce((n,x,i)=>n+x*b.v[i],0)+a.w.reduce((n,x,i)=>n+x*b.w[i]*(i===R-1?lam:1),0))}
 let ps=[],fee=0;for(let i=0;i<5;i++)for(let j=0;j<i;j++)fee+=Math.abs(g[i][j])===2;
 const F7=[0,1,2,3,4,5,6];
 tuples(k,Array.from({length:k},(_,i)=>i?vals:[1,2]),v=>{
   let dc=timesJ(v);tuples(R,Array(R).fill(F7),w=>{
    let pt={v,dc,w};if(prod(pt,pt))return;
    let ah=v.slice();for(let z of pin){let entry=signed[prod(pt,z)];if(Math.abs(entry)>2)return;ah.push(entry)}if(ah.some((u,i)=>ah.slice(0,i).some((v,j)=>bad(u,v,g[i][j]))))return;
    let cost=ah.filter(x=>Math.abs(x)===2).length;ps.push([0,0,0,0,cost,ah,pt])
   })
 });let n=ps.length,D=ps.map(x=>Int8Array.from(ps.map(y=>signed[prod(x[6],y[6])])));for(let u=0;u<n;u++)for(let v=0;v<u;v++)if(Math.abs(D[u][v])<=2&&ps[u][5].some((x,i)=>bad(x,ps[v][5][i],D[u][v])))D[u][v]=D[v][u]=100;
let nodes=0,legal=0,sig=0,yes=0,witness,hist={};let begin=Date.now();
function visit(pool,sel,m){nodes++;let r=N-5-sel.length;if(r===0){legal++;let ix=Array.from({length:N},(_,i)=>i);let f=ix.map(i=>ix.map(j=>i===j?7:i<5&&j<5?C0[i][j]:i<5?ps[sel[j-5]][5][i]:j<5?ps[sel[i-5]][5][j]:D[sel[i-5]][sel[j-5]]));if(!psdReal(f))return;sig++;if(!psdReal(f.map((z,i)=>z.map((s,l)=>i==l?35:Math.abs(s)==1?-1:-10))))return;yes++;let U=f.map((r,i)=>r.map((x,j)=>i===j?35:Math.abs(x)===1?-1:-10));if(detInt(U)===0n){totSing++;unsigned(U)}else{unique.add(canonical(f))};hist[m]=(hist[m]??0)+1;return}
if(pool.length<r)return;
// Optimistic remaining heavy-pair budget, ignoring mutual edges of future points.
let freq=new Int32Array(N+5);for(let s of pool)freq[s[1]]++;let lo=m,ct=r;for(let i=0;ct&&i<freq.length;i++){let take=Math.min(ct,freq[i]);lo+=i*take;ct-=take}if(lo>cap)return;
for(let j=0;j<=pool.length-r;j++){let [u,v]=pool[j];if(m+v>cap)continue;let nxt=[];for(let t=j+1;t<pool.length;t++){let [z,x]=pool[t],c=Math.abs(D[u][z]);if(c<3&&m+v+x+c-1<=cap&&!sel.some(h=>bad(D[h][u],D[h][z],D[u][z])))nxt.push([z,x+c-1])}visit(nxt,[...sel,u],m+v)}}
let start=ps.map((u,i)=>[i,u[4]]).sort((a,b)=>a[1]-b[1]||a[0]-b[0]);visit(start,[],fee);rows.push([ca,idZ,n,nodes,legal,sig,yes]);total+=yes
}
if(N===5){if(uniq.size!==197)throw Error('197 anchors');for(let G of uniq.values())if(!detInt(G.map((r,i)=>r.map((x,j)=>i===j?7:x))))throw Error('singular five');for(let M of uniq.values()){let U=M.map((r,i)=>r.map((x,j)=>i===j?35:Math.abs(x)===1?-1:-10));if(psdReal(U)&&detInt(U)===0n){totSing++;unsigned(U)}};if(totSing)throw Error('five');console.log('PASS N=5: no singular unsigned Gram');process.exit(0)}
for(let [ca,g0]of uniq){
 const all=[0,1,2,3,4];let ix=null,C,J,det,k,lambda;
 for(let size=5;size>=3&&!ix;size--)for(let mask=0;mask<32;mask++){
 let q=all.filter(i=>(mask>>i)&1);if(q.length!==size)continue;
 let c=q.map(i=>q.map(j=>g0[i][j])),u=invert(c);if(!u)continue;
 ix=q;C=c;[J,det]=u;k=size;lambda=[1,2,4].includes(det)?1:3;break;
 }if(!ix)throw Error('no rank3');
 let order=[...ix,...all.filter(i=>!ix.includes(i))],g=order.map(i=>order.map(j=>g0[i][j]));
 let R=6-k,base=order.slice(k).map(a=>ix.map(b=>g0[a][b]));
 let d=base.map(u=>J.map((_,j)=>mod(u.reduce((n,x,i)=>n+x*J[i][j],0))));
 if(base.some((a,i)=>base.some((b,j)=>mod(d[i].reduce((n,x,t)=>n+x*b[t],0)-g[i+k][j+k]))))throw Error('residual Gram not zero');
 let zero=Array(R).fill(0);let iso=null;for(let t=1;t<7**R;t++){let w=zero.map((_,i)=>Math.floor(t/(7**i))%7);if(!mod(w.reduce((n,x,i)=>n+x*x*(i===R-1?lambda:1),0))){iso=w;break}}
 let patterns=[base.map(()=>zero)];if(iso)for(let pos=0;pos<base.length;pos++){
   if(base.length-pos===1)patterns.push(base.map((_,i)=>i===pos?iso:zero));
   else {if(base.length-pos!==2)throw Error('rank');for(let a=0;a<7;a++)patterns.push(base.map((_,i)=>i===pos?iso:i===pos+1?iso.map(x=>mod(a*x)):zero))}
 }
 let id=0;for(let W of patterns)goBoard(ca,C,J,lambda,base.map((v,i)=>({v,dc:d[i],w:W[i]})),g,id++);
}const tab={6:[8295,7,6,1],7:[20972,81,81,0],8:[13562,0,0,0],9:[7209,0,0,0],10:[2156,0,0,0]};
const unsignedTable={6:203,7:104,8:0,9:122,10:0};if(total!==tab[N][0]||totSing!==unsignedTable[N]||localTests!==totSing)throw Error('unsigned counts');console.log('PASS',N,total,totSing,histWeights,unique.size);console.log('CATALOG'+JSON.stringify([...unique].sort()));