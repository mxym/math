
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
 return[R,M,S,V]}

function dec(){
 let[R,M,S,match]=generate(),cfg=[];
 for(let[a,b,w]of S)for(let side of[0,1]){let L=side?a|((255^b)<<8):(255^a)|(b<<8),J=65535^L,H=w.reduce((s,x,i)=>s|((x==2)<<i),0),K=L&H,T=J&H,W=new Set;
  for(let P of match){let h=P.find(x=>(x&K)===K&&(x&L)===x);if(h&&!P.some(x=>(x&T)===T))W.add(h)}
  for(let m of W)cfg.push([a,b,side,L,K,T,m])}
 let aut=[];for(let flip of[0,1])for(let p of perms(I)){
  let q=M.map(n=>{let t=p.reduce((r,j,i)=>r|((n>>i&1)<<j),0);return I.findIndex(i=>t===(flip?R[i]:M[i]))});
  if(q.includes(-1))continue;let g=p.map(i=>i+8*flip).concat(q.map(i=>i+8*(1-flip)));
  if(!V.every(i=>V.every(j=>ne(N[i],j)===ne(N[g[i]],g[j]))))throw Error('spurious automorphism');aut.push(g)}
 let tr=(m,g)=>V.reduce((v,i)=>v|((m>>i&1)<<g[i]),0),keys=new Map,st={};
 for(let[i,c]of cfg.entries()){let w=[c[3],c[6],c[5]],key=aut.map(g=>w.map(x=>tr(x,g)).join('.')).sort()[0];
  if(!keys.has(key))keys.set(key,[]);keys.get(key).push(i);
  st[i]=aut.filter(g=>w.every(x=>tr(x,g)===x))}
 let or=[...keys.values()];if(cfg.length!==16||aut.length!==16||or.length!==2||or.some(a=>a.length!==8)||or.some(a=>st[a[0]].length!==2))throw Error('decoration coverage');
 return [cfg,or,st]}
const [cfg,or,stab]=dec();
function sides(c,d,large){
 let [,,,lq,kq,tq,bq]=c,[,,,lr,kr,tr,br]=d,qr=65535^lq,rr=65535^lr;
 let cq=large?qr:lq,cr=large?rr:lr,aq=large?cq:(lq^(bq^kq)),ar=large?cr:(lr^(br^kr));let P=ids(aq&255),Q=ids(aq&65280),U=ids(ar&255),W=ids(ar&65280);
 let BEG=[P,P,Q,Q],END=[U,W,U,W].map(perms),i0=ids(cq),j0=ids(cr),res=[],H=Array(16).fill(0),K=Array(16).fill(0);
 function local(){
  for(let i of i0){
   if(pc(N[i]&bq)+pc(H[i]&tr)+ne(tq,i)+ne(bq,i)>2||pc(N[i]&tq)+pc(H[i]&br)+ne(bq,i)+ne(tq,i)>2)return false;
   for(let j of j0){if(pc(N[i]&K[j])+pc(H[i]&N[j])+ne(bq,i)*ne(tr,j)+ne(tq,i)*ne(br,j)+ne(H[i],j)>2)return false}
   for(let k of i0)if(k>i&&pc(N[i]&N[k])+pc(H[i]&H[k])+ne(N[i],k)+ne(bq,i)*ne(bq,k)+ne(tq,i)*ne(tq,k)>2)return false}
  for(let j of j0){
   if(pc(N[j]&tr)+pc(K[j]&bq)+ne(br,j)+ne(tr,j)>2||pc(N[j]&br)+pc(K[j]&tq)+ne(br,j)+ne(tr,j)>2)return false;
   for(let k of j0)if(k>j&&pc(N[j]&N[k])+pc(K[j]&K[k])+ne(N[j],k)+ne(br,j)*ne(br,k)+ne(tr,j)*ne(tr,k)>2)return false}
  return true
 }
 function go(k){if(k===4){res.push([H.slice(),K.slice()]);return}for(let z of END[k]){let p=BEG[k];for(let h=0;h<p.length;h++){H[p[h]]|=1<<z[h];K[z[h]]|=1<<p[h]}if(local())go(k+1);for(let h=0;h<p.length;h++){H[p[h]]^=1<<z[h];K[z[h]]^=1<<p[h]}}}
 go(0);return res
}
function combine(c,d,L,R){
 let [,,,lq,kq,tq,bq]=c,[,,,lr,kr,tr,br]=d,n=0,HG=[];
 let off=V.flatMap(i=>V.filter(j=>ne(lq,i)!==ne(lr,j)).map(j=>[i,j,2-ne(bq,i)*ne(tr,j)-ne(tq,i)*ne(br,j)]));
 let dx=(s,i,j)=>pc(N[i]&s[1][j])+pc(s[0][i]&N[j]);for(let x of L)for(let y of R)if(!off.some(([i,j,m])=>dx(x,i,j)+dx(y,i,j)>m)){n++;HG.push(x[0].map((s,i)=>s|y[0][i]))}return HG
}
let boards=[];for(let [u,ou]of or.entries())for(let [v,ov]of or.entries()){let c=cfg[ou[0]],d=cfg[ov[0]],L=sides(c,d,false),R=sides(c,d,true),H=combine(c,d,L,R);console.error('frame',u,v,L.length,R.length,H.length);for(let x of H)boards.push([ou[0],ov[0],x])}if(boards.length!==1616)throw Error('cover');console.log(JSON.stringify({cfg,boards,stab}));
