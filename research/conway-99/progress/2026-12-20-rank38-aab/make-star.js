const F7=x=>(x%7+7)%7,enc=(a,b,c,d)=>49*(7*a+b)+7*c+d, normid=z=>Math.min(z,enc(...dig(z).map(x=>F7(-x)))),dig=z=>[Math.floor(z/343),Math.floor(z/49)%7,Math.floor(z/7)%7,z%7];
function pairData(branch){
let G=Array.from({length:12},()=>new Set()),E=(a,b)=>{G[a].add(b);G[b].add(a)},mt=[[1,0,3,2],[2,3,0,1],[1,0,3,2]],ret=branch==='A'?[0,2,1,3]:[0,3,2,1];
for(let h=0;h<3;h++)for(let i=0;i<4;i++)E(4*h+i,4*h+mt[h][i]);for(let i=0;i<4;i++){E(i,4+i);E(4+i,8+i);E(8+i,ret[i])}
let u=branch==='A'?[1,4,3,6,6,4,3,1,0,0,0,0]:[2,1,5,6,0,0,0,0,5,6,2,1],v=branch==='A'?[1,4,3,6,0,0,0,0,6,3,4,1]:Array(12).fill(0);
for(let h of [u,v])for(let i=0;i<12;i++)if(F7(3*h[i]-[...G[i]].reduce((s,j)=>s+h[j],0)))throw 'nonharmonic';
let T=[],rhs=[];let th=x=>Math.floor(x/4),colid=(a,b)=>3*Math.min(a,b)+Math.max(a,b);
for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){let w=2-Number(G[i].has(j))-Number(th(i)===th(j));for(let t of G[i])if(G[j].has(t))w--;if(w>0){T.push([[i,j],colid(th(i),th(j)),7*F7(u[i]+u[j])+F7(v[i]+v[j])]);rhs.push(w)}}return [T,rhs,G]
}
function setupB(){
const [T,ra,GA]=pairData('A'),[TC,rc,GC]=pairData('B'),dirs=[];for(let i=0;i<7;i++)for(let j=0;j<7;j++){if(i+j===0||7*i+j>7*F7(-i)+F7(-j))continue;dirs.push([i,j])}
if(dirs.length!==24||T.length!==54||TC.length!==50)throw 'basis';
let H=dirs.map(([a,b])=>T.map(t=>F7(a*Math.floor(t[2]/7)+b*(t[2]%7)))),
bucket=Array.from({length:9},()=>Array.from({length:7},()=>[]));
for(let k=0;k<TC.length;k++)bucket[TC[k][1]][Math.floor(TC[k][2]/7)].push(k);
const th=x=>Math.floor(x/4),co=(a,b)=>3*Math.min(a,b)+Math.max(a,b);let cfg=[];
for(let i=0;i<T.length;i++)for(let j=0;j<T.length;j++){let c=[2,2,2];for(let s of [...T[i][0],...T[j][0]])c[th(s)]--;if(c.some(t=>t<0))continue;let r=c.flatMap((v,k)=>Array(v).fill(k));cfg.push([i,j,co(...r)])}
let S=(A,B)=>A.map(t=>B.map(v=>t[0].flatMap(i=>v[0].map(j=>12*i+j)))),aa=S(T,T),ab=S(T,TC);
let tar=[...ra,...ra,...rc],n0=tar.length;for(let k=0;k<432;k++)tar.push(2-Number(Math.floor((Math.floor(k/12)%12)/4)===Math.floor((k%12)/4)));
return{T,TC,GA,GC,dirs,H,bucket,cfg,aa,ab,tar,n0}
}
function columnsB(S,i,j){let {T,TC,dirs,H,bucket,cfg,aa,ab,tar,n0}=S,cols=[],cap=new Uint16Array(tar.length);
for(let [a,b,t]of cfg){let p=F7(-H[i][a]-H[j][b]);for(let c of bucket[t][p]){let rr=[a,T.length+b,2*T.length+c,...aa[a][b].map(k=>k+n0),...ab[a][c].map(k=>k+n0+144),...ab[b][c].map(k=>k+n0+288)];for(let k of rr)cap[k]++;cols.push(rr)}}
return[cols,cap.some((v,k)=>v<tar[k])]
}

