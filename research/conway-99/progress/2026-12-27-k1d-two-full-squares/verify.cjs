'use strict';
const R=[53,77,83,106,154,166,169,212],N=R.map(x=>x<<8).concat(R.map((_,j)=>R.reduce((a,w,i)=>a+((w>>j&1)<<i),0))),A=Array.from({length:16},(_,i)=>i),pc=x=>{let s=0;for(;x;x&=x-1)s++;return s},v=Array.from({length:65536},(_,z)=>A.filter(i=>z>>i&1)), ed=(i,j)=>N[i]>>j&1,bm=a=>a.reduce((s,i)=>s|1<<i,0),msk=(m,i)=>m>>i&1;
let ext=[];for(let w=0;w<65536;w++){if(pc(w&255)!==pc(w>>8)||pc(w)>4)continue;if(v[w].some(i=>v[w].some(j=>j<i&&pc(N[i]&N[j])>=2-ed(i,j))))continue;if(A.some(i=>pc(w&N[i])>2-msk(w,i)))continue;ext.push(w)}let cy=[0,3,7,6,2,5,1,4], aut=[];for(let off=0;off<8;off++)for(let sign of [-1,1]){let t=[];for(let j=0;j<8;j++)t[cy[j]]=cy[(off+sign*j+8)%8];for(let j=8;j<16;j++)t[j]=N.indexOf(bm(v[N[j]].map(i=>t[i])),8);if(t.some(z=>z<0))continue;if(!A.every(i=>A.every(j=>ed(i,j)===ed(t[i],t[j]))))throw Error('not a symmetry');aut.push(t)}
function canon(flip){let out=new Map;for(let p=0;p<8;p++)for(let q=8;q<16;q++)for(let r=(flip?8:0);r<(flip?16:8);r++){if([p,q].includes(r)||ed(p,q)||ed(p,r)||ed(q,r))continue;let k=Math.min(...aut.map(t=>256*t[p]+16*t[q]+t[r]));out.set(k,[k>>8,(k>>4)&15,k&15])}return [...out].sort((a,b)=>a[0]-b[0]).map(a=>a[1])}
const xf=canon(false),yf=canon(true);
let why={};function trip(x,y){let roots=[x,y],m=roots.map(bm),priv=m.map(s=>v[65535^s]),glob=[A.slice(),[]];let nx=16;for(let j of A)glob[1][j]=(y.includes(j)?x[y.indexOf(j)]:nx++);const inds=Array.from({length:29},(_,i)=>i),gg=[...Array(29)].map(()=>0);for(let k of [0,1])for(let i of A)for(let j of v[N[i]])gg[glob[k][i]]|=1<<glob[k][j];
let [p,q,r]=x,f=inds.map(i=>i>=16?0:i<8?1:-1),g=inds.map(i=>{let k=glob[1].indexOf(i);return k===-1?0:k<8?1:-1}),sg=inds.map(i=>3*(i===r)-msk(gg[i],r)-f[i]+g[i]),sgM=k=>bm(inds.filter(i=>sg[i]===k)),P=sgM(1),M=sgM(-1);let tags=[],dom=[];
for(let k of [0,1])for(let i of priv[k]){
 let l=1-k,I=glob[k][i],seen=gg[I],needed=bm(roots[l].filter((j,t)=>ed(i,roots[k][t]))),d=[];for(let s of ext){if((s&m[l])!==needed)continue;let add=v[s&(65535^m[l])].reduce((u,j)=>u|1<<glob[l][j],0),nb=seen|add;
 if(roots[k].some((j,h)=>pc(N[i]&N[j])+pc(s&N[roots[l][h]]&~m[l])>2-ed(i,j)))continue;
 let py=pc(nb&P),ny=pc(nb&M);if(sg[I]===1&&py>1||sg[I]===-1&&ny>2||sg[I]===0&&py>3)continue;
 // Every missing negative neighbour of I is exterior and precisely adjacent to r.
 let extneg=2-msk(gg[I],r)-pc(gg[r]&nb),want=py+4*sg[I]+2;if(ny+extneg!==want)continue;
 if(sg[I]===-1 && want>2)continue; // true minus degree <=2

 d.push({s,add,nb,py,ny});}
 tags.push([k,i,I]);dom.push(d)}

let maps=ext.map(w=>v[w].reduce((u,j)=>u|1<<glob[1][j],0));
let maskList=[...new Set(ext.flatMap(w=>maps.filter(b=>(b&m[0])===(w&m[0])).map(b=>b|w)))],byRoot=x.map(r=>maskList.filter(w=>msk(w,r))), 
capCnt=[0,0,0];
function shell(G){let forbidden=inds.map(i=>bm(inds.filter(j=>j<i&&pc(G[i]&G[j])>=2-msk(G[i],j))));
 function eligible(w){return inds.every(i=>pc(G[i]&w)<=2-msk(w,i)&&(!msk(w,i)||!(w&forbidden[i])))}
 for(let hh of [0,1,2]){let c=x[hh],rows=byRoot[hh].filter(eligible);
 if(inds.some(i=>i!==c&&2-msk(G[i],c)-pc(G[i]&G[c])>0&&!rows.some(w=>msk(w,i)))){capCnt[hh]++;return 'root'+hh}}
 return null}
function complete(G){let py=G.map(z=>pc(z&P)),pd=py.map((v,i)=>sg[i]===-1?v-2:v);if(inds.some(i=>sg[i]===0&&inds.reduce((u,j)=>u+msk(G[i],j)*pd[j],0)>10-3*py[i]))return 'Yzero'; return shell(G)}
let n=tags.length,comp=Array.from({length:n},()=>[]);for(let i=0;i<n;i++)for(let j=0;j<i;j++){let [b,u,U]=tags[i],[c,t,T]=tags[j],di=dom[i],dj=dom[j];comp[i][j]=di.map(di=>dj.map(dj=>{if(b!==c&&msk(di.s,t)!==msk(dj.s,u))return false;let et=msk(di.nb,T);if(pc(di.nb&dj.nb)>2-et)return false;if(et&&sg[U]===0&&sg[T]===0&&(di.py===3&&dj.py>=2||dj.py===3&&di.py>=2))return false;if(sg[U]===1&&sg[T]===1&&et&&di.py+dj.py>2)return false;return true}))}
let cnt=0,nodes=0,passed=0;function rec(ds){nodes++;let change=true;while(change){change=false;for(let i=0;i<n;i++){let tested=ds[i].filter(s=>ds.every((dd,j)=>i===j||dd.some(t=>i>j?comp[i][j][s][t]:comp[j][i][t][s])));if(!tested.length)return;if(tested.length!==ds[i].length){ds[i]=tested;change=true}}}let wh=-1;for(let i=0;i<n;i++)if(ds[i].length>1&&(wh<0||ds[wh].length>ds[i].length))wh=i;
if(wh<0){cnt++;let G=gg.slice();for(let i=0;i<n;i++)G[tags[i][2]]=dom[i][ds[i][0]].nb;let why0=complete(G);if(why0){why[why0]=(why[why0]||0)+1;return;}passed++;return}
for(let d of ds[wh]){let cp=ds.slice();cp[wh]=[d];rec(cp);}}
rec(dom.map(z=>z.map((_,i)=>i)));return[nodes,cnt,passed,capCnt]}
const ck=(u,v)=>{if(!u)throw Error(v)}, counts=[0,0,0,0],by={};
for(let x of xf)for(let y of yf){let k=4-pc(N[x[0]]&N[x[2]]),j=4-pc(N[y[1]]&N[y[2]]);if(k===2&&j===2)continue;let z=trip(x,y);counts[0]++;counts[1]+=z[1];counts[2]+=z[2];counts[3]+=z[0];let key=[k,j].sort().join('');by[key]??=[0,0];by[key][0]++;by[key][1]+=z[1];}
ck(aut.length===8&&xf.length===12&&yf.length===12,'canonical marked cores');ck(counts.join()==='44,5128,0,11774','all 44 families');ck(why.Yzero===4384&&why.root0===540&&why.root1===204,'coordinate and codegree checks');console.log('PASS',aut.length,xf.length,yf.length,by,counts,why);