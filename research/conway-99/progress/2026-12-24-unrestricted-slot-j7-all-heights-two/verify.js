
const allBoards=[]; const assert=(b,msg)=>{if(!b)throw Error(msg||'assertion');};
const I=Array.from({length:14},(_,i)=>i),Q0=15,U=I.slice(4),B=Array.from({length:1<<14},(_,x)=>{let b=[];for(let i=0;i<14;i++)if(x>>i&1)b.push(i);return b}),pc=x=>B[x].length,M=[4,5,6,7,0,1,2,3,9,8,11,10,13,12];
const mate=m=>B[m].reduce((a,i)=>a|1<<M[i],0);
const Q=Array.from({length:1<<14},(_,i)=>i).filter(q=>pc(q)==4&&!(q&mate(q))),c4=i=>Array.from({length:1024},(_,j)=>j<<4).filter(j=>pc(j)==i);
const mka=[0,1,2,3,4,5,6].map(c4),per=a=>a.length?a.flatMap(t=>per(a.filter(x=>t!==x)).map(b=>[t,...b])):[[]];

const parents=[0,...I.map(i=>1<<i)],indexes={};
for(let i of I)for(let j=i+1;j<14;j++)if(j!==M[i]){const m=(1<<i)+(1<<j);indexes[m]=parents.length;parents.push(m)}
const cap=(i,j)=>i==j?false:i===0?j<=14:j===0?i<=14:(i<=14&&j<=14)?M[i-1]===j-1:i<=14? (parents[j]>>(i-1)&1)>0:j<=14?(parents[i]>>(j-1)&1)>0:false;
const nb=Array.from({length:15},(_,i)=>parents.map((m,j)=>j).filter(j=>cap(i,j)));
function colors(L,qs){
 let e=[];for(let i of I)for(let j=i+1;j<14;j++)if(L[i]>>j&1)e.push((1<<i)+(1<<j));
 let half=L.map(l=>pc(l)/2),color=new Int8Array(99),qty=qs.map(()=>0),deg=I.map(()=>0),rem=L.map(pc),nc=0,oknear=0,profs={},ocs=[];
 function check(){oknear++;allBoards.push([qs.slice(),e.map(m=>m*color[indexes[m]])]);}
 function go(k){
  if(k==e.length){if(qty.every(n=>n==2)&&deg.every((x,i)=>x===half[i])){nc++;check()} return}
  let m=e[k],[i,j]=B[m],qq=qs.map(q=>(m&q)==m?1:0);
  rem[i]--;rem[j]--;
  for(let s of [1,-1]){let b=s==1?1:0;if(![i,j].every(v=>deg[v]+b<=half[v]&&deg[v]+b+rem[v]>=half[v]))continue;
   if(b&&qq.some((n,t)=>n&&qty[t]>=2))continue;
   color[indexes[m]]=s;deg[i]+=b;deg[j]+=b;qty=qty.map((z,t)=>z+b*qq[t]);go(k+1);qty=qty.map((z,t)=>z-b*qq[t]);deg[i]-=b;deg[j]-=b;
  }rem[i]++;rem[j]++;
 }go(0);return [nc,oknear]
}

