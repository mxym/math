const s0=(()=>{const assert=require('assert');
const pc=n=>{n-=n>>>1&0x55555555;n=(n&0x33333333)+(n>>>2&0x33333333);return ((n+(n>>>4)&0x0f0f0f0f)*0x01010101)>>>24}
function solve(B){
 const [gi,ix,ji,qi,mt,SS,L]=B,n=SS.length,ma=new Int8Array(14),la=[],ids=Array.from({length:14},()=>new Int8Array(14).fill(-1));
 for(let [i,j]of mt){ma[i]=j;ma[j]=i}
 for(let i=0;i<14;i++)for(let j=i+1;j<14;j++)if(ma[i]!=j){ids[i][j]=ids[j][i]=la.length;la.push(1<<i|1<<j)}
 const ps=new Int16Array(84),ns=new Int16Array(84),vs=new Int16Array(84),pp=[],nn=[]
 for(let i=0;i<n;i++){
  const a=[],b=L[i].map(([v,w])=>ids[v][w]);assert(b.every(x=>x>=0))
  for(let k=0;k<84;k++){let c=pc(SS[i]&la[k]);
   if(c===2){a.push(k);ps[k]|=1<<i}
   if(c===1)vs[k]|=1<<i
  }
  for(let k of b)ns[k]|=1<<i
  assert(a.length===6&&b.length===3);pp.push(a);nn.push(b)
 }
 const yes=Array.from({length:84},()=>new Uint8Array(84))
 for(let a=0;a<84;a++)for(let b=0;b<a;b++)if(!(ps[a]&ps[b] || ((ns[a]|vs[a])&ns[b]) || (vs[b]&ns[a])))yes[a][b]=yes[b][a]=1
 const dp=Array.from({length:84},()=>new Uint8Array(84));let dom=[];
 for(let i=0;i<n;i++){
  let D=[],m0=[pp[i][0],pp[i].find(x=>!(la[x]&la[pp[i][0]]))],m1=[pp[i][1],pp[i].find(x=>!(la[x]&la[pp[i][1]]))],ms=[m0,m1,pp[i].filter(x=>!m0.includes(x)&&!m1.includes(x))];
  assert(ms.every(q=>q.length==2)&&new Set(ms.flat()).size==6)
  for(let j=0;j<3;j++)for(let l=0;l<3;l++)if(l!=j){
   let pos=[j,l,3-j-l],edges=[],not=[],good=true
   for(let a=0;a<3;a++)for(let b of pp[i]){let x=nn[i][a];if(ms[pos[a]].includes(b))not.push([x,b]);else{if(!yes[x][b])good=false;edges.push([x,b])}}
   if(good)D.push([edges,not])
  }
  if(!D.length)return 1;dom.push(D)
 }
 function pin(u,v,x){if(x===0){if(dp[u][v])return -1;if(!yes[u][v])return 0;yes[u][v]=yes[v][u]=0;return 1}
  if(!yes[u][v])return -1;if(dp[u][v])return 0;dp[u][v]=dp[v][u]=1;return 1}

 const bw=Array.from({length:n},(_,i)=>Array.from({length:84},(_,j)=>((ps[j]|ns[j]|vs[j])>>i&1)?0:-1));
 const flags=[];const [n0,n1]=[0,1];
 for(let i=0;i<n;i++){
  for(let t=0;t<14;t++){
   const f=la.flatMap((m,j)=>m>>t&1?[[i,j]]:[]);
   flags.push([f,SS[i]>>t&1?0:3,SS[i]>>t&1?0:3]);
  }
 }
 const fops=[];
 for(let i=0;i<n;i++)for(let j=0;j<i;j++){
  let x=pc(SS[i]&SS[j]),sets=[[i,pp[j]],[i,nn[j]],[j,pp[i]],[j,nn[i]]].map(([f,arr])=>arr.map(u=>[f,u]));
  // neither root p nor any of the fourteen terminals can be blind to a pencil Fano
  if(x)fops.push({i,j,x,sets})
 }
 function fprop(){
 let d=0;
 function set(i,u,k){if(bw[i][u]>=0)return bw[i][u]===k;bw[i][u]=k;d++;return true}
 function span(arr){let lo=0,hi=0;for(let [i,u]of arr){lo+=bw[i][u]===1;hi+=bw[i][u]!==0}return [lo,hi]}
 function impose(arr,lo,hi){let [l,h]=span(arr);if(l>hi||h<lo)return false;
 if(l===hi||h===lo)for(let[i,u]of arr)if(bw[i][u]<0&&!set(i,u,+(h===lo)))return false;return true}
 for(let i=0;i<n;i++)for(let u=0;u<84;u++){
  const f=1<<i;if((ps[u]|ns[u])&f)continue;
  const p=pp[i].filter(j=>yes[u][j]),m=nn[i].filter(j=>yes[u][j]);
  let p1=p.filter(j=>dp[u][j]).length,m1=m.filter(j=>dp[u][j]).length;
  if((p1||m1||vs[u]&f)&&!set(i,u,0))return -1;
  if(!p.length||(!(vs[u]&f)&&!m.length))if(!set(i,u,1))return -1;
  if(bw[i][u]===1){for(let j of p.concat(m)){let z=pin(u,j,0);if(z<0)return -1;d+=z}}
  else if(bw[i][u]===0){
   for(let [opts,num,have]of [[p,1,p1],[m,1-!!(vs[u]&f),m1]]){
    if(have>num||opts.length<num)return -1;
    if(have===num||opts.length===num)for(let v of opts)if(!dp[u][v]){let z=pin(u,v,+(opts.length===num));if(z<0)return -1;d+=z}
   }
  }
 }
 for(let [fs,l,h]of flags)if(!impose(fs,l,h))return -1;
 for(let {i,j,x,sets}of fops){
  let both=0,can=0;for(let u=0;u<84;u++){both+=bw[i][u]===1&&bw[j][u]===1;can+=bw[i][u]!==0&&bw[j][u]!==0}
  const opts=(x===1?[[1,2]]:x===2?[[0,0],[1,5]]:[[0,3]]).filter(([e,w])=>both<=w&&w<=can&&sets.every((ar,k)=>{let [l,h]=span(ar);let v=x===0?(k%2?0:3):e;return l<=v&&v<=h}));
  if(!opts.length)return -1;
  if(opts.length===1){let [e,w]=opts[0];for(let k=0;k<4;k++){let v=x===0?(k%2?0:3):e;if(!impose(sets[k],v,v))return -1}
    if(can===w||both===w)for(let u=0;u<84;u++){
     if(bw[i][u]===0||bw[j][u]===0)continue;
     if(can===w){if(!set(i,u,1)||!set(j,u,1))return -1}
     else if(bw[i][u]===1&&bw[j][u]<0){if(!set(j,u,0))return -1}
     else if(bw[j][u]===1&&bw[i][u]<0){if(!set(i,u,0))return -1}
    }
  }
 }
 return d;
 }
 function chain(){
  let dirty=true
  while(dirty){dirty=false;let fc=fprop();if(fc<0)return 6;dirty=fc>0;
   for(let i=0;i<n;i++){
    let D=dom[i].filter(([e,no])=>e.every(([u,v])=>yes[u][v])&&no.every(([u,v])=>!dp[u][v]))
    if(!D.length)return 2;dom[i]=D
    for(let k=0;k<2;k++)for(let [u,v] of D[0][k])if(D.every(d=>d[k].some(([x,y])=>u==x&&v==y))){let q=pin(u,v,1-k);if(q<0)return 3;if(q)dirty=true}
   }
   for(let u=0;u<84;u++){
    let lo=[],hi=[],co=[]
    for(let t=0;t<14;t++){let ns=[];for(let v=0;v<84;v++)if(yes[u][v]&&la[v]>>t&1)ns.push(v)
     let b=2-(la[u]>>t&1)-(la[u]>>ma[t]&1);lo.push(b);hi.push(b);co.push(ns)}
    for(let i=0;i<n;i++){
     let h=1<<i,neg=[0,0],pos=[0,0];
     if(ps[u]&h)neg=[2,2];else if(ns[u]&h)pos=[4,4];else if(vs[u]&h)pos=[1,1];else{neg=[0,1];pos=[0,1]}
     for(let [set,lim]of [[pp[i],pos],[nn[i],neg]]){co.push(set.filter(v=>yes[u][v]));lo.push(lim[0]);hi.push(lim[1])}
    }
    for(let j=0;j<lo.length;j++){
     let s=co[j],c=s.reduce((a,b)=>a+dp[u][b],0);if(s.length<lo[j]||c>hi[j])return 4
     if(s.length===lo[j]||c===hi[j])for(let v of s)if(!dp[u][v]){let k=pin(u,v,s.length===lo[j]?1:0);if(k<0)return 4;if(k)dirty=true}
    }
   }

   // Exact lower and upper rectangle counts for each pair of remote sites.
   const P=Array.from({length:84},()=>new Uint32Array(3)),Y=Array.from({length:84},()=>new Uint32Array(3))
   for(let i=0;i<84;i++)for(let j=0;j<84;j++){if(dp[i][j])P[i][j>>>5]|=1<<(j&31);if(yes[i][j])Y[i][j>>>5]|=1<<(j&31)}
   for(let i=0;i<84;i++)for(let j=0;j<i;j++){
    let need=2-pc(la[i]&la[j]),mi=dp[i][j],mx=yes[i][j];
    for(let k=0;k<3;k++){mi+=pc(P[i][k]&P[j][k]);mx+=pc(Y[i][k]&Y[j][k])}
    if(mi>need||mx<need)return 5;
    if(mi===need){
     if(!dp[i][j]){let w=pin(i,j,0);if(w<0)return 5;if(w)dirty=true}
     for(let k=0;k<3;k++)for(let z=0;z<2;z++){
      let a=z?j:i,b=z?i:j,ls=P[a][k]&Y[b][k]&~P[b][k];
      for(;ls;ls&=ls-1){let w=32*k+31-Math.clz32(ls&-ls);let h=pin(b,w,0);if(h<0)return 5;if(h)dirty=true}
     }
    }
    if(mx===need){if(yes[i][j]){let w=pin(i,j,1);if(w<0)return 5;if(w)dirty=true}
     for(let k=0;k<3;k++)for(let ls=Y[i][k]&Y[j][k]&~(P[i][k]&P[j][k]);ls;ls&=ls-1){
      let w=32*k+31-Math.clz32(ls&-ls);
      for(let a of [i,j]){let h=pin(a,w,1);if(h<0)return 5;if(h)dirty=true}
     }
    }
   }
  }return 0
 }

 let nodes=0;function search(depth){
  if(++nodes>120)return 0;
  let st=chain();if(st)return st;
  let b=-1;for(let i=0;i<n;i++)if(dom[i].length>=2&&(b<0||dom[i].length<dom[b].length))b=i;
  if(b<0)return 0;let choices=dom[b];
  const y=yes.map(v=>v.slice()),p=dp.map(v=>v.slice()),w=bw.map(v=>v.slice()),ds=dom.slice();
  for(let row of choices){
   dom[b]=[row];let v=search(depth+1);if(!v)return 0;
   for(let u=0;u<84;u++){yes[u].set(y[u]);dp[u].set(p[u])}
   for(let f=0;f<n;f++)bw[f]=w[f].slice();dom=ds.slice()
  }return 7;
 }let t=search(0);if(process.env.LOG)console.error(B.slice(0,4),nodes,t);return t
}
;return solve})();
const s1=(()=>{const assert=require('assert');
const pc=n=>{n-=n>>>1&0x55555555;n=(n&0x33333333)+(n>>>2&0x33333333);return ((n+(n>>>4)&0x0f0f0f0f)*0x01010101)>>>24}
function solve(B){
 const [gi,ix,ji,qi,mt,SS,L]=B,n=SS.length,ma=new Int8Array(14),la=[],ids=Array.from({length:14},()=>new Int8Array(14).fill(-1));
 for(let [i,j]of mt){ma[i]=j;ma[j]=i}
 for(let i=0;i<14;i++)for(let j=i+1;j<14;j++)if(ma[i]!=j){ids[i][j]=ids[j][i]=la.length;la.push(1<<i|1<<j)}
 const ps=new Int16Array(84),ns=new Int16Array(84),vs=new Int16Array(84),pp=[],nn=[]
 for(let i=0;i<n;i++){
  const a=[],b=L[i].map(([v,w])=>ids[v][w]);assert(b.every(x=>x>=0))
  for(let k=0;k<84;k++){let c=pc(SS[i]&la[k]);
   if(c===2){a.push(k);ps[k]|=1<<i}
   if(c===1)vs[k]|=1<<i
  }
  for(let k of b)ns[k]|=1<<i
  assert(a.length===6&&b.length===3);pp.push(a);nn.push(b)
 }
 const yes=Array.from({length:84},()=>new Uint8Array(84))
 for(let a=0;a<84;a++)for(let b=0;b<a;b++)if(!(ps[a]&ps[b] || ((ns[a]|vs[a])&ns[b]) || (vs[b]&ns[a])))yes[a][b]=yes[b][a]=1
 const dp=Array.from({length:84},()=>new Uint8Array(84));let dom=[];
 for(let i=0;i<n;i++){
  let D=[],m0=[pp[i][0],pp[i].find(x=>!(la[x]&la[pp[i][0]]))],m1=[pp[i][1],pp[i].find(x=>!(la[x]&la[pp[i][1]]))],ms=[m0,m1,pp[i].filter(x=>!m0.includes(x)&&!m1.includes(x))];
  assert(ms.every(q=>q.length==2)&&new Set(ms.flat()).size==6)
  for(let j=0;j<3;j++)for(let l=0;l<3;l++)if(l!=j){
   let pos=[j,l,3-j-l],edges=[],not=[],good=true
   for(let a=0;a<3;a++)for(let b of pp[i]){let x=nn[i][a];if(ms[pos[a]].includes(b))not.push([x,b]);else{if(!yes[x][b])good=false;edges.push([x,b])}}
   if(good)D.push([edges,not])
  }
  if(!D.length)return 1;dom.push(D)
 }
 function pin(u,v,x){if(x===0){if(dp[u][v])return -1;if(!yes[u][v])return 0;yes[u][v]=yes[v][u]=0;return 1}
  if(!yes[u][v])return -1;if(dp[u][v])return 0;dp[u][v]=dp[v][u]=1;return 1}

 const bw=Array.from({length:n},(_,i)=>Array.from({length:84},(_,j)=>((ps[j]|ns[j]|vs[j])>>i&1)?0:-1));
 const flags=[];const [n0,n1]=[0,1];
 for(let i=0;i<n;i++){
  for(let t=0;t<14;t++){
   const f=la.flatMap((m,j)=>m>>t&1?[[i,j]]:[]);
   flags.push([f,SS[i]>>t&1?0:3,SS[i]>>t&1?0:3]);
  }
 }
 const fops=[];
 for(let i=0;i<n;i++)for(let j=0;j<i;j++){
  let x=pc(SS[i]&SS[j]),sets=[[i,pp[j]],[i,nn[j]],[j,pp[i]],[j,nn[i]]].map(([f,arr])=>arr.map(u=>[f,u]));
  // neither root p nor any of the fourteen terminals can be blind to a pencil Fano
  fops.push({i,j,x,sets})
 }
 function fprop(){
 let d=0;
 function set(i,u,k){if(bw[i][u]>=0)return bw[i][u]===k;bw[i][u]=k;d++;return true}
 function span(arr){let lo=0,hi=0;for(let [i,u]of arr){lo+=bw[i][u]===1;hi+=bw[i][u]!==0}return [lo,hi]}
 function impose(arr,lo,hi){let [l,h]=span(arr);if(l>hi||h<lo)return false;
 if(l===hi||h===lo)for(let[i,u]of arr)if(bw[i][u]<0&&!set(i,u,+(h===lo)))return false;return true}
 for(let i=0;i<n;i++)for(let u=0;u<84;u++){
  const f=1<<i;if((ps[u]|ns[u])&f)continue;
  const p=pp[i].filter(j=>yes[u][j]),m=nn[i].filter(j=>yes[u][j]);
  let p1=p.filter(j=>dp[u][j]).length,m1=m.filter(j=>dp[u][j]).length;
  if((p1||m1||vs[u]&f)&&!set(i,u,0))return -1;
  if(!p.length||(!(vs[u]&f)&&!m.length))if(!set(i,u,1))return -1;
  if(bw[i][u]===1){for(let j of p.concat(m)){let z=pin(u,j,0);if(z<0)return -1;d+=z}}
  else if(bw[i][u]===0){
   for(let [opts,num,have]of [[p,1,p1],[m,1-!!(vs[u]&f),m1]]){
    if(have>num||opts.length<num)return -1;
    if(have===num||opts.length===num)for(let v of opts)if(!dp[u][v]){let z=pin(u,v,+(opts.length===num));if(z<0)return -1;d+=z}
   }
  }
 }
 for(let [fs,l,h]of flags)if(!impose(fs,l,h))return -1;
 for(let {i,j,x,sets}of fops){
  let both=0,can=0;for(let u=0;u<84;u++){both+=bw[i][u]===1&&bw[j][u]===1;can+=bw[i][u]!==0&&bw[j][u]!==0}
  const opts=(x===1?[[1,2]]:x===2?[[0,0],[1,5]]:[[0,3]]).filter(([e,w])=>both<=w&&w<=can&&sets.every((ar,k)=>{let [l,h]=span(ar);let v=x===0?(k%2?0:3):e;return l<=v&&v<=h}));
  if(!opts.length)return -1;
  if(opts.length===1){let [e,w]=opts[0];for(let k=0;k<4;k++){let v=x===0?(k%2?0:3):e;if(!impose(sets[k],v,v))return -1}
    if(can===w||both===w)for(let u=0;u<84;u++){
     if(bw[i][u]===0||bw[j][u]===0)continue;
     if(can===w){if(!set(i,u,1)||!set(j,u,1))return -1}
     else if(bw[i][u]===1&&bw[j][u]<0){if(!set(j,u,0))return -1}
     else if(bw[j][u]===1&&bw[i][u]<0){if(!set(i,u,0))return -1}
    }
  }
 }
 return d;
 }
  const fans=Array.from({length:14},(_,j)=>j).map(t=>la.flatMap((m,k)=>m>>t&1?[k]:[]));
 function fanMatch(){
  let ch=0;
  for(let group of fans){
   let e=Array(12).fill(0);
   for(let i=0;i<12;i++){let f=0;for(let j=0;j<12;j++){if(yes[group[i]][group[j]])e[i]|=1<<j;if(dp[group[i]][group[j]])f|=1<<j}
    if(pc(f)>1)return -1;if(f)e[i]=f;
   }
   for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)if(!((e[i]>>j&1)&&(e[j]>>i&1))){e[i]&=~(1<<j);e[j]&=~(1<<i)}
   let mm=new Int16Array(4096);mm.fill(-1);mm[0]=1;
   function ways(m){if(mm[m]>=0)return mm[m];let j=31-Math.clz32(m&-m),a=m^(1<<j),k=e[j]&a,v=0;
    while(k){let b=k&-k;k^=b;v+=ways(a^b)}return mm[m]=v}
   let count=ways(4095);if(!count)return -1;
   for(let i=0;i<12;i++)for(let j=0;j<i;j++)if(yes[group[i]][group[j]]){
    let w=e[i]>>j&1?ways(4095^(1<<i)^(1<<j)):0;
    if(w===0||w===count){let k=pin(group[i],group[j],+(w===count));if(k<0)return -1;ch+=k}
   }
  }return ch
 }
function chain(){
  let dirty=true
  while(dirty){dirty=false;let fc=fprop();if(fc<0)return 6;let fm=fanMatch();if(fm<0)return 11;dirty=fc+fm>0;
   for(let i=0;i<n;i++){
    let D=dom[i].filter(([e,no])=>e.every(([u,v])=>yes[u][v])&&no.every(([u,v])=>!dp[u][v]))
    if(!D.length)return 2;dom[i]=D
    for(let k=0;k<2;k++)for(let [u,v] of D[0][k])if(D.every(d=>d[k].some(([x,y])=>u==x&&v==y))){let q=pin(u,v,1-k);if(q<0)return 3;if(q)dirty=true}
   }
   for(let u=0;u<84;u++){
    let lo=[],hi=[],co=[]
    for(let t=0;t<14;t++){let ns=[];for(let v=0;v<84;v++)if(yes[u][v]&&la[v]>>t&1)ns.push(v)
     let b=2-(la[u]>>t&1)-(la[u]>>ma[t]&1);lo.push(b);hi.push(b);co.push(ns)}
    for(let i=0;i<n;i++){
     let h=1<<i,neg=[0,0],pos=[0,0];
     if(ps[u]&h)neg=[2,2];else if(ns[u]&h)pos=[4,4];else if(vs[u]&h)pos=[1,1];else{neg=[0,1];pos=[0,1]}
     for(let [set,lim]of [[pp[i],pos],[nn[i],neg]]){co.push(set.filter(v=>yes[u][v]));lo.push(lim[0]);hi.push(lim[1])}
    }
    for(let j=0;j<lo.length;j++){
     let s=co[j],c=s.reduce((a,b)=>a+dp[u][b],0);if(s.length<lo[j]||c>hi[j])return 4
     if(s.length===lo[j]||c===hi[j])for(let v of s)if(!dp[u][v]){let k=pin(u,v,s.length===lo[j]?1:0);if(k<0)return 4;if(k)dirty=true}
    }
   }

   // Exact lower and upper rectangle counts for each pair of remote sites.
   const P=Array.from({length:84},()=>new Uint32Array(3)),Y=Array.from({length:84},()=>new Uint32Array(3))
   for(let i=0;i<84;i++)for(let j=0;j<84;j++){if(dp[i][j])P[i][j>>>5]|=1<<(j&31);if(yes[i][j])Y[i][j>>>5]|=1<<(j&31)}
   for(let i=0;i<84;i++)for(let j=0;j<i;j++){
    let need=2-pc(la[i]&la[j]),mi=dp[i][j],mx=yes[i][j];
    for(let k=0;k<3;k++){mi+=pc(P[i][k]&P[j][k]);mx+=pc(Y[i][k]&Y[j][k])}
    if(mi>need||mx<need)return 5;
    if(mi===need){
     if(!dp[i][j]){let w=pin(i,j,0);if(w<0)return 5;if(w)dirty=true}
     for(let k=0;k<3;k++)for(let z=0;z<2;z++){
      let a=z?j:i,b=z?i:j,ls=P[a][k]&Y[b][k]&~P[b][k];
      for(;ls;ls&=ls-1){let w=32*k+31-Math.clz32(ls&-ls);let h=pin(b,w,0);if(h<0)return 5;if(h)dirty=true}
     }
    }
    if(mx===need){if(yes[i][j]){let w=pin(i,j,1);if(w<0)return 5;if(w)dirty=true}
     for(let k=0;k<3;k++)for(let ls=Y[i][k]&Y[j][k]&~(P[i][k]&P[j][k]);ls;ls&=ls-1){
      let w=32*k+31-Math.clz32(ls&-ls);
      for(let a of [i,j]){let h=pin(a,w,1);if(h<0)return 5;if(h)dirty=true}
     }
    }
   }
  }return 0
 }

 let nodes=0;function search(depth){
  if(++nodes>10000)return 0;
  let st=chain();if(st)return st;
  let b=-1;for(let i=0;i<n;i++)if(dom[i].length>=2&&(b<0||dom[i].length<dom[b].length))b=i;
  if(b<0)return 0;let choices=dom[b];
  const y=yes.map(v=>v.slice()),p=dp.map(v=>v.slice()),w=bw.map(v=>v.slice()),ds=dom.slice();
  for(let row of choices){
   dom[b]=[row];let v=search(depth+1);if(!v)return 0;
   for(let u=0;u<84;u++){yes[u].set(y[u]);dp[u].set(p[u])}
   for(let f=0;f<n;f++)bw[f]=w[f].slice();dom=ds.slice()
  }return 7;
 }let t=search(0);if(process.env.LOG)console.error(B.slice(0,4),nodes,t);return t
}
;return solve})();
let seen=0,H=[0,0],expect=+process.argv[2];
require('readline').createInterface({input:process.stdin}).on('line',str=>{let b=JSON.parse(str);seen++;for(const [i,s] of [s0,s1].entries())if(s(b)){H[i]++;return}throw Error('HOLD '+b.slice(0,4))}).on('close',()=>{require('assert').strictEqual(seen,expect);console.log('PASS',seen,H)})