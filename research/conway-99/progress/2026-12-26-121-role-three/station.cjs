const readline=require("readline"), rl=readline.createInterface({input:process.stdin});
const P0=98,X=14,ALL=(1n<<945n)-1n,FB=(1<<10)-1;let Cs,MM,tables,tot=[0,0,0,0],byshape={},lefts=[];
const E=[],F=Array.from({length:14},()=>[]);for(let a=0;a<14;a++)for(let b=a+1;b<14;b++)if((a^1)!==b){F[a][b]=F[b][a]=14+E.length;E.push([a,b])}
function field(c){const [p,Y,yp,mm]=c,f=new Int8Array(99),r=new Int8Array(99),il=new Int8Array(99),wl=[];f[P0]=f[p]=r[P0]=r[p]=1;f[p^1]=r[p^1]=-1;let ml=0;
 for(const b of Y){f[b]=-1;r[b^1]=-1;f[F[p][b^1]]=-1;r[F[p][b]]=-1}
 for(let i=0;i<3;i++){let [a,b]=yp[i];let t=F[a][b];f[t]=1;r[t]=-1;il[t]=i+1;[a,b]=mm[i];t=F[a][b];f[t]=-1;r[t]=1}
 const yl=new Int8Array(14);yp.forEach(([a,b],i)=>yl[a]=yl[b]=i);
 for(let k=1;k<=2;k++){let w=new Int8Array(99);for(let a of Y){w[F[p^1][a]]=1;for(let b of Y)if(yl[a]!=yl[b] && (yl[a]==3-k || yl[b]==3-k))w[F[a][b]]=1}wl.push(w)}
 return {p,f,r,il,wl}
}
function makes(H){
 const S=[...Array(14).keys(),...H,P0,X],ix=new Int16Array(99).fill(-1);S.forEach((v,i)=>ix[v]=i);const G=Array.from({length:28},()=>new Set);
 function add(a,b){a=ix[a];b=ix[b];G[a].add(b);G[b].add(a)}
 for(let a=0;a<14;a++){add(a,a^1);add(a,P0)}for(let y of [X,...H])for(let a of E[y-14])add(a,y);for(let y of H)add(y,X);
 const xt=[0,2,...H],L=H.filter(e=>!E[e-14].some(t=>t==0||t==2)),li=new Int8Array(28).fill(-1);L.forEach((v,i)=>li[ix[v]]=i);const LX=L.map(x=>ix[x]);
 const Pr=E.map((_,i)=>14+i).filter(y=>ix[y]<0),pp=Pr.map(y=>E[y-14]),xr=[],xbd=[],xim=[],xfull=[];
 for(let i=0;i<14;i++)for(let j=i+1;j<14;j++){
  let a=ix[xt[i]],b=ix[xt[j]];if(G[a].has(b)||[...G[a]].some(t=>G[b].has(t)&&S[t]!=X&&!xt.includes(S[t])))continue;
  xr.push([a,b]);let ia=li[a],ib=li[b];xbd.push(ia>=0&&ib>=0?tables[ia][1<<ib]:0n);xim.push([ia,ib]);xfull.push([S[a],S[b]])
 }
 if(xr.length!=76)throw Error('bad length '+xr.length);
 const n=71*76;let ba=new Uint16Array(n),bb=new Uint16Array(n),ok=new Uint8Array(n).fill(1);
 for(let y=0;y<71;y++)for(let e=0;e<76;e++){
  let i=76*y+e,[a,b]=xr[e],v=xfull[e];if([0,2].some(q=>pp[y].includes(q)!=v.includes(q))){ok[i]=0;continue}
  for(let h of [a,b])for(let t of pp[y])if(t!=h){
   let u=2-G[t].has(h);for(let s of G[h])u-=G[t].has(s);
   if(u<=0)ok[i]=0;else if(u==1&&li[h]>=0){let ban=0;for(let k=0;k<10;k++)if(G[t].has(LX[k]))ban|=1<<k;(h==a?ba:bb)[i]|=ban}
  }
 }
 return {S,ix,G,xt,L,li,LX,Pr,pp,xr,xbd,xim,xfull,ba,bb,ok}
}
function fieldtab(c,B){
 const {S,ix,G,xt,L,li,LX,Pr,pp,xr,xfull,ok}=B, n=71*76, keys=new Uint32Array(71*3), ba=new Uint16Array(n),bb=new Uint16Array(n),
  ids=new Int8Array(n).fill(1),W=new Uint8Array(28),M=new Uint8Array(28);for(let h of xt)if(c.r[h]>0)M[ix[h]]=1;
 for(let j=0;j<2;j++){
  let v=j?c.r:c.f;const live=new Int8Array(28),pos=new Int8Array(28),neg=new Int8Array(28);
  for(let u=0;u<28;u++){for(let s of G[u]){if(v[S[s]]>0)pos[u]++;if(v[S[s]]<0)neg[u]++}live[u]=v[S[u]]<0?2:v[S[u]]>0?Number(S[u]==P0||S[u]==c.p):Math.max(pos[u],neg[u]-2)}
  // Ban all actual mate choices that fail after attaching this outside site. An unpaired station returns FB for a fixed impossibility.
  const gates=new Uint16Array(28*9);
  for(let u=0;u<28;u++)for(let sign=-1;sign<=1;sign++)for(let ty=0;ty<=2;ty++){
   const m=li[u],z=v[S[u]],key=9*u+3*(sign+1)+ty;let ban=0;
   for(let k=0;k<(m<0?1:10);k++){let l=m<0?-1:LX[k],sp=pos[u]+(l>=0&&v[S[l]]>0),sn=neg[u]+(l>=0&&v[S[l]]<0);
    // JS false/true coercion in sums is numeric.
    let low=z==0?Math.max(sp+(sign>0),sn+(sign<0)-2):live[u];let bad= z<0?(sign<0||sp+(sign>0)>2): z>0?(sign>0||sn+(sign<0)>(S[u]==P0||S[u]==c.p?7:6)):
      (low>2 || low==2 && ((sign>=0&&ty>0)||[...G[u]].some(s=>v[S[s]]>=0&&live[s]>0)||(l>=0&&v[S[l]]>=0&&live[l]>0)));
    if(sign==0&&ty==2&&z>=0&&low>0)bad=true;
    if(bad)ban|=m<0?FB:1<<k;
   }gates[key]=ban;
  }
  const pOnly=pp.map(q=>q.filter(t=>t!=0&&t!=2)),ph=pOnly.map(q=>q.reduce((a,t)=>[a[0]+(v[t]>0),a[1]+(v[t]<0)],[0,0])),xh=xfull.map(q=>q.reduce((a,t)=>[a[0]+(v[t]>0),a[1]+(v[t]<0)],[0,0]));
  for(let y=0;y<71;y++){let z=Pr[y],sg=v[z],p=pOnly[y],u0=3*(sg+1);for(let e=0;e<76;e++){let oi=76*y+e;if(!ok[oi]||!ids[oi])continue;
   let pp=ph[y][0]+xh[e][0],nn=ph[y][1]+xh[e][1],ty=sg==0?Math.max(pp,nn-2):sg<0?2:0;
   if(sg<0&&(nn||pp>2)||sg>0&&pp||ty>2){ids[oi]=0;continue}
   let key=u0+ty,[a,b]=xr[e],g1=gates[9*a+key],g2=gates[9*b+key];
   if(g1==FB||g2==FB||p.some(t=>gates[9*t+key]==FB)){ids[oi]=0;continue}
   ba[oi]|=g1;bb[oi]|=g2;
   if(!j){
    if(c.il[z]>1){let w=c.wl[c.il[z]-2],ta=M[a],tb=M[b];if(ta+tb!=1||!w[S[ta?b:a]]){ids[oi]=0;continue}
      let h=ta?b:a;if(li[h]>=0){let mb=0;for(let t=0;t<10;t++)if(v[L[t]]>=0)mb|=1<<t;(ta?bb:ba)[oi]|=mb}
    }
    if(M[a]&&M[b]&&(c.f[z]!=0||c.r[z]!=0||B.pp[y].some(t=>c.r[t]>=0))){ids[oi]=0;continue}
   }
  }}
 }
 for(let i=0;i<n;i++)if(ids[i]&&ok[i]){let y=(i/76)|0,j=i%76;keys[3*y+(j>>5)]|=1<<(j&31)}
 return {keys,ba,bb}
}
function pop32(v){v-=v>>>1&0x55555555;v=(v&0x33333333)+(v>>>2&0x33333333);return ((v+(v>>>4)&0x0f0f0f0f)*0x01010101)>>>24}
const ROWMASK=(1n<<71n)-1n;
function pop(x){return pop32(Number(x&0xffffffffn))+pop32(Number((x>>32n)&0xffffffffn))+pop32(Number(x>>64n))}
function degreeFeasible(need,tall,Fsets,maybe,forced,nlim){
 if(forced&~maybe)return false;let count=0;
 function solve(sel,free){
  if(++count>nlim)return true; // conservative "unresolved"
  let few=null,fc=1e6;
  for(;;){
   few=null;fc=1e6;let no=0n,yes=0n,bad=false;
   const seln=pop(sel),fn=pop(free),nn=need-seln;
   if(nn<0||nn>fn)return false;
   function req(t,a,b){
    const S=free&t,f=pop(S);
    if(b<0||a>f||a>b){bad=true;return}
    if(!b)no|=S;
    else if(a==f)yes|=S;
    else if(S&&a==b){
     let r=Math.min(a,f-a),cost=r==1?f:r==2?f*(f-1)/2:100+f;
     if(cost<fc){fc=cost;few=[S,a,f,r]}
    }
   }
   req(ROWMASK,nn,nn);
   for(let [t,d]of tall){let rem=d-pop(sel&t);req(t,rem,rem);if(bad)return false}
   for(let [ps,ns,zs,opts]of Fsets){
    let lP=pop(sel&ps),lN=pop(sel&ns),lZ=seln-lP-lN,up=pop(free&ps),un=pop(free&ns),uz=fn-up-un;
    let mi=[100,100,100],ma=[-1,-1,-1];for(let [tp,tn,tz]of opts){
     let p=tp-lP,n=tn-lN,z=tz-lZ;if(p<0||p>up||n<0||n>un||z<0||z>uz)continue;
     mi[0]=Math.min(mi[0],p);mi[1]=Math.min(mi[1],n);mi[2]=Math.min(mi[2],z);
     ma[0]=Math.max(ma[0],p);ma[1]=Math.max(ma[1],n);ma[2]=Math.max(ma[2],z)
    }if(ma[0]<0)return false;req(ps,mi[0],ma[0]);req(ns,mi[1],ma[1]);req(zs,mi[2],ma[2]);if(bad)return false;
   }
   if(yes&no)return false;
   if(!nn||!free)return true;
   if(!(yes|no))break;sel|=yes;free&=~(yes|no);
  }
  if(few&&few[3]<=2){
   let [S,a,f,r]=few,T=S,rest=free&~S,inc=a<=f-a;
   while(T){let x=T&-T;T-=x;if(r==1){if(solve(sel|(inc?x:S&~x),rest))return true}else{
    for(let U=T;U;){let y=U&-U;U-=y;let both=x|y;if(solve(sel|(inc?both:S&~both),rest))return true}
   }}return false
  }
  let x=(few?few[0]:free)&-(few?few[0]:free);return solve(sel|x,free&~x)||solve(sel,free&~x)
 }
 return solve(forced,maybe&~forced)
}
function accurate(B,fs,tids,j,candidate,mode=0){
 const {Pr,xt,S,G,ix,L,LX,ba,bb,xim,xbd,xfull}=B, n=14,maybe=Array(n).fill(0n),must=Array(n).fill(0n),jbit=1n<<BigInt(j);
 let mate=new Int8Array(10);for(const [a,b]of MM[j]){mate[a]=b;mate[b]=a}
 for(let y=0;y<71;y++){
  let _or=0,_and=(1<<14)-1;
  for(let c=0;c<3;c++)for(let mm=candidate[3*y+c]>>>0;mm;){let k=31-Math.clz32((mm&-mm)>>>0);mm=(mm&(mm-1))>>>0;
   const e=(c<<5)+k,[a,b]=xim[e],oi=76*y+e;if(xbd[e]&jbit)continue;
   let ma=a<0?0:1<<mate[a],mb=b<0?0:1<<mate[b];if(ba[oi]&ma||bb[oi]&mb||fs.some(f=>(f.ba[oi]&ma)||(f.bb[oi]&mb)))continue;
   const z=xfull[e],q=1<<xt.indexOf(z[0])|1<<xt.indexOf(z[1]);_or|=q;_and&=q;
  }
  if(!_or)return true;
  for(let k=0;k<14;k++){let yt=1n<<BigInt(y);if(_or>>k&1)maybe[k]|=yt;if(_and>>k&1)must[k]|=yt}
 }
 let T=[...G].map(s=>new Set(s));for(let [a,b]of MM[j]){T[LX[a]].add(LX[b]);T[LX[b]].add(LX[a])}
 let tall=Array.from({length:14},(_,t)=>Pr.reduce((m,z,i)=>E[z-14].includes(t)?m|1n<<BigInt(i):m,0n))
 let fv=[];for(let id of tids){let cs=Cs[id];for(let v of [cs.f,cs.r]){
   let p=0n,n=0n;for(let y=0;y<71;y++){let s=v[Pr[y]];if(s>0)p|=1n<<BigInt(y);if(s<0)n|=1n<<BigInt(y)}
   let pos=new Int8Array(28),neg=new Int8Array(28),min=new Int8Array(28);
   for(let i=0;i<28;i++){for(let a of T[i]){pos[i]+=(v[S[a]]>0);neg[i]+=(v[S[a]]<0)}
    min[i]=v[S[i]]<0?2:v[S[i]]>0?Number(S[i]==P0||S[i]==cs.p):Math.max(pos[i],neg[i]-2)}
   fv.push({v,cs,p,n,z:ROWMASK&~(p|n),pos,neg,min})
 }}
 // prioritize ordinary stations with the tightest supported neighborhood and include both caps.
 let ord=Array.from({length:14},(_,i)=>i).sort((a,b)=>pop(maybe[a]&~must[a])-pop(maybe[b]&~must[b]));
 for(let k of ord){
  let h=ix[xt[k]],need=14-T[h].size;
  if(k<2)continue; // centers 0/2 already known exactly in p chart; skip only as a weakening
  let ti=tall.map((m,t)=>{let d=2-Number(T[t].has(h));for(let a of T[t])d-=T[h].has(a);return [m,d]});
  let ff=[];for(let o of fv){let {v,cs,p,n,z,pos,neg,min}=o,sg=v[S[h]],ops=[];
   let full=sg<0?[2]:sg>0?[Number(S[h]==P0||S[h]==cs.p)]:[0,1,2];
   if(sg==0&&[...T[h]].some(a=>v[S[a]]>=0&&min[a]>0))full=[0,1];
   for(let t of full){let P=t-pos[h],N=(sg<0?0:sg>0?(6+(S[h]==P0||S[h]==cs.p)):t+2)-neg[h],Z=need-P-N;if(P>=0&&N>=0&&Z>=0)ops.push([P,N,Z])}
   if(!ops.length)return true;ff.push([p,n,z,ops])
  }
  if(!degreeFeasible(need,ti,ff,maybe[k],must[k],3000))return true;
 }
 return false
}


