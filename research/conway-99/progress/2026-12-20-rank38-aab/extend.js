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

const iv7=[0,1,4,5,2,3,6],roots3=Array.from({length:7},(_,v)=>Array.from({length:7},(_,i)=>i).filter(i=>F7(3*i*i)===v));
function inv4(A){let n=A.length,D=A.map((v,i)=>v.concat(A.map((_,j)=>Number(i===j))));for(let i=0;i<n;i++){let j=i;while(j<n&&!D[j][i])j++;if(j===n)return null;[D[j],D[i]]=[D[i],D[j]];let d=iv7[D[i][i]];D[i]=D[i].map(k=>F7(k*d));for(let j=0;j<n;j++)if(i!==j&&D[j][i]){let g=D[j][i];D[j]=D[j].map((z,k)=>F7(z-g*D[i][k]))}}return D.map(v=>v.slice(n))}
const cross=(a,b)=>a.reduce((v,x,j)=>v+x*b[j],0),bits=[0,1,1,2,1,2,2,3,1,2,2,3,2,3,3,4]

function starExtension(Q,w,sites,mate){
 let {s,cc,pt,dv,Gij,opt}=Q;let W=[...s.GA,...s.GA.map(r=>new Set([...r].map(j=>j+12))),...s.GC.map(r=>new Set([...r].map(j=>j+24)))];
 let selected=sites,mat=mate,N=selected.length,tt=selected.map(j=>pt[j]),vv=selected.map(j=>dv[j]),ip=(a,b)=>F7(a.reduce((v,x,i)=>v+x*b[i],0));
 let idx={},pop=m=>{let v=0;while(m){v++;m&=m-1}return v};
 for(let h=0;h<N;h++){let y=selected[h];if(!pt[y].includes(w)||mat[h]>=0&&(mat[mat[h]]!==h||opt(y,selected[mat[h]])!==3))throw 'false witness';}
 let K=selected.map((x,i)=>selected.map((y,j)=>F7((i===j?0:4-Number(mat[i]===j))-Gij(x,y))));
 // Build spanning coefficients for the four current coordinates through all 7^r linear combinations. Works for r<4, too.
 let B=[],co=new Map([[0,[]]]),enc=v=>v.reduce((z,t)=>7*z+F7(t),0),dig=n=>[Math.floor(n/343),Math.floor(n/49)%7,Math.floor(n/7)%7,n%7];
 for(let i=0;i<N;i++)if(!co.has(enc(vv[i]))){let cur=new Map();for(let [z,c]of co)for(let j=0;j<7;j++)cur.set(enc(dig(z).map((x,k)=>x+j*vv[i][k])),c.concat(j));co=cur;B.push(i)}
 let d=B.length,L=vv.map(x=>co.get(enc(x))),D=Array.from({length:N},(_,k)=>k).filter(k=>!B.includes(k));
 function resid(i,j){let ci=L[i],cj=L[j],z=K[i][j];for(let a=0;a<d;a++){z-=ci[a]*K[B[a]][j]+cj[a]*K[i][B[a]];for(let b=0;b<d;b++)z+=ci[a]*cj[b]*K[B[a]][B[b]]}return F7(z)}
 let Z=D.map(i=>D.map(j=>resid(i,j))),ts=Z.map((r,j)=>roots3[r[j]][0]);if(ts.includes(undefined))throw 'local nonsquare';
 let nz=ts.findIndex(x=>x);if(nz>=0){let f=iv7[F7(3*ts[nz])];ts=Z[nz].map(x=>F7(f*x))}
 if(Z.some((r,j)=>r.some((x,k)=>x!==F7(3*ts[j]*ts[k]))))throw 'local rank failure';
 let seen=new Set(selected),actual=selected.slice(),patterns=0,groups=new Uint16Array(s.tar.length);
 let weight=Array.from({length:3},(_,k)=>Array.from({length:1<<N},(_,m)=>m).filter(m=>pop(m)===k));
 for(let x=0;x<cc.length;x++){
  if(seen.has(x)){for(let r of cc[x])groups[r]++;continue}let pts=pt[x];if(pts.includes(w))continue;
  let ni=2-pts.filter(t=>W[w].has(t)).length,alone=co.get(enc(dv[x]));if(ni<0||ni>2)continue;
  let ov=tt.map(v=>v.filter(y=>pts.includes(y)).length),eg=selected.map(y=>opt(x,y)),base=selected.map(y=>F7(4-Gij(x,y))),diag=F7(-Gij(x,x));
  if(eg.includes(0))continue;let count=0;
  let room=W.map((r,k)=>2-Number(pts.includes(k))-pts.filter(v=>r.has(v)).length);if(room.some(y=>y<0))continue;
  for(let m of weight[ni]){
   let jj=[];for(let i=0;i<N;i++)if(m>>i&1)jj.push(i);
   if(jj.some(i=>eg[i]!==3))continue;
   if(ov.some((x,j)=>x+((m>>j)&1)+(mat[j]>=0?((m>>mat[j])&1):0)>2))continue;
   let ck=room.slice(),ok=true;for(let j of jj)for(let v of tt[j])if(--ck[v]<0)ok=false;if(!ok)continue;
   if(alone){
    let c=alone,h=base.map((x,i)=>F7(x-(m>>i&1))),v=h.map((z,k)=>F7(z-B.reduce((p,b,i)=>p+c[i]*K[b][k],0)));
    let q=F7(diag-B.reduce((p,b,i)=>p+c[i]*(h[b]+v[b]),0));
    let hv=D.map(k=>F7(v[k]-B.reduce((z,b,i)=>z+L[k][i]*v[b],0)));
    if(!roots3[q].some(t=>hv.every((z,i)=>z===F7(3*t*ts[i]))))continue;
   }
   count++;patterns++;
  }
  if(count){actual.push(x);for(let r of cc[x])groups[r]++;}
 }
 let missing=Array.from(groups).map((v,i)=>v<s.tar[i]?i:-1).filter(i=>i>=0);
 return {oldRank:d,lineNonzero:nz>=0,possible:actual.length,patterns,missing:missing.length,example:missing.slice(0,8)};
}
function directExtend(Q,w,star,mate){
 let G=[...Q.s.GA,...Q.s.GA.map(r=>new Set([...r].map(j=>j+12))),...Q.s.GC.map(r=>new Set([...r].map(j=>j+24)))],pts=Q.pt;
 let t=star.length,V=36+t,O=Array.from({length:V},(_,i)=>Array.from({length:V},(_,j)=>{
 if(i===j)return 0;let a=i,b=j;if(a>b)[a,b]=[b,a];
 return F7(4-Number(b<36 ? G[a].has(b) : a<36 ? pts[star[b-36]].includes(a) : mate[a-36]===b-36));}));
 let [I,N,det]=getInv(O),r=I.length;if(r>38||r===38&&![1,2,4].includes(det))return {rank:r,det,possible:0,options:0};
 if(r<38)return {rank:r,det,possible:Q.cc.length,options:-1};
 let J=Array.from({length:V},(_,i)=>i).filter(i=>!I.includes(i)),get=(a,b)=>Array.from({length:a},(_,i)=>Array.from({length:b},(_,j)=>0));
 let L=mmM(J.map(j=>I.map(i=>O[j][i])),N),key=v=>v.reduce((s,x)=>7*s+x,0);
 let SNG=Array.from({length:t},(_,h)=>J.map((j,k)=>F7(Number(j===36+h)-(I.includes(36+h)?L[k][I.indexOf(36+h)]:0))));
 let table=Array.from({length:3},()=>new Map()),add=(h,tag)=>{let z=key(J.map((v,k)=>F7(h.reduce((s,i)=>s+SNG[i][k],0)))),b=table[h.length];if(!b.has(z))b.set(z,[]);b.get(z).push(tag);};
 add([],[]);for(let i=0;i<t;i++){add([i],[i]);for(let j=0;j<i;j++)add([j,i],[j,i]);}
 let good=[],all=0;
 for(let x=0;x<pts.length;x++){
  if(pts[x].includes(w))continue;
  let need=2-pts[x].filter(z=>G[w].has(z)).length;if(need<0)continue;
  let p=Array.from({length:V},(_,i)=>i<36?4-Number(pts[x].includes(i)):4),q=I.map(i=>p[i]),sig=J.map((j,k)=>F7(p[j]-L[k].reduce((u,v,g)=>u+v*q[g],0))),list=table[need].get(key(sig))||[];
  let hits=0;
  for(let m of list){
   let pp=q.slice();for(let i of m){let h=I.indexOf(36+i);if(h>=0)pp[h]--;}
   let z=pp.reduce((s,v,i)=>s+v*N[i].reduce((u,b,j)=>u+b*pp[j],0),0);
   if(F7(z)===0){hits++;all++;}
  }
  if(hits)good.push(x);
 }
 return {rank:r,det,possible:good.length,options:all,fp:good.slice(0,8)};
}