function test(typ,maxOrbits){
 let start=Date.now();let N=typ==0?[10,5,10,5]:[8,12,10,7],h=[...N.map(pc)],C=[],kroot=0,kcan=0,hist={},best=0,qual=0,ns=0,info=null,groups={};
 let pm=per([0,1,2,3]).filter(p=>p.every((j,i)=>p.every((v,k)=>((N[i]>>k&1)==(N[j]>>v&1))))).map(p=>({p,mm:Array.from({length:16},(_,m)=>B[m].reduce((a,i)=>a|1<<p[i],0))}));
 let rowopt=h.map((v,j)=>mka[v].filter(n=>!(n>>M[j]&1)));
 function canon(cols){
  let packs=Array.from({length:3},(_,i)=>cols[8+2*i]*16+cols[9+2*i]);
  if(packs[0]>packs[1]||packs[1]>packs[2]||[0,1,2].some(i=>cols[8+2*i]>cols[9+2*i]))return false;
  let raw=String.fromCharCode(...cols.slice(4,8),...packs);
  for(let {p,mm}of pm){let w=Array(4),pp=[];for(let t=0;t<4;t++)w[p[t]]=mm[cols[4+t]];
   for(let i=8;i<14;i+=2){let a=mm[cols[i]],b=mm[cols[i+1]];pp.push(16*Math.min(a,b)+Math.max(a,b))}
   if(String.fromCharCode(...w,...pp.sort((a,b)=>a-b))<raw)return false;
  }return true
 }
 function run(Near){
  let cols=[...N,...U.map(i=>Near.reduce((m,n,k)=>m+((n>>i&1)<<k),0))];
  if(!canon(cols))return;kroot++;
  let hh=[...h,...U.map(i=>pc(cols[i])+Number(i>=8))],pdeg=hh.map((x,i)=>2*x-pc(cols[i])),nd=N.map((m,i)=>m|Near[i]);
  let cost=1+hh.reduce((a,t)=>a+(t-1)*(t-2)/2,0);if(cost>11)return;
  let out=U.map(i=>mka[pdeg[i]]?.filter(m=>!(m>>i&1)&&!(m>>M[i]&1))??[]);
  if(out.some(r=>!r.length))return;
  kcan++;
  let gg=[];
  for(let q of Q){let mq=mate(q),n=pc(q&Q0),m=pc(mq&Q0),z=4+2*n+n*(n-1)/2+m;if(q!=15&&(z<6||z>10))continue;
    if(!nd.every((v,i)=>pc(v&q)===h[i]-1+((q|mq)>>i&1)))continue;
    let vs=B[q].map(i=>hh[i]).sort().join('');if(vs!=='2222'&&vs!=='1223')continue;
    let dom=U.map((i,t)=>out[t].filter(v=>pc(v&q)===hh[i]-1+((q|mq)>>i&1)-pc(cols[i]&q)));
    if(dom.some(m=>!m.length))continue;
    gg.push({q,mq,dom});
  }
  if(!gg.some(x=>x.q==15))throw 1;
  ns+=gg.length;let nr=gg.length;
  let pairOK=(a,b)=>{let n=pc(a.q&b.q),m=pc(a.mq&b.q),x=4+2*n+n*(n-1)/2+m;return x>=6&&x<=10};
  function compatible(D){
   let seen=Array(10),ord=Array.from({length:10},(_,i)=>i).sort((i,j)=>D[i].length-D[j].length);
   function r(k){
    if(k==10)return true;let i=ord[k],v=1<<(i+4);for(let m of D[i]){let good=true;for(let t=0;t<k;t++){let j=ord[t];if(((m>>(j+4))&1)!==((seen[j]&v)?1:0)){good=false;break}}
    if(good){seen[i]=m;if(r(k+1))return true}
    }return false
   }return r(0)
  }
  let d0=gg.find(x=>x.q==15).dom,gg2=gg.filter(x=>x.q!=15),pick=[15];
  function grow(can,D,K){
   if(!compatible(D))return;
   if(K.length>pick.length)pick=[...K];while(can.length+K.length>pick.length){let x=can.pop(),D2=D.map((A,i)=>{let b=x.dom[i];return A.filter(m=>b.includes(m))});
     if(D2.every(r=>r.length))grow(can.filter(y=>pairOK(x,y)),D2,[...K,x.q])}
  }if(!compatible(d0)){nr=0}else{grow(gg2.slice(),d0,[15]);nr=pick.length}

if(nr>=3){
let found=0,boards=0,totcol=0,nearok=0;
for(let i=0;i<gg2.length;i++)for(let j=0;j<i;j++){let a=gg2[i],b=gg2[j];if(!pairOK(a,b))continue;let D=d0.map((a0,t)=>a0.filter(m=>a.dom[t].includes(m)&&b.dom[t].includes(m)));if(!D.every(a=>a.length))continue;
 let seen=Array(10),ord=Array.from({length:10},(_,i)=>i).sort((i,j)=>D[i].length-D[j].length),nbd=0;
 function rec(k){
  if(k==10){let L=[...nd,...U.map((i,t)=>cols[i]|seen[t])];nbd++;let [c,n]=colors(L,[15,a.q,b.q]);totcol+=c;nearok+=n;return}
  let i=ord[k];for(let m of D[i])if(ord.slice(0,k).every(j=>((m>>(j+4))&1)==((seen[j]>>(i+4))&1))){seen[i]=m;rec(k+1)}
 }
 rec(0);if(nbd){found++;boards+=nbd}
}
console.log('TRI',typ,Near.join(','),found,boards,totcol,nearok,JSON.stringify(hh));
}
hist[nr]=(hist[nr]||0)+1;
  if(nr>best){best=nr;info=[Near,hh,pick]}
  if(maxOrbits&&kcan>=maxOrbits)throw 'stop';
 }
 function rec(i,c){if(i==4){run(c);return}for(let m of rowopt[i])rec(i+1,[...c,m])}
 try{rec(0,[])}catch(e){if(e!=='stop')throw e}
 let ex=typ?[601,15187,872,3]:[348,6387,589,4];assert(kroot===[7362,16761][typ]&&kcan===[7328,16663][typ]&&best===3&&ex.every((v,i)=>hist[i]===v),'coverage');console.log('census',typ,kroot,kcan,ex);
}