// One shared 84-far-label graph for any number of main-role fields and fixed H/J. Integer row propagation only.
const T84=99-15,WORDS=3,MASK3=[0xffffffff,0xffffffff,(1<<20)-1], TIPMASK=Array.from({length:14},()=>[0,0,0]);
for(let i=0;i<84;i++)for(let t of E[i])TIPMASK[t][i>>>5]|=1<<(i&31);
const TOPS=E.map(([a,b])=>[a,b]), POPL=Array.from({length:84},(_,i)=>1<<(i&31));
function ppm(m,w,z){let x=3*w;return pop32(m[x]&z[0])+pop32(m[x+1]&z[1])+pop32(m[x+2]&z[2])}
function ff(P,flow){
 let pos=[0,0,0],neg=[0,0,0],inner=[0,0,0],t=new Array(84);
 for(let i=0;i<84;i++){let z=flow[i+14];if(z>0)pos[i>>>5]|=1<<(i&31);else if(z<0){neg[i>>>5]|=1<<(i&31);if(!E[i].includes(P))inner[i>>>5]|=1<<(i&31)}
  let [a,b]=E[i],sp=Number(flow[a]>0)+Number(flow[b]>0),sn=Number(flow[a]<0)+Number(flow[b]<0);
  let l=z<0?2:z>0?0:sp, h=z<0?2:z>0?0:(sp>0||sn<2?1:2);
  t[i]=[z,l-sp,h-sp,4*z+2+sp-sn]
 }
 return {pos,neg,inner,t,flow}
}
function farFeasible(B,ids,j,nstep=7){
 let fs=[];for(let k of ids){let c=Cs[k];if(!c.fo)c.fo=[ff(c.p,c.f),ff(c.p,c.r)];fs.push(...c.fo)}
 let needed=new Uint32Array(252),allowed=new Uint32Array(252),bad=false,changed=false;
 for(let i=0;i<84;i++)for(let t=0;t<3;t++)allowed[3*i+t]=(MASK3[t] & ~(t==(i>>>5)?POPL[i]:0));
 function bit(i,k,b){
  let n=3*i+(k>>>5),m=3*k+(i>>>5),v=POPL[k],w=POPL[i];
  if(b){if(!(v&allowed[n])){bad=true;return}if(!(needed[n]&v)){changed=true;needed[n]|=v;needed[m]|=w}}
  else{if(v&needed[n]){bad=true;return}if(allowed[n]&v){changed=true;allowed[n]&=~v;allowed[m]&=~w}}
 }
 function setrow(i,S,b){
  for(let t=0;t<3;t++){let x=(b?~needed[3*i+t]:allowed[3*i+t])&S[t];while(x){let k=31-Math.clz32(x&-x);bit(i,t*32+k,b);if(bad)return;x&=x-1}}
 }
 let hmask=[0,0,0],hset=new Set(B.xt.slice(2)),L=B.L.map(z=>z-14);
 for(let z of hset){let i=z-14;hmask[i>>>5]|=POPL[i]}
 let jm=new Int16Array(84).fill(-1);if(j>=0)for(let [a,b]of MM[j]){jm[L[a]]=L[b];jm[L[b]]=L[a]}
 for(let i=1;i<84;i++)bit(0,i,hset.has(i+14)); // X=14 is first far
 if(j>=0)for(let a of hset)for(let b of hset)if(a<b)bit(a-14,b-14,jm[a-14]==b-14);
 for(let f of fs)for(let i=0;i<84;i++){
  let [z,l,h]=f.t[i];if(z) setrow(i,z>0?f.pos:f.neg,false);
  if(!z&&h==0)setrow(i,f.pos,false);
  if(bad)return false;
 }
 let sp=[]; // per-vertex local bounds supplied by every small difference of two signed true sources
 for(let a=0;a<fs.length;a++)for(let b=a+1;b<fs.length;b++){
  let s=0,ab=0,wm0=[0,0,0],wm1=[0,0,0],xx=[];
  for(let k=0;k<99;k++){let h=fs[a].flow[k]-fs[b].flow[k];s+=h*h;ab=Math.max(ab,Math.abs(h));if(k>=14&&k<98&&h){xx.push([k-14,h]);(h>0?wm0:wm1)[(k-14)>>>5]|=POPL[k-14]}}
  if(ab!=1||![14,16,20,22,24].includes(s))continue;
  for(let [i,z]of xx){let w=z>0?wm0:wm1,ctx=E[i].reduce((x,t)=>x+Number(fs[a].flow[t]-fs[b].flow[t]==z),0),hi=(s<=20?0:s==24?1:2)-ctx;
   if(hi<0)return false;if(hi==0)setrow(i,w,false);else sp.push([i,w,0,hi]);
   if(bad)return false;
  }
 }
 function row(i,w,l,h){
  let k=ppm(needed,i,w),p=ppm(allowed,i,w);
  if(k>h||p<l){bad=true;return}
  if(k==h||p==l){
   let n=3*i;for(let t=0;t<3;t++){let x=allowed[n+t]&~needed[n+t]&w[t];while(x){let v=31-Math.clz32(x&-x);bit(i,(t<<5)+v,p==l);if(bad)return;x&=x-1}}
  }
 }
 for(let step=0;step<nstep;step++){changed=false;
  for(let i=0;i<84;i++){
   const [aa,bb]=E[i];
   for(let t=0;t<14;t++){let m=2-Number((aa>>1)==(t>>1))-Number((bb>>1)==(t>>1));row(i,TIPMASK[t],m,m);if(bad)return false}
   if(hset.has(14+i)){let m=Number(L.includes(i));row(i,hmask,m,m);if(bad)return false}
   for(let f of fs){
    let [z,lo,hi,d]=f.t[i];lo=Math.max(lo,ppm(needed,i,f.pos),ppm(needed,i,f.neg)-d);
    hi=Math.min(hi,ppm(allowed,i,f.pos),ppm(allowed,i,f.neg)-d);
    if(lo>hi)return false;row(i,f.pos,lo,hi);row(i,f.neg,lo+d,hi+d);if(bad)return false;
    if(z>0){row(i,f.inner,2,2);if(bad)return false}
    if((f.inner[i>>>5]&POPL[i])!=0){row(i,f.pos,2,2);if(bad)return false}
   }
  }
  for(let [i,w,l,h]of sp){row(i,w,l,h);if(bad)return false}
  for(let i=0;i<84;i++)for(let k=i+1;k<84;k++){
   let u=i*3,v=k*3,b=POPL[k],don=Number((needed[u+(k>>>5)]&b)!=0),pos=Number((allowed[u+(k>>>5)]&b)!=0),common=Number(TOPS[i][0]==TOPS[k][0]||TOPS[i][0]==TOPS[k][1]||TOPS[i][1]==TOPS[k][0]||TOPS[i][1]==TOPS[k][1]);
   let lo=common+pop32(needed[u]&needed[v])+pop32(needed[u+1]&needed[v+1])+pop32(needed[u+2]&needed[v+2]);
   let hi=common+pop32(allowed[u]&allowed[v])+pop32(allowed[u+1]&allowed[v+1])+pop32(allowed[u+2]&allowed[v+2]);
   if(lo>2-don||hi<2-pos)return false;
   if(pos&&!don){if(lo==2)bit(i,k,false);else if(hi==1)bit(i,k,true)}
   if(lo==2-don){for(let t=0;t<3;t++){let q=needed[u+t]&allowed[v+t]&~needed[v+t];while(q){let j=31-Math.clz32(q&-q);bit(k,32*t+j,false);q&=q-1}q=needed[v+t]&allowed[u+t]&~needed[u+t];while(q){let j=31-Math.clz32(q&-q);bit(i,32*t+j,false);q&=q-1}}}
   if(hi==2-pos){for(let t=0;t<3;t++){let q=allowed[u+t]&allowed[v+t]&~(needed[u+t]&needed[v+t]);while(q){let j=31-Math.clz32(q&-q);bit(i,32*t+j,true);bit(k,32*t+j,true);q&=q-1}}}
   if(bad)return false
  }
  if(!changed)break;
 }
 return true
}

