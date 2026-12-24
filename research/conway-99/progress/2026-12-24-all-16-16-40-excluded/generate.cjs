
function pc(n){let z=0;while(n){n&=n-1;z++}return z}
function perms(s){return s.length?s.flatMap(v=>perms(s.filter(x=>x!==v)).map(p=>[v,...p])):[[]]}
let V=Array.from({length:16},(_,i)=>i),M=[53,77,83,106,154,166,169,212],N=[...V.slice(0,8).map(i=>M.reduce((s,m,j)=>s|(((m>>i)&1)<<(8+j)),0)),...M];
let ids=m=>V.filter(i=>(m>>i)&1),ne=(m,i)=>m>>i&1;

const I=V.slice(0,8),perm=perms;
function valid(p){const pc=n=>{let c=0;while(n){c++;n&=n-1}return c};let G=p.map((a,i)=>p.map((b,j)=>j!=i&&pc(a&b)==2?j:-1).filter(j=>j>=0));if(G.some(q=>q.length>2))return false;let seen=new Set;for(let j=0;j<8;j++){if(seen.has(j))continue;let st=[j];let n=0,m=0;while(st.length){let i=st.pop();if(seen.has(i))continue;seen.add(i);n++;m+=G[i].length;st.push(...G[i])}if(m/2>=n)return false}return true}
function generate(){
 let M=[53,77,83,106,154,166,169,212],R=I.map(i=>M.reduce((s,m,j)=>s|(((m>>i)&1)<<j),0));
 function df(X){let out=[];for(let i of I)for(let j of I)if(i<j&&pc(X[i]&X[j])===1)out.push((1<<i)|(1<<j));return out}
 let P=df(R),N=df(M),V=[];if(P.length!==8||N.length!==8)throw Error('defect');
 for(let pi of perm(I)){let W=P.map((p,i)=>p|(N[pi[i]]<<8));
  if(W.some(w=>I.some(i=>((w>>i&1)&&pc(R[i]&(w>>8))>1)||((w>>(8+i)&1)&&pc(M[i]&(w&255))>1))))continue;
  if(I.some(i=>I.some(j=>W.filter(w=>(w>>i&1)&&(w>>(8+j)&1)).length>2-(R[i]>>j&1))))continue;
  V.push(W)}
 let S=[],T=[];for(let a=0;a<128;a++)for(let b=0;b<256;b++)if(pc(a)===4&&pc(b)===4){
  let e=I.reduce((v,i)=>v+((a>>i)&1)*pc(R[i]&b),0),w=[...I.map(i=>4-pc(R[i]&(a>>i&1?b:255^b))),...I.map(i=>4-pc(M[i]&(b>>i&1?a:255^a)))];if(w.some(v=>v<1))continue;
  if(e===12){T.push([a,b]);continue}if(e!==11)continue;
  for(let F of [(255^a)|(b<<8),a|((255^b)<<8)]){let pos=I.filter(i=>(F>>i&1)&&w[i]===2),neg=I.filter(j=>(F>>(8+j)&1)&&w[8+j]===2);
   if(pos.length!==1||neg.length!==1||!(R[pos[0]]>>neg[0]&1))throw Error('heavy edge')}
  S.push([a,b,w])}
 if(V.length!==1820||V.filter(valid).length!==1816||S.length!==8||T.length!==1)throw Error('coverage');
 return[R,M,S,V,T]}

let [,,SS0,H2PRO,TT]=generate();let SS=SS0.concat(TT).map(([a,b])=>a|(b<<8));let MS=SS.flatMap(x=>[x,x^65535]);
let AUT=[];for(let p of perms(I)){let q=M.map(n=>I.findIndex(i=>M[i]===p.reduce((v,j,k)=>v|((n>>k&1)<<j),0)));if(!q.includes(-1))AUT.push(p.concat(q.map(i=>i+8)))}
const tr0=(m,g)=>V.reduce((v,i)=>v|((m>>i&1)<<g[i]),0),L=[[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[],[]],ct={};
for(let a of MS)for(let b of MS){let T=a^b;if(!T||T===65535)continue;let J=a&~b,K=b&~a,t=pc(T);if(pc(J&255)!==pc(J&65280))continue;
 let forcedbad=V.some(i=>ne(J,i)&& !!(N[i]&K));let kk=t+':'+(+forcedbad);ct[kk]=(ct[kk]||0)+1;if(forcedbad)continue;
 let key=g=>tr0(a,g)*65536+tr0(b,g);if(key(V)>Math.min(...AUT.map(key)))continue;
 L[t].push([a,b])}
let out=[],summ={};
for(let t of [4,8])for(let [a,b]of L[t])for(let [c,d]of L[t]){
 let j=a^b,k=c^d,di=V.filter(i=>j>>i&1);
 function link(h,mp,ms){
  if(h===di.length){out.push([a,b,c,d,mp]);return}
  let i=di[h],wanted=ne(a,i),positive=wanted===(i<8?1:0);
  for(let u of ids(k&~ms))if(ne(c,u)===wanted&&(u<8)===positive&&di.slice(0,h).every((ii,z)=>ne(N[i],ii)===ne(N[u],mp[z])))link(h+1,[...mp,u],ms|(1<<u))}
 link(0,[],0)}
let hist={};for(let [a,b]of out){let t=pc(a^b);hist[t]=(hist[t]||0)+1}
if (AUT.length!==8||hist[4]!==16||hist[8]!==36||out.length!==52||Object.keys(ct).filter(x=>x.endsWith(':0')).some(x=>!['4:0','8:0'].includes(x)))throw Error('coverage');console.log(JSON.stringify({cases:out,H2PRO,ct}));

