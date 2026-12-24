
const assert=require('assert')
const K=1<<18, BIAS=32, BIAS2=7
function div(t,d){
// nearest integer, certified half unit error independently of the division approximation
 let q=Math.round(t/d),r=t-q*d;
 if(2*r>d)q++; if(2*r < -d)q--;
 if(!Number.isSafeInteger(t)||!Number.isSafeInteger(q*d)||Math.abs(2*(t-q*d))>d)throw Error('arith');
 return q;
}
function solve(line){
 const [a,idx,b,XX,YY,words]=line;const n=39,A=b.map(L=>{let t=new Uint8Array(n);for(let j of L)t[j]=1;return t});
function basis(dg,bg,ag){ let mat=A.map((r,i)=>Array.from(r,(c,j)=>K*(dg*(i==j)+bg+ag*c)));let ord=Array.from({length:n},(_,i)=>i);
 let Q=[],D=[],sch=[]
 for(let k=0;k<n;k++){
  let p=k;for(let l=k+1;l<n;l++)if(mat[ord[l]][ord[l]]>mat[ord[p]][ord[p]])p=l;
  [ord[k],ord[p]]=[ord[p],ord[k]];let i=ord[k],d=mat[i][i];
  for(let l=k;l<n;l++){let j=ord[l];if(mat[j][j]<0||mat[i][j]**2>d*mat[j][j])return null;}
  if(d<=0)break;
  D.push(d);sch.push(mat[i].slice());Q.push(i);
  for(let u=k+1;u<n;u++){let j=ord[u];for(let v=u;v<n;v++){let l=ord[v];let t=mat[j][l]-div(mat[i][j]*mat[i][l],d)+(j===l?BIAS:0);
    mat[j][l]=mat[l][j]=t;
  }}
 }
 return {Q,D,sch,bg,ag,dg};}
 let Bs=[basis(27,1,-9),basis(44,-2,11)];if(Bs.some(v=>!v))return [a,idx,'gram',0];
 let W=[],raw=words.length;let H=A.map((r,i)=>r.map((x,j)=>i===j?0:2-x-b[i].filter(v=>A[j][v]).length))
 for(let [ls,wc] of words){
  let v=Uint8Array.from({length:n},(_,i)=>ls.includes(i)?1:0);
  const cc=[],dd=[];let ok=true;for(let {bg,ag,dg,Q,D,sch} of Bs){  let pv=Array.from(v,x=>K*(bg+ag*x)),d=(dg+bg)*K,c=[]
  for(let j=0;j<Q.length;j++){
   let y=pv[Q[j]],h=D[j];if(y*y>d*h||d<0){ok=false;break;}
   c.push(y);for(let l=j+1;l<Q.length;l++){let i=Q[l];pv[i]-=div(y*sch[j][i],h)}
   d+=BIAS-div(y*y,h)
  }
 if(!ok)break;cc.push(c);dd.push(d)}
  if(ok)W.push({v,ls,c:cc[0],d:dd[0],d2:dd[1],c2:cc[1],wc,x:XX.findIndex(i=>v[i]),y:YY.findIndex(i=>v[i]),sat:Uint8Array.from(b,(L,i)=>v[i]+L.filter(k=>v[k]).length>=2?1:0)})
 }
 let N=W.length;if(!N)return [a,idx,'words0'];
 let can=Array.from({length:N},()=>new Uint8Array(N)),cross=Array.from({length:N},()=>new Int32Array(N))
 const cross2=Array.from({length:N},()=>new Int32Array(N))
 for(let i=0;i<N;i++){let x=W[i];for(let j=0;j<i;j++){
  let y=W[j];if(x.x==y.x||x.y==y.y)continue
  let com=x.ls.filter(k=>y.v[k]);if(com.length>2||(com.length==2&&H[com[0]][com[1]]<2))continue
  let eok=com.length<=1&&!(x.wc&y.wc)&&!x.ls.some(k=>y.sat[k])&&!y.ls.some(k=>x.sat[k])
  let t=K,t2=-2*K;for(let k=0;k<Bs[0].D.length;k++)t-=div(x.c[k]*y.c[k],Bs[0].D[k]);for(let k=0;k<Bs[1].D.length;k++)t2-=div(x.c2[k]*y.c2[k],Bs[1].D[k]);
  let h=x.d*y.d,h2=x.d2*y.d2,op=(t*t<=h&&t2*t2<=h2?1:0)+(eok&&(t-9*K)**2<=h&&(t2+11*K)**2<=h2?2:0)
  can[i][j]=can[j][i]=op;cross[i][j]=cross[j][i]=t;cross2[i][j]=cross2[j][i]=t2
 }}
 
 const far=Array.from({length:24},(_,j)=>2+j).filter(k=>!A[0][k]&&!A[1][k]);assert(far.length==12)
 const tags=W.map(z=>{let m=0;for(let t=0;t<12;t++)if(z.v[far[t]])m|=1<<t;return m|z.wc<<12})
 const pop=m=>{m-=((m>>>1)&0x55555555);m=(m&0x33333333)+((m>>>2)&0x33333333);return (((m+(m>>>4))&0x0f0f0f0f)*0x01010101)>>>24}

 // 51 real spherical vectors live in R^44; over Fp their integral Gram has rank<=44 for any prime.
 // An honest all-ranks forward cutoff needs only one p with rank>44; no sign or floating choice.
 function mr(rows,p){
  let M=rows.map(r=>Int16Array.from(r,x=>((x%p)+p)%p)),ii=0,nn=M.length;
  for(let j=0;j<nn;j++){let piv=ii;while(piv<nn&&!M[piv][j])piv++;if(piv==nn)continue;
   [M[ii],M[piv]]=[M[piv],M[ii]];let h=M[ii],e=1;while(e*h[j]%p!=1)e++;
   for(let k=j;k<nn;k++)h[k]=h[k]*e%p;
   for(let l=ii+1;l<nn;l++){let z=M[l],d=z[j];if(!d)continue;for(let k=j;k<nn;k++)z[k]=(z[k]+(p-d)*h[k])%p;}
   if(++ii==nn)break;
  }return ii;
 }

 const rootF=[Array.from({length:14},(_,i)=>i),[0,1,...Array.from({length:12},(_,i)=>i+14)]]
 const pos=k=>k===0||k>=2&&k<8||k>=14&&k<20
 const rfar=rootF.map(F=>F.filter(i=>i>1&&!A[i][0]&&!A[i][1]))
 let RR=null,nreject=[0,0,0,0,0]; 
 function newRR(){
  let ret=[]; const has=(s,i)=>s.includes(i);
  for(let l=0;l<12;l++)for(let ll=0;ll<l;ll++)for(let t=0;t<12;t++)for(let tt=0;tt<t;tt++){
   const R=[XX[l],XX[ll],YY[t],YY[tt]],opts=[];let all=true;
   for(let k=0;k<2;k++){
    let F=rootF[k],p=R.filter(i=>F.includes(i)&&pos(i)).length,n=R.filter(i=>F.includes(i)&&!pos(i)).length;
    if(p>1||n>1){all=false;break}
    let pp=p?[-1]:rfar[k].filter(pos),nn=n?[-1]:rfar[k].filter(i=>!pos(i));let op=[];
    for(let x of pp)for(let y of nn)op.push([[x,y].filter(j=>j>=0),false]);
    if(p+n==0)op.push([[],true]);opts.push(op)
   }
   if(!all)continue
   for(let [U,c] of opts[0])for(let [T,e] of opts[1]){
    let V=R.concat(U,T),possible=true;
    for(let z=0;z<V.length;z++)for(let w=0;w<z;w++)if(!H[V[z]][V[w]])possible=false;
    if(!possible)continue
    if(b.some((ls,i)=>ls.filter(j=>has(V,j)).length+Number(has(V,i))>2))continue
    ret.push([V,c+2*e])
   }
  }return ret
 }
 function nulls(M,p){
  let A=M.map(r=>Int16Array.from(r,x=>((x%p)+p)%p)),n=M.length,ps=[],fs=[],row=0
  for(let j=0;j<n;j++){
   let i=row;while(i<n&&!A[i][j])i++
   if(i===n){fs.push(j);continue}
   ;[A[i],A[row]]=[A[row],A[i]];let h=A[row],u=1;
   while(u*h[j]%p!=1)u++;for(let z=j;z<n;z++)h[z]=u*h[z]%p
   for(let l=0;l<n;l++)if(l!=row&&A[l][j]){let f=p-A[l][j],w=A[l];for(let z=j;z<n;z++)w[z]=(w[z]+f*h[z])%p}
   ps.push(j);row++
  }
  return fs.map(j=>{let v=new Int16Array(n);v[j]=1;for(let l=0;l<ps.length;l++)v[ps[l]]=(p-A[l][j])%p;return v})
 }

 function invSetup(R,p){
  let n=R.length,A=R.map((r,i)=>Int32Array.from([...r.map(x=>(x%p+p)%p),...Array.from({length:n},(_,j)=>i==j?1:0)])),ps=[],row=0;
  for(let j=0;j<n;j++){
   let i=row;while(i<n&&!A[i][j])i++;if(i==n)continue
   ;[A[i],A[row]]=[A[row],A[i]];let h=A[row],u=1;
   while(u*h[j]%p!=1)u++;for(let z=j;z<2*n;z++)h[z]=u*h[z]%p
   for(let l=0;l<n;l++)if(l!=row&&A[l][j]){let g=p-A[l][j],w=A[l];for(let z=j;z<2*n;z++)w[z]=(w[z]+g*h[z])%p}
   ps.push(j);row++
  }
  let zRows=A.slice(row).map(v=>v.slice(n)),checkInv=(z)=>{
   let v=Int16Array.from({length:n},(_,j)=>z.includes(j)?p-8:1)
   for(let h of zRows){
    let dot=0;for(let j=0;j<n;j++)dot+=h[j]*v[j];if(dot%p)return false
   }
   if(row==44){
    let sum=0;for(let l=0;l<row;l++){
     let dot=0,h=A[l];for(let j=0;j<n;j++)dot+=h[n+j]*v[j];sum+=v[ps[l]]*(dot%p)
    }if(((sum-28)%p+p)%p)return false;
   }
   return true
  }
  function code(ls){
   let f=Int16Array.from({length:n},(_,j)=>ls.includes(j)?p-8:1),v=new Int16Array(n);
   for(let k=0;k<row;k++){let z=0;for(let j=0;j<n;j++)z+=A[k][n+j]*f[j];v[ps[k]]=z%p}
   let sum=v.reduce((a,b)=>a+b,0)%p;const ev=I=>(sum-9*I.reduce((t,j)=>t+v[j],0))%p;
   return {ev,norm:((28-ev(ls))%p+p)%p}
  }
  return {rank:row,checkInv,code,p}
 }
 function remote(R,I,pr){
  let G=R.map((t,i)=>t.map((v,j)=>i!=j&&v==-8?1:0)),nn=R.length
  let K=G.map((r,i)=>r.map((v,j)=>i===j?14-r.reduce((s,x)=>s+x,0):2-v-r.reduce((s,x,k)=>s+x*G[j][k],0)))
  if(K.some(r=>r.some(v=>v<0))){nreject[0]++;return false}
  if(!RR)RR=newRR()
  let bs=[],p=13;const m13=invSetup(R,13),m17=invSetup(R,17);let allopts=[];
  if(pr>=43)bs=nulls(R,p)
  else if(mr(R,17)>=43){p=17;bs=nulls(R,p)}
  let inv9=1;while(inv9*9%p!=1)inv9++;
  let target=bs.map(v=>(v.reduce((s,x)=>s+x,0)*inv9)%p),codes=new Map()
  for(let w of RR){let [ls,flags]=w;
   if(ls.some((i,k)=>ls.slice(0,k).some(j=>!K[i][j])))continue
   let key=bs.map(v=>ls.reduce((a,i)=>a+v[i],0)%p).join(',');if(!codes.has(key))codes.set(key,[]);codes.get(key).push(w)
  }
  let missing=0;
  for(let j=39;j<51;j++)for(let k=39;k<j;k++){
   if(K[j][k]===0)continue
   if(K[j][k]!=1)throw Error('Zpair')
   missing++
   let key=bs.map((v,l)=>(target[l]+2*p-v[j]-v[k])%p).join(',')
   let opts=codes.get(key)
   if(!opts){nreject[1]++;return false}
   let poss=false,arr=[];
   for(let [ls,flags] of opts){
    if(flags&(W[I[j-39]].wc|W[I[k-39]].wc))continue
    if(ls.some(i=>K[i][j]<=0||K[i][k]<=0))continue
    let zz=ls.concat([j,k]);
    if(G.some((r,i)=>zz.reduce((s,z)=>s+r[z],0)+Number(zz.includes(i))>2))continue
    if(m13.rank>=43&&!m13.checkInv(zz)||m17.rank>=43&&!m17.checkInv(zz))continue;poss=true;arr.push([ls,j,k])
   }
   if(!poss){nreject[2]++;return false}allopts.push(arr)
  }

  if(missing!==48)throw Error('missing:'+missing);
  const rn=[],ds=allopts.map(row=>row.map(([ls,j,k])=>{let zs=ls.concat(j,k),aux=[m13,m17].map(mm=>mm.rank>=43?mm.code(zs):null);
   let total=rn.length;rn.push({zs,xt:ls.filter(i=>XX.includes(i)).join(','),yt:ls.filter(i=>YY.includes(i)).join(','),aux});
   return total
  }))
  let M=rn.length, ca=Array.from({length:M},()=>new Uint8Array(M))
  for(let i=0;i<M;i++)for(let j=0;j<i;j++){
   let x=rn[i],y=rn[j];if(x.xt===y.xt||x.yt===y.yt)continue
   let is=x.zs.filter(k=>y.zs.includes(k));if(is.length>2||is.length==2&&K[is[0]][is[1]]<=1)continue
   let yes=0;
   for(let e=0;e<=1;e++){if(e&&is.length>1)continue;
    let okay=true;
    for(let l=0;l<2;l++){let mm=l===0?m13:m17;if(mm.rank<43)continue;
     let sq=(1-9*e-x.aux[l].ev(y.zs))%mm.p;
     if(mm.rank===44?sq!==0:(sq*sq-x.aux[l].norm*y.aux[l].norm)%mm.p!==0){okay=false;break}
    }
    if(okay){yes|=1<<e}
   }ca[i][j]=ca[j][i]=yes
  }
  function AC(dom){
   dom=dom.map(a=>a.slice())
   while(true){
    let ch=false
    for(let a=0;a<48;a++){let d=dom[a].filter(i=>{
      let mn=0,mx=0;for(let b=0;b<48;b++)if(a!==b){let v=0;for(let j of dom[b])v|=ca[i][j];if(!v)return false;
       mn+=(v==2);mx+=!!(v&2)}
      let n=14-rn[i].zs.length;return mn<=n&&mx>=n
     });if(!d.length)return null;if(d.length!=dom[a].length){dom[a]=d;ch=true}
    }
    if(!ch)return dom
   }
  }
  let ff=AC(ds);if(!ff){nreject[4]++;return false}
  nreject[3]++;console.log('S52',JSON.stringify([a,idx,m13.rank,m17.rank,ff.map(r=>r.length)]));return true

 }
 const selected=[],oldmask=[];let residueHolds=0,leafChecks=0;
 function checkFinal(u,m){
  leafChecks++;const I=selected.concat(u),P=oldmask.concat(m),R=Array.from({length:51},()=>Array(51));
  for(let i=0;i<n;i++)for(let j=0;j<n;j++)R[i][j]=27*(i===j)+1-9*A[i][j];
  for(let k=0;k<12;k++){let z=W[I[k]],i=n+k;
   for(let j=0;j<n;j++)R[j][i]=R[i][j]=1-9*z.v[j];
   R[i][i]=28;for(let l=0;l<k;l++)R[i][n+l]=R[n+l][i]=1-9*(P[k]>>l&1);
  }
  let pr=mr(R,13);if(pr>44||mr(R,17)>44)return false;if(!remote(R,I,pr))return false;
  residueHolds++;return true
 }
 const st=Array(13).fill(0),max=+(process.env.LIMIT||5000000);let count=0,track=0,lim=false
 // For each current candidate store its cross-pivot sequence, integer diag and mask of matched neighbors among chosen.
 function walk(used,usedY,Dp,D2,sat,dom,budget){
  const k=Dp.length;st[k]++;if(++count>max){lim=true;return true}
  if(k==12)return sat==4095&&!budget.some(Boolean)
  let best=-1, reachable=0
  for(let repeat=0;repeat<4;repeat++){
   const cnt=Array(24).fill(0),any=new Uint16Array(24),every=new Uint16Array(24).fill(16383);reachable=0;
   for(let c of dom){let z=W[c.i],x=z.x,y=z.y+12,s=tags[c.i];cnt[x]++;cnt[y]++;any[x]|=s;any[y]|=s;every[x]&=s;every[y]&=s;reachable|=c.m}
   if( (reachable|sat)!==((1<<k)-1))return false
   best=-1;const present=(~(used|(usedY<<12)))&0xffffff;
   for(let j=0;j<24;j++)if((present>>j&1)&&(best<0||cnt[j]<cnt[best]))best=j
   if(cnt[best]==0)return false
   const yes=new Uint16Array(24),no=new Uint16Array(24)
   for(let t=0;t<14;t++){
    let bit=1<<t,g=budget[t];if(g>12-k||g<0)return false;
    for(let o of [0,12]){
     let poss=0,forc=0;
     for(let l=o;l<o+12;l++)if(present>>l&1){if(any[l]&bit)poss|=1<<(l-o);if(every[l]&bit)forc|=1<<(l-o)}
     let m=pop(poss),v=pop(forc);if(m<g||v>g)return false
     if(m==g)for(let p=poss^forc;p;p&=p-1)yes[o+31-Math.clz32(p&-p)]|=bit
     if(v==g)for(let p=poss^forc;p;p&=p-1)no[o+31-Math.clz32(p&-p)]|=bit
    }
   }
   let dd=dom.filter(c=>{let z=W[c.i],y=z.y+12,s=tags[c.i];return !(s&(no[z.x]|no[y]))&&!(~s&(yes[z.x]|yes[y]))})
   if(dd.length==dom.length)break;dom=dd
  }
  for(let cur of dom){if((best<12?W[cur.i].x:W[cur.i].y+12)!==best)continue
   const xcur=W[cur.i].x,ycur=W[cur.i].y,tm=tags[cur.i],bud=budget.map((v,t)=>v-(tm>>t&1))
   if(cur.m&sat||cur.m&(cur.m-1))throw Error('matching')
   if(k==11){if(cur.m&&(sat|cur.m)===2047&&!bud.some(Boolean)&&checkFinal(cur.i,cur.m))return true;continue}
   const next=[],m=cur.m,d=cur.d,d2=cur.d2,ui=cur.i,ds=(sat|m|(m?1<<k:0));
   for(let g of dom){let op=can[ui][g.i];if(!op||m&g.m)continue
    let delta=cross[ui][g.i],de2=cross2[ui][g.i];
    for(let z=0;z<k;z++){if(Dp[z]>0)delta-=div(cur.c[z]*g.c[z],Dp[z]);if(D2[z]>0)de2-=div(cur.c2[z]*g.c2[z],D2[z])}
    for(let adj=0;adj<=1;adj++){
     if(!(op>>adj&1)||(adj&&(m||g.m)))continue
     const y=delta-adj*9*K,y2=de2+adj*11*K;if(y*y>d*g.d||y2*y2>d2*g.d2)continue
     const diag=d>0?g.d+BIAS2-div(y*y,d):g.d;
     const gg={i:g.i,m:g.m|(adj<<k),d:diag,c:g.c.concat(y),c2:g.c2.concat(y2),d2:d2>0?g.d2+BIAS2-div(y2*y2,d2):g.d2}
     next.push(gg)
    }
   }
   selected.push(ui);oldmask.push(m);if (walk(used|(1<<xcur),usedY|(1<<ycur),Dp.concat(d),D2.concat(d2),ds,next,bud))return true;selected.pop();oldmask.pop()
  }
  return false
 }
 const yes=walk(0,0,[],[],0,W.map((u,i)=>({i,m:0,d:u.d,c:[],c2:[],d2:u.d2})),Array(12).fill(2).concat(3,3))
 return [a,idx,lim?'LIMIT':yes?'HOLD':'NO',raw,N,count,st,leafChecks,residueHolds,nreject]
}

const assert2=require('assert');let k=0,named=0,h={},hh={};
const io=require('readline').createInterface({input:process.stdin});io.on('line',l=>{if(!l)return;let z=JSON.parse(l),r=solve(z);
 assert2(['NO','gram','words0'].includes(r[2]),'unexcluded real candidate: '+JSON.stringify(r));k++;named+=z[6];
 h[r[0]]=(h[r[0]]||0)+1;hh[r[0]]=(hh[r[0]]||0)+z[6];if(k%250===0)console.log('progress',k,named);
}).on('close',()=>{console.log('PASS orbits and labelled near boards',k,named,h,hh);
 if(process.argv[2]!==undefined){const t=+process.argv[2],M={0:263,4:676,9:784,14:418,183:676,188:784,191:263,546:402,547:382,550:1312,573:434,575:458};
 assert2.strictEqual(k,t<0?6852:M[t]);assert2.strictEqual(named,t<0?15744:1312)}});