let nHfar=0,nJfar=0,nchecked=0,hs=[0,0];
function processH(H,ks,shape){
 let B=makes(H),nn=0,d=0,keep=0,tt=0,Fs={};const {xr,xbd,xim,ba,bb}=B;
 for(let z of ks){let tids=z[0],js=z[1];tt+=js.length;let jj=0n;for(let t of js)jj|=1n<<BigInt(t);
  let fs=tids.map(i=>Fs[i]||(Fs[i]=fieldtab(Cs[i],B))),candidate=new Uint32Array(213).fill(0xffffffff);
  for(let f of fs)for(let a=0;a<213;a++)candidate[a]&=f.keys[a];
  let counts=new Uint8Array(71),order=Array.from({length:71},(_,y)=>y);for(let y of order)counts[y]=pop32(candidate[3*y])+pop32(candidate[3*y+1])+pop32(candidate[3*y+2]);
  order.sort((a,b)=>counts[a]-counts[b]);if(!counts[order[0]])continue;
  for(let y of order){let viable=0n;
   outer: for(let c=0;c<3;c++){let m=candidate[3*y+c]>>>0;while(m){let k=31-Math.clz32((m&-m)>>>0);m=(m&(m-1))>>>0;let e=(c<<5)+k,oi=76*y+e,[a,b]=xim[e],a1=ba[oi],b1=bb[oi];
    for(let f of fs){a1|=f.ba[oi];b1|=f.bb[oi]}
    viable|=jj&~(xbd[e]|(a<0?0n:tables[a][a1])|(b<0?0n:tables[b][b1]));if(viable==jj)break outer;
   }}
   jj=viable;if(!jj)break;
  }
  if(jj){keep++;if(!farFeasible(B,tids,-1))continue;nHfar++;let arr=js.filter(t=>(jj&(1n<<BigInt(t)))!=0n);let uncut=arr.filter(j=>{if(accurate(B,fs,tids,j,candidate))return false;nJfar++;return farFeasible(B,tids,j)});d+=uncut.length;if(uncut.length)lefts.push([shape,H,tids,uncut])}
 }
 return [ks.length,tt,keep,d]
}
rl.on('line',l=>{let part=JSON.parse(l);if(part[0]=='init'){Cs=part[1].map(field);MM=part[2];tables=Array.from({length:10},()=>Array(1024).fill(0n));
 for(let j=0;j<945;j++)for(let [a,b]of MM[j]){tables[a][1<<b]|=1n<<BigInt(j);tables[b][1<<a]|=1n<<BigInt(j)}
 for(let u=0;u<10;u++)for(let m=1;m<1024;m++){let b=m&-m;tables[u][m]=tables[u][b]|tables[u][m^b]}
 }else if(part[0]=='H'){let n=processH(part[2],part[3],part[1]);for(let i=0;i<4;i++)tot[i]+=n[i]}else if(part[0]=='log'){console.log(JSON.stringify([part[1],tot,nHfar,nJfar,lefts.length,require("zlib").deflateSync(JSON.stringify(lefts)).toString("base64")]));lefts=[]}});
