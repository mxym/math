'use strict';
function* perm(a){if(!a.length){yield [];return}for(let i=0;i<a.length;i++)for(let b of perm(a.slice(0,i).concat(a.slice(i+1))))yield [a[i],...b]}
function structure(t){
 let aa=t?[[1,2],[1,4],[2,4]]:[[0,1],[1,3],[2,4]],a=[],b=[],P=[],Q=[];
 for (let [u,v] of aa){let o=a.length,l=[u,v];for(let i=2;i<8;i++)l[i]=(3*l[i-1]-l[i-2]+7)%7;
  a.push(l[0],l[1],l[4],l[5]);b.push(l[7],l[2],l[3],l[6]);P.push(o+1,o,o+3,o+2);Q.push(o+3,o+2,o+1,o)}
 const all=[...new Set(a)].sort(),ips=all.map(c=>a.map((x,i)=>x===c?i:-1).filter(i=>i>=0)),bs=all.map(c=>[...perm(b.map((x,i)=>(x+c)%7===0?i:-1).filter(i=>i>=0))]);
 let pis=[];function rec(t,p){if(t===all.length){pis.push(p.slice());return}for(let g of bs[t]){ips[t].forEach((i,j)=>{p[i]=g[j]});rec(t+1,p)}}rec(0,[]);return {a,b,P,Q,pis}
}
function rowbank(cols,target,forb,maskCap=1e7,obs=null){
 const n=cols.length,sets=target.map((_,i)=>cols.reduce((mask,c,x)=>c.includes(i)?mask|(1n<<BigInt(x)):mask,0n)),bs=Array.from({length:n},(_,x)=>1n<<BigInt(x)),index=new Map(bs.map((b,x)=>[b,x]));
 let count=0,nodes=0,res=[],outCap=maskCap;function pop(w){let c=0;while(w){w&=w-1n;c++}return c}
 function rec(av,tar,sel){
  nodes++;if(nodes>=1e7)throw 'CAP';let best=1e9,m=0,k=0,z;
  for(;;){let zm=0n,om=0n;best=1e9;
   for(let i=0;i<tar.length;i++){let opt=sets[i]&av,r=tar[i],num=pop(opt);
    if(r<0||r>num)return;if(!r){zm|=opt;continue};if(r===num){om|=opt;continue};
    let h=(r===1||num-r===1)?num:r===2?num*(num-1)/2:1e8;
    if(h<best){best=h;z=opt;k=i;m=r}
   }
   if(om&zm)return;av&=~zm;
   if(om){while(om){let b=om&-om;om-=b;let x=index.get(b);
      if(!(av&b))return;sel|=b;av&=~(b|forb[x]);for(let i of cols[x])tar[i]--
    } continue}
   if(zm)continue;break
  }
  if(best===1e9){count++;if(obs)obs(sel);if(res.length<outCap)res.push(sel);return}
  let arr=[];while(z){let b=z&-z;z-=b;arr.push(index.get(b))}
  let add=(m,st,av2,sel2,ts)=>{
   if(!m){rec(av2&~sets[k],ts,sel2);return}
   for(let z=st;z<=arr.length-m;z++){
    let x=arr[z],b=bs[x];if(!(av2&b))continue;let nw=ts.slice();for(let i of cols[x])nw[i]--;
    add(m-1,z+1,av2&~(b|forb[x]),sel2|b,nw)
   }
  };add(m,0,av,sel,tar)
 }
 rec((1n<<BigInt(n))-1n,target.slice(),0n);return {count,nodes,res}
}
function rcore(S,pi,E,F,i,h){let tar=[],C=[],bad=[],N=E.length,n=S.P.length;for(let j=0;j<n;j++)tar.push(2-(j===i)-(S.P[j]===i)-(j===h)-(j===pi[i]));
 for(let j=0;j<n;j++)tar.push(2-(j===pi[i])-(S.Q[j]===pi[i])-(j===pi[h])-(j===i))
 for(let x=0;x<N;x++){C.push([...E[x],...F[x].map(t=>n+t)]);let m=0n;
  for(let y=0;y<N;y++)if(x!==y&&E[x].filter(k=>E[y].includes(k)).length+F[x].filter(k=>F[y].includes(k)).length>=2)m|=1n<<BigInt(y);bad.push(m)}
 if(tar.some(v=>v<0))return {res:[],count:0,nodes:0};
 return rowbank(C,tar,bad,3e5)
}
function physical(raw,S){let pp=[],qq=[];for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){if(S.P[i]!==j)pp.push([i,j]);if(S.Q[i]!==j)qq.push([i,j])}
 raw=raw.slice().sort((a,b)=>a-b);return [raw.map(x=>pp[Math.floor(x/60)]),raw.map(x=>qq[x%60])]}
