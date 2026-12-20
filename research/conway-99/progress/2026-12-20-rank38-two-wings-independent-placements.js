'use strict';
function* perm(a){if(!a.length){yield [];return}for(let i=0;i<a.length;i++)for(let b of perm(a.slice(0,i).concat(a.slice(i+1))))yield [a[i],...b]}
function structure(t){
 let aa=t?[[1,2],[1,4],[2,4]]:[[0,1],[1,3],[2,4]],a=[],b=[],P=[],Q=[];
 for (let [u,v] of aa){let o=a.length,l=[u,v];for(let i=2;i<8;i++)l[i]=(3*l[i-1]-l[i-2]+7)%7;
  a.push(l[0],l[1],l[4],l[5]);b.push(l[7],l[2],l[3],l[6]);P.push(o+1,o,o+3,o+2);Q.push(o+3,o+2,o+1,o)}
 const all=[...new Set(a)].sort(),ips=all.map(c=>a.map((x,i)=>x===c?i:-1).filter(i=>i>=0)),bs=all.map(c=>[...perm(b.map((x,i)=>(x+c)%7===0?i:-1).filter(i=>i>=0))]);
 let pis=[];function rec(t,p){if(t===all.length){pis.push(p.slice());return}for(let g of bs[t]){ips[t].forEach((i,j)=>{p[i]=g[j]});rec(t+1,p)}}rec(0,[]);return {a,b,P,Q,pis}
}
function setup(S,pi){const {a,b,P,Q}=S,n=12,sets=Array.from({length:264},(_,i)=>[[],i<120?1:0]);
 const m=Array.from({length:12},(_,i)=>Array.from({length:12},(_,j)=>sets[120+12*i+j][1]=2-(i===j)-(P[i]===j)-(Q[j]===i)-(pi[i]===j)));
 let PP=[],QQ=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){if(P[i]!==j)PP.push([i,j]);if(Q[i]!==j)QQ.push([i,j])}
 let cs=[];for(let p=0;p<60;p++)for(let q=0;q<60;q++){const [i,j]=PP[p],[h,k]=QQ[q];
  if((a[i]+a[j]+b[h]+b[k])%7||Math.min(m[i][h],m[i][k],m[j][h],m[j][k])<=0)continue;
  let id=cs.length;cs.push([p,q]);for(let z of [p,60+q,120+12*i+h,120+12*i+k,120+12*j+h,120+12*j+k])sets[z][0].push(id)}
 return [cs,sets]
}
function search(n,sets,cap=3e6,limit=1){
 let state=new Int8Array(n),cc=Array.from({length:n},()=>[]),rows=sets.map(([l,need],i)=>{l.forEach(x=>cc[x].push(i));return l}),need=sets.map(x=>x[1]),left=rows.map(x=>x.length),tape=[],count=0,nodes=0,sol=[],digest=2166136261>>>0;
 function set(x,v){if(state[x])return state[x]===v;state[x]=v;tape.push(x);for(let r of cc[x]){left[r]--;if(v>0)need[r]--}return true}
 function undo(k){while(tape.length>k){let x=tape.pop();for(let r of cc[x]){left[r]++;if(state[x]>0)need[r]++}state[x]=0}}
 function bin(n,k){k=Math.min(k,n-k);let v=1;for(let i=1;i<=k;i++)v=v*(n-i+1)/i;return v}
 function rec(){
  if(nodes++===cap||count>=limit)throw 'CAP';
  let r=-1,cost=Infinity;
  for(;;){let changed=false;r=-1;cost=Infinity;
   for(let i=0;i<rows.length;i++){let l=left[i],m=need[i];if(l<m||m<0)return;
    if(!l)continue;if(!m||l===m){let v=m?1:-1;for(let x of rows[i])if(!state[x])set(x,v);changed=true}
    else{let h=bin(l,m);if(h<cost){cost=h;r=i}}
   }
   if(!changed)break
  }
  if(r<0){
    count++;let z=[];state.forEach((v,i)=>{if(v>0)z.push(i)}); if(rows.some((row,i)=>row.filter(x=>state[x]>0).length!==sets[i][1]))throw 'wrong';
    if(sol.length<limit)sol.push(z);for(let x of z)digest=Math.imul(digest^(x+1),16777619)>>>0;digest=Math.imul(digest,16777619)>>>0;return
  }
  let cand=rows[r].filter(x=>!state[x]),m=need[r],base=tape.length;
  function enumerate(pos,d){if(!d||cand.length-pos===d){let start=tape.length;for(let i=pos;i<cand.length;i++)set(cand[i],d?1:-1);rec();undo(start);return}
   let k=tape.length;set(cand[pos],1);enumerate(pos+1,d-1);undo(k);set(cand[pos],-1);enumerate(pos+1,d);undo(k)}
  enumerate(0,m);undo(base);
 }
 let status='FULL';try{rec()}catch(e){if(e!=='CAP')throw e;status='CAP'}
 return {status,nodes,count,digest,sol};
}
function buildtab(S,pi,D,io){
 let [cs,ss]=setup(S,pi),ct=new Map(D.labels.map((x,i)=>[JSON.stringify(x),i])),vals=D.values[io],PP=[],QQ=[];
 for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){if(S.P[i]!==j)PP.push([i,j]);if(S.Q[i]!==j)QQ.push([i,j])}
 let out=[],map=[],extra=vals.map(v=>[[],v]);
 for(let x=0;x<cs.length;x++){let [p,q]=cs[x],pval=PP[p].map(t=>S.a[t]).sort(),qval=QQ[q].map(t=>S.b[t]).sort(),u=ct.get(JSON.stringify([pval,qval]));if(vals[u]){map[x]=out.length;extra[u][0].push(out.length);out.push(cs[x])}else map[x]=-1}
 return [out,ss.map(([r,m])=>[r.filter(x=>map[x]>=0).map(x=>map[x]),m]).concat(extra)]
}

const DATA=JSON.parse(require('fs').readFileSync(0,'utf8'));
const S=structure(0); if(S.pis.length!==32 || DATA.values.length!==9) throw 'inputs';
let out=[],by=[],cases=0,nodes=0;
for(let p=0;p<32;p++)for(let t=0;t<9;t++){
 const [cs,sets]=buildtab(S,S.pis[p],DATA,t);
 const r=search(cs.length,sets,1e8,1e6); if(r.status!=='FULL') throw 'partial search';
 cases++;nodes+=r.nodes;
 if(r.count>0){by.push([p,t,r.count]);r.sol.forEach((z,i)=>out.push([p,t,i,z.map(x=>60*cs[x][0]+cs[x][1])]))}
}
if(JSON.stringify(by)!==JSON.stringify([[23,1,3],[23,2,1],[30,0,3],[30,3,1]]) || out.length!==8 || cases!==288) throw 'coverage count';
console.error('288 physical allocations, '+nodes+' search nodes, 8 solutions: '+JSON.stringify(by));
console.log(JSON.stringify(out));