let a=process.argv.slice(2),z=+a.shift(),w=+a.shift(),sw=+a.shift(),i=0,j=0,n=0;
for(let h=0;h<24;h++)for(let k=h;k<24;k++,n++)if(n===z){i=h;j=k}if(sw)[i,j]=[j,i];
let s=setupB(),Q=wordsChart(s,i,j),ct=0,wit=0,max=0,minmiss=1000,rawmax=0;
require('readline').createInterface({input:process.stdin}).on('line',l=>{
 if(!l.startsWith('WIT ')){if(l.startsWith('RESULT'))console.log(l);return;}
 let rows=l.trim().slice(4).split(' ').map(v=>v.split(':').map(Number)),f=rows.map(x=>x[0]),m=rows.map(x=>x[1]);
 let out=directExtend(Q,w,f,m),b=starExtension(Q,w,f,m);ct++;
 if(out.possible<b.possible-10)throw 'direct upper bound failed';
 console.log('LEAF',z,w,sw,f.join(','),m.join(','),out.rank,out.det,out.possible,b.possible-10,b.patterns,b.missing);
 if(!b.missing)wit++;max=Math.max(max,b.possible-10);rawmax=Math.max(rawmax,out.possible);minmiss=Math.min(minmiss,b.missing);
}).on('close',()=>console.log('RECEIPT',z,w,sw,ct,wit,max,rawmax,minmiss));