function mmM(a,b){let n=a.length,m=b[0].length,k=b.length;return a.map(r=>Array.from({length:m},(_,j)=>F7(r.reduce((u,t,i)=>u+t*b[i][j],0))))}
function getInv(G){
 let n=G.length,T=G.map(r=>r.map(F7)),ids=[],p=0;const iv=[0,1,4,5,2,3,6];
 for(let j=0;j<n;j++){let s=p;while(s<n&&!T[s][j])s++;if(s===n)continue;[T[p],T[s]]=[T[s],T[p]];let a=iv[T[p][j]];T[p]=T[p].map(x=>F7(a*x));for(let i=p+1;i<n;i++)if(T[i][j]){let v=T[i][j];T[i]=T[i].map((x,k)=>F7(x-v*T[p][k]))}ids.push(j);p++}
 let d=1;T=ids.map((i,k)=>ids.map(j=>F7(G[i][j])).concat(ids.map((_,l)=>+(k===l))));
 for(let p=0;p<T.length;p++){let s=p;while(s<T.length&&!T[s][p])s++;if(s===T.length)throw 'deg';[T[p],T[s]]=[T[s],T[p]];if(s!==p)d=F7(-d);d=F7(d*T[p][p]);let c=iv[T[p][p]];T[p]=T[p].map(x=>F7(c*x));for(let i=0;i<T.length;i++)if(i!==p&&T[i][p]){let c=T[i][p];T[i]=T[i].map((x,j)=>F7(x-c*T[p][j]))}}
 return [ids,T.map(r=>r.slice(ids.length)),d]
}
function wordsChart(s,i,j){
 let [cc]=columnsB(s,i,j);let W=[...s.GA,...s.GA.map(row=>new Set([...row].map(x=>x+12))),...s.GC.map(row=>new Set([...row].map(x=>x+24)))];
 let G=W.map((r,i)=>W.map((v,j)=>F7(i===j?0:4-Number(r.has(j))))),[ids,inv,det]=getInv(G);
 if(ids.length!==29||![3,5,6].includes(det))throw 'AAB nondegenerate basis';
 let num=cc.length,tar=s.tar;
 let pt=cc.map(r=>[...s.T[r[0]][0],...s.T[r[1]-54][0].map(x=>x+12),...s.TC[r[2]-108][0].map(x=>x+24)]);
 let p=pt.map(x=>ids.map(i=>4-Number(x.includes(i)))),d=mmM(p,inv),Gij=(k,l)=>F7(d[k].reduce((t,x,i)=>t+x*p[l][i],0));
 let dv=cc.map(r=>{let aa=s.T[r[0]][2],bb=s.T[r[1]-54][2];return [Math.floor(aa/7),aa%7,Math.floor(bb/7),bb%7].map(k=>F7(-k))});
 let oldmask=pt.map(a=>a.reduce((m,j)=>m|(1n<<BigInt(j)),0n)), filled=pt.map(a=>a.map(i=>[...W[i],i]).flat().reduce((cs,k)=>(cs[k]++,cs),new Uint8Array(36))).map(x=>x.reduce((m,v,i)=>v>=2?m|(1n<<BigInt(i)):m,0n));
 let rmap=cc.map(r=>r.filter(v=>s.tar[v]===1));
 function opt(k,l){if(k===l)return 0;let xx=oldmask[k]&oldmask[l];let tw=xx!==0n&&(xx&(xx-1n))!==0n;if(tw&&((xx&(xx-1n)) & ((xx&(xx-1n))-1n)))return 0;
 if(rmap[k].some(i=>rmap[l].includes(i)))return 0;
 return tw||(oldmask[l]&filled[k])||(oldmask[k]&filled[l])?1:3}
 return{s,i,j,cc,Gij,dv,pt,ids,inv,p,d,opt}
}

function actualStar(Q,w,cap,all){
 let {s,cc,pt,dv,p,d,Gij,opt}=Q;
 let ids=cc.map((r,k)=>r[0]).map((e,k)=>s.T[e][0].includes(w)?k:-1).filter(k=>k>=0),T=s.T.map((v,k)=>v[0].includes(w)?k:-1).filter(k=>k>=0),back=new Map(T.map((v,i)=>[v,i]));
 let tar=[...T.map(k=>s.tar[k]),...Array.from({length:24},(_,i)=>2-Number(Math.floor(i%12/4)===Math.floor(w/4)))],rn=tar.length;
 let data=ids.map((id,i)=>{let k=cc[id][0],e=back.get(k),arr=pt[id].slice(2).map(v=>v-12),rs=[e,...arr.map(x=>T.length+x)];return {id,k,e,arr,rs,cl:s.GA.sorry,vl:dv[id]}});
 let ns=data.length,W=s.GA,ed=Array.from({length:ns},()=>new Uint8Array(ns)),ov=Array.from({length:ns},()=>new Uint8Array(ns)),gm=Array.from({length:ns},()=>new Uint8Array(ns));
 for(let k=0;k<ns;k++){
  data[k].need=1-Number(W[w].has(s.T[data[k].k][0].find(j=>j!==w)));
  for(let l=0;l<=k;l++){
   ed[k][l]=ed[l][k]=k===l?0:opt(ids[k],ids[l]);gm[k][l]=gm[l][k]=Gij(ids[k],ids[l]);
   ov[k][l]=ov[l][k]=pt[ids[k]].reduce((s,j)=>s+Number(pt[ids[l]].includes(j)),0)
  }
 }
 let packed=data.map((x,i)=>{let C=0;for(let j of x.arr)C|=1<<j;return C});
 let incidence=Array.from({length:rn},()=>[]);for(let k=0;k<ns;k++)for(let r of data[k].rs)incidence[r].push(k);

 const closed=T.map((k,i)=>s.GA[w].has(s.T[k][0].find(v=>v!==w))?i:-1).filter(i=>i>=0);if(T.length!==10||closed.length!==2)throw 'need nontriangular anchor';
 let GRS=T.map((v,t)=>Array.from({length:ns},(_,i)=>i).filter(k=>data[k].e===t)), open=GRS.map((g,i)=>i).filter(t=>!closed.includes(t));
 let singles=0;for(let k=0;k<24;k++)if(tar[T.length+k]===1)singles|=1<<k;
 let intMask=data.map(d=>d.arr.reduce((s,k)=>s|(1<<k),0));
 let gdiag=data.map((_,i)=>F7(-gm[i][i])),full=(1<<24)-1;

 console.log(ns,singles,closed[0],closed[1]);for(let k=0;k<ns;k++)console.log(data[k].id,data[k].e,intMask[k],data[k].need,...data[k].vl);
 for(let i=0;i<ns;i++){let r=[];for(let j=0;j<=i;j++)r.push(4*gm[i][j]+ed[i][j]);console.log(r.join(' '))}
}
let z=+process.argv[2],w=+process.argv[3],i=0,j=0,k=0;for(let a=0;a<24;a++)for(let b=a;b<24;b++,k++)if(k===z){i=a;j=b}let sw=+process.argv[4];if(sw)[i,j]=[j,i];let s=setupB(),Q=wordsChart(s,i,j);actualStar(Q,w)