test(0,0);test(1,0);assert(allBoards.length===240,'signed triples');
const orbGroups=(()=>{

const M=[4,5,6,7,0,1,2,3,9,8,11,10,13,12],I=[...M.keys()],per=a=>a.length?a.flatMap(i=>per(a.filter(x=>x!=i)).map(p=>[i,...p])):[[]],ix=m=>I.filter(i=>m>>i&1);
function canon([qs,ss]){
 let best=null;
 for(let q of qs){const Q=ix(q),rem=I.filter(i=>i<M[i]&&!(q>>i&1)&&!(q>>M[i]&1));
 for(let v of per(Q)){
 let lab=Array(14);v.forEach((v,i)=>{lab[v]=1<<i;lab[M[v]]=1<<(i+4)});
 for(let O of per(rem))for(let sw=0;sw<8;sw++){
 O.forEach((v,j)=>{let f=sw>>j&1;lab[v]=1<<(8+2*j+f);lab[M[v]]=1<<(9+2*j-f)});
 let f=m=>{let x=0;while(m){let j=31-Math.clz32(m&-m);x|=lab[j];m&=m-1}return x};
 let qkey=String.fromCharCode(...qs.map(f).sort((a,b)=>a-b));
 if(best&&qkey>best.slice(0,3))continue;
 let r1=[],r2=[];for(let m of ss)(m>0?r1:r2).push(f(Math.abs(m)));
 let rp=[r1,r2].map(a=>String.fromCharCode(...a.sort((a,b)=>a-b))).sort().join('');
 let sig=qkey+rp;if(!best||sig<best)best=sig;
 }}}
 return best;
}
function orbs(dd){let H=new Map();for(let i=0;i<dd.length;i++){let k=canon(dd[i]);if(!H.has(k))H.set(k,[]);H.get(k).push(i)}return [...H.values()];}

return orbs(allBoards);})();
assert(orbGroups.length===21,'signed orbits');
const prices={"0":[-1,[[403,1],[407,1],[409,1],[410,-1],[411,1],[412,1],[413,-1]]],"1":[-3,[[14,-1],[15,1],[17,1],[39,2],[50,-1],[51,-1],[52,2],[53,1],[97,3],[104,-2],[105,2],[106,3],[107,-1],[140,-2],[141,2],[143,2],[248,-1],[249,1],[251,1],[409,6],[411,2],[412,-2],[474,1],[482,2],[483,2],[485,-2],[716,-1],[717,-1],[719,1],[1026,1],[1027,2],[1033,3],[1040,1],[1041,-1],[1042,-1],[1043,-1],[1170,7],[1171,6],[1172,5],[1173,6],[1177,1],[1179,1],[1184,6],[1185,-11],[1186,-7],[1220,-2],[1221,2],[1223,2],[1332,1],[1335,2],[1341,3],[1346,2],[1347,-1],[1348,-1],[1349,-1],[1438,-4],[1439,4],[1458,1],[1465,1],[1467,1],[1473,1],[1474,-1]]],"2":[-4,[[14,-13],[15,11],[16,10],[17,4],[32,-2],[33,3],[39,2],[50,-3],[51,1],[52,2],[53,1],[97,4],[104,1],[105,-3],[140,-13],[141,3],[142,10],[143,11],[176,-4],[179,4],[231,-1],[232,-3],[233,4],[248,2],[249,-1],[338,4],[340,-8],[391,11],[392,-6],[394,7],[403,10],[407,16],[409,21],[410,-16],[411,14],[412,9],[413,-16],[423,1],[430,1],[450,8],[459,8],[461,4],[462,4],[464,6],[465,6],[466,-12],[467,-8],[480,4],[482,1],[484,-4],[630,10],[637,2],[639,10],[641,6],[642,4],[644,10],[645,6],[646,-14],[647,-12],[714,4],[716,1],[718,-4],[719,-3],[1026,6],[1027,1],[1042,1],[1043,-6],[1170,32],[1171,18],[1177,4],[1179,10],[1184,31],[1185,-17],[1186,-32],[1187,-20],[1223,-6],[1224,14],[1225,14],[1226,6],[1227,6],[1236,4],[1238,13],[1239,-19],[1240,-18],[1241,4],[1242,2],[1259,-6],[1314,8],[1315,10],[1316,2],[1322,2],[1326,4],[1328,5],[1329,-9],[1330,-12],[1331,6],[1332,4],[1346,1],[1347,-2],[1397,2],[1400,-1],[1401,1],[1402,-1],[1403,-1],[1417,24],[1419,2],[1420,1],[1421,1],[1424,12],[1425,8],[1434,9],[1435,23],[1436,8],[1437,-10],[1438,1],[1439,13],[1458,32],[1459,14],[1461,4],[1467,14],[1472,33],[1473,-20],[1474,-32],[1475,-14]]],"3":[-1,[[1170,2],[1171,1],[1172,1],[1179,2],[1182,1],[1184,4],[1185,-1],[1186,-3],[1187,-2]]],"4":[-1,[[25,1],[97,1],[385,1],[1224,1],[1225,1],[1227,1],[1238,1],[1239,-2],[1240,-1],[1242,1],[1243,1],[1245,1],[1256,1],[1257,-2],[1258,-1]]],"5":[-1,[[1170,2],[1171,1],[1172,1],[1179,2],[1182,1],[1184,4],[1185,-1],[1186,-3],[1187,-2]]],"6":[-1,[[25,1],[97,1],[403,1],[1224,1],[1225,1],[1227,1],[1238,1],[1239,-2],[1240,-1],[1242,1],[1243,1],[1245,1],[1256,1],[1257,-2],[1258,-1]]],"7":[-1,[[477,1],[480,1],[483,2],[484,-1],[485,1]]],"8":[-2,[[216,1],[217,1],[218,1],[219,1],[220,1],[221,1],[222,1],[223,1],[224,-1],[225,-1],[226,-1],[227,-1],[228,1],[229,1],[230,2],[231,-2],[232,-2],[233,-2]]],"9":[-2,[[216,1],[217,1],[218,1],[219,1],[220,1],[221,1],[222,1],[223,1],[224,-1],[225,-1],[226,-1],[227,-1],[228,1],[229,1],[230,2],[231,-2],[232,-2],[233,-2]]],"10":[-2,[[216,1],[217,1],[218,1],[219,1],[220,1],[221,1],[222,1],[223,1],[224,-1],[225,-1],[226,-1],[227,-1],[228,1],[229,1],[230,2],[231,-2],[232,-2],[233,-2]]],"11":[-1,[[590,-1],[591,1],[593,1]]],"12":[-1,[[212,-1],[213,1],[214,1]]],"13":[-1,[[590,-1],[591,1],[593,1]]],"14":[-1,[[590,-1],[591,1],[593,1]]],"15":[-1,[[212,-1],[213,1],[214,1]]],"16":[-1,[[212,-1],[213,1],[214,1]]],"17":[-1,[[212,-1],[213,1],[214,1]]],"18":[-1,[[590,-1],[591,1],[593,1]]],"19":[-1,[[212,-1],[213,1],[214,1]]],"20":[-1,[[590,-1],[591,1],[593,1]]]};

