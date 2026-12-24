function valid(p){const pc=n=>{let c=0;while(n){c++;n&=n-1}return c};let G=p.map((a,i)=>p.map((b,j)=>j!=i&&pc(a&b)==2?j:-1).filter(j=>j>=0));if(G.some(q=>q.length>2))return false;let seen=new Set;for(let j=0;j<8;j++){if(seen.has(j))continue;let st=[j];let n=0,m=0;while(st.length){let i=st.pop();if(seen.has(i))continue;seen.add(i);n++;m+=G[i].length;st.push(...G[i])}if(m/2>=n)return false}return true}function sideopts(F,need,WS){
 let pi=I.filter(i=>F>>i&1),ni=I.filter(i=>F>>(8+i)&1),choices=[-1,...WS.map((m,j)=>j).filter(j=>pc(WS[j])===4&&(WS[j]&F)===WS[j])],out=[];
 for(let h of choices){let mask=h>=0?WS[h]:0,used=need.map((w,j)=>w-((mask>>j)&1)),sel=h>=0?[h]:[];if(used.some(w=>w<0))continue;
 function row(i){if(i===pi.length){if(ni.every(j=>!used[8+j])){let pts=sel.slice();out.push({pts,mask:pts.map(j=>WS[j]).concat(pts.length<5?[0]:[]).sort((a,b)=>a-b).join('.'),w:pts.reduce((v,j)=>v|(1n<<BigInt(j)),0n)})}return}
 let p=pi[i];let cand=[];WS.forEach((m,j)=>{if(pc(m)==2&&(m&F)==m&&(m>>p&1))cand.push(j)});function choose(rem,k){if(!rem){row(i+1);return}for(let a=k;a<cand.length;a++){let jj=cand[a],j=31-Math.clz32(WS[jj]);if(!used[j])continue;used[j]--;sel.push(jj);choose(rem-1,a+1);sel.pop();used[j]++}}
 choose(used[p],0)}row(0)}return out}
function pc(x){let c=0;while(x){c++;x&=x-1}return c}
const DISJOINT=process.argv.includes('--disjoint');const I=[0,1,2,3,4,5,6,7],cm=new Map;
function perm(A){if(!A.length)return [[]];return A.flatMap(v=>perm(A.filter(x=>x!==v)).map(p=>[v,...p]))}
function key(F,w,WS){let P=I.filter(j=>F>>j&1),N=I.filter(j=>F>>(8+j)&1);let a=P.find(i=>w[i]===2),b=N.find(i=>w[i+8]===2);let pp=perm(P.filter(i=>i!==a)).map(p=>[a,...p]),nn=perm(N.filter(i=>i!==b)).map(p=>[b,...p]);let opt=null;for(let p of pp)for(let n of nn){let H=Array(16).fill(0),K=[];for(let s of WS){if((s&F)!==s)continue;let i=p.findIndex(j=>s>>j&1),j=n.findIndex(j=>s>>(8+j)&1);if(pc(s)==2)H[4*i+j]++;else K.push(p.reduce((r,j,k)=>r|((s>>j&1)<<k),0)|n.reduce((r,j,k)=>r|((s>>(8+j)&1)<<(k+4)),0))}
 let h=H.join('')+':'+K.sort((a,b)=>a-b).join('.');if(opt===null||h<opt)opt=h}return opt}
function mc(adj){
 let best=0,vis=0;function rec(can,n){if(++vis>8e6)throw Error('node budget exceeded');if(!can.length){if(n>best)best=n;return}let ordered=[],colors=[],cur=can.slice(),col=0;while(cur.length){++col;let not=[],chosen=[];for(let v of cur){if(chosen.some(j=>adj[v][j]))not.push(v);else chosen.push(v)}for(let v of chosen){ordered.push(v);colors.push(col)}cur=not}
 for(let k=ordered.length-1;k>=0;k--){if(n+colors[k]<=best)return;let v=ordered[k],next=[];for(let j=0;j<k;j++)if(adj[v][ordered[j]])next.push(ordered[j]);rec(next,n+1)}}
 let can=adj.map((_,j)=>j);can.sort((a,b)=>adj[a].reduce((s,v)=>s+v,0)-adj[b].reduce((s,v)=>s+v,0));rec(can,0);return best}
function cap(F,w,WS,tag){let ke=tag+'|'+key(F,w,WS);if(!process.env.NO_CACHE && cm.has(ke))return cm.get(ke);
 let Q=sideopts(F,w,WS),heavy=w.reduce((v,d,i)=>v|((d==2?1:0)<<i),0),fixed=WS.reduce((v,s,j)=>v|(s&heavy?1n<<BigInt(j):0n),0n),uu=Q.flatMap(u=>Array.from({length:tag+1},(_,id)=>[id,u.w])),H2=255n;
 let adj=uu.map(([t,u],i)=>uu.map(([s,v],j)=>{if(i===j)return 0;let a=u&v;if(DISJOINT)return +(a===0n);if(!a)return +(t!==s||t===0);if((a&(a-1n))!==0n||!(a&fixed))return 0;return +(!!(a&H2)||(t!==0&&t===s))}));let k=mc(adj);cm.set(ke,k);return k}
function go(R,M,S,V){let max=0,h={},ch={},ls=[],calls=0;for(let [ip,P]of V.entries()){if(!valid(P))continue;let WS=P.slice();for(let i of I)for(let j of I){let s=(1<<i)|(1<<(8+j));for(let k=0;k<2-((R[i]>>j)&1)-P.filter(a=>(a&s)==s).length;k++)WS.push(s)}
 let aa=S.map(([a,b,w])=>{let W=(255^a)|(b<<8),Z=a|((255^b)<<8),refs=f=>WS.filter(s=>pc(s)===4&&(s&f)===s).length;return Math.min(cap(W,w,WS,refs(Z)),cap(Z,w,WS,refs(W))) });let n=aa.reduce((a,b)=>a+b);h[n]=(h[n]||0)+1;for(let a of aa)ch[a]=(ch[a]||0)+1;max=Math.max(max,n);ls.push([ip,n,aa]);if(++calls%200===0)console.error('stage',calls,cm.size,max)}return{max,h,ch,cache:cm.size,ex:ls.filter(a=>a[1]===max).slice(0,3)}}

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
let out=go(...generate());if(DISJOINT){if(out.max!==16||out.ch[2]!==10968||out.ch[1]!==3560)throw Error('disjoint census')}else if(out.max!==22||out.ch[3]!==816||out.ch[2]!==10752||out.ch[1]!==2960)throw Error('max census');
console.log('PASS; 1,816 physical-matching covers (necessary assignments); maximum crossing-11 sum',out.max,'one-colour bounds',out.ch,'histogram',out.h);