function jointrows(S,pi,E,F){
 let n=S.P.length,B=Array.from({length:n},()=>Array(n)),pairs=[];
 for(let i=0;i<n;i++)for(let h=0;h<n;h++)if(h!==i){const {count,res}=rcore(S,pi,E,F,i,h);if(res.length!==count)throw 'bank limit';B[i][h]=res}
 for(let i=0;i<n;i++)for(let h=i+1;h<n;h++)for(let a of B[i][h])for(let b of B[h][i])if(!(a&b))pairs.push({i,h,a,b,p:1<<i|1<<h});
 function one(a,b){let c=a&b;return !!c&&!(c&(c-1n))}
 function comp(x,y){return !(x.p&y.p)&&one(x.a,y.a)&&one(x.a,y.b)&&one(x.b,y.a)&&one(x.b,y.b)}
 let depth=Array(7).fill(0),slo=[],full=0,ex=null;
 function rec(used,bank,marks,double){let d=marks.length;depth[d]++;if(d===6){full++;if(!ex)ex=marks.slice();return}
  let menu=Array.from({length:12},()=>[]);for(let k of bank){const p=pairs[k];if((p.a|p.b)&double)continue;menu[p.i].push(k);menu[p.h].push(k)}
  let best;for(let i=0;i<12;i++)if(!(used>>i&1)&&(!best||menu[i].length<best.length))best=menu[i];
  for(let k of best){const p=pairs[k];let occupied=0n;for(let h of marks)occupied|=pairs[h].a|pairs[h].b;
   rec(used|p.p,bank.filter(t=>comp(p,pairs[t])),marks.concat(k),double|(occupied&(p.a|p.b)))}
 }
 rec(0,pairs.map((_,i)=>i),[],0n);return {row:B.flat().filter(Boolean).reduce((a,b)=>a+b.length,0),pairs:pairs.length,depth,full,ex}
}

function popc(b){let n=0;while(b){b&=b-1n;n++}return n}
function positive(d){
 let S={P:d.P,Q:d.Q},pi=d.pi,E=d.E,F=d.F,G=d.G,n=S.P.length; if(n!==20||E.length!==180)throw 'bad control';
 let rb=Array.from({length:n},(_,i)=>G.map((v,k)=>v.includes(i)?k:-1).filter(k=>k>=0));
 // All physical true rows: 18 candidates each, and all required row intersections.
 for(let i=0;i<n;i++){if(rb[i].length!==18)throw 'bad true degree';
  for(let j=0;j<i;j++){let common=rb[i].filter(x=>rb[j].includes(x)).length;if(common!==(d.H[i]===j?0:1))throw 'wrong true intersections'}
  const actual=rb[i],distractors=E.map((_,z)=>z).filter(x=>!actual.includes(x)).slice(0,8);
  const mix=actual.concat(distractors).sort((a,b)=>a-b);
  let mask=mix.reduce((b,x,k)=>actual.includes(x)?b|(1n<<BigInt(k)):b,0n);
  let r=rcore(S,pi,mix.map(k=>E[k]),mix.map(k=>F[k]),i,d.H[i]);
  if(!r.res.includes(mask))throw 'positive real row lost';
 }
 console.log('Positive control: 20/20 true R rows of the 243-point graph recovered in bounded 18+8-row menus; all 190 true pair intersection counts verified.');
}
const d=JSON.parse(require('fs').readFileSync(0,'utf8'));
if(d.kind==='243-control'){positive(d)}else{
 let S=structure(0);if(!Array.isArray(d)||d.length!==8)throw 'eight inputs expected';
 for(let k=0;k<d.length;k++){
  let [p,j,z,raw]=d[k],[E,F]=physical(raw,S),r=jointrows(S,S.pis[p],E,F);
  if(r.full!==0)throw 'third wing MAY exist';if(!r.depth[1]||r.depth[2])throw 'unexpected receipt';
  console.log([k,p,j,z,r.row,r.pairs,r.depth[1],r.depth[2],r.full].join(' '));
 }
}