function price(idx,board){
 const [qs,ss]=board,signed=new Int8Array(99),F=[];for(const s of ss)signed[indexes[Math.abs(s)]]=Math.sign(s);
 for(const q of qs)F.push(parents.map((m,y)=>!y?1:y<15?(m&q?-1:0):signed[y]?(m&q?1:0)-Number(signed[y]<0):Number((m&q)===m)));
 const kin=[signed,...F],shorts=[...F,...F.map(f=>f.map((v,i)=>v-signed[i]))],dot=(x,y)=>x.reduce((a,v,i)=>a+v*y[i],0);
 for(let i=0;i<3;i++)for(let j=0;j<i;j++){let d=F[i].map((v,k)=>v-F[j][k]);if(dot(d,d)<=18)shorts.push(d);}
 assert(shorts.every(f=>[14,16,18].includes(dot(f,f))&&f.every(v=>Math.abs(v)<=1)),'short unit');
 const far=parents.map((v,i)=>i).slice(15),[target,rows]=prices[idx],dual=far.map(()=>Array(18).fill(0));
 for(const [k,y] of rows){assert(Number.isSafeInteger(y));dual[Math.floor(k/18)][k%18]=y;}
 let total=0,lower=0;const col=far.map(i=>[...I.map(k=>parents[i]>>k&1),...kin.map(f=>f[i])]);
 for(const i of far){let w=dual[i-15],rhs=[...I.map(k=>2-(parents[i]>>k&1)-(parents[i]>>M[k]&1)),...kin.map(f=>-4*f[i]-B[parents[i]].reduce((a,k)=>a+f[k+1],0))];total+=dot(w,rhs);
  for(const j of far)if(i<j&&!shorts.some(f=>f[i]*f[j]===1))lower+=Math.min(0,dot(w,col[j-15])+dot(dual[j-15],col[i-15]));
 }
 assert(total-lower===target&&target<0,'bad terminal '+idx+': '+[total,lower,target]);return target;
}
console.log('signed boards',allBoards.length,'orbits',orbGroups.map(x=>x.length).join(','));
console.log('dual deficits',orbGroups.map((a,i)=>price(i,allBoards[a[0]])).join(','));
console.log('PASS: no signed triple; at most two norm-22 tickets per line and blind root.');