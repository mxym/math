const GOAL=4, WORD=4, MODE=Number(process.argv[2]||2);if(![0,1,2].includes(MODE))throw Error('use mode 0,1,2');
const pc=x=>x?1+pc(x&(x-1)):0;function choose(n,k){let out=[];function go(i,x,k){if(!k){out.push(x);return}for(let t=i;t<=n-k;t++)go(t+1,x+(1<<t),k-1)}go(0,0,k);return out}let ms=choose(17,4);
function checkJ(w){let {M,mate,J,sel}=w;let N=M.map(x=>0);N=Array.from({length:23},(_,i)=>i<6?M.reduce((s,z,k)=>s+((z>>i&1)<<(k+6)),(i<2?1<<(1-i):0)):M[i-6]+mate.reduce((s,[j,k])=>s+(j+6==i?1<<(k+6):k+6==i?1<<(j+6):0),0));return J.map((pj,jj)=>{let raw=0,ok=0,states=0,poss=[];for(let m of ms){let nei=pj+(m<<6);let fail=false;for(let a=0;a<23&&!fail;a++){if(pc(N[a]&nei)>2-(nei>>a&1)){fail=true;break}if(nei>>a&1)for(let b=0;b<a;b++)if((nei>>b&1)&&pc(N[a]&N[b])>=2-(N[a]>>b&1)){fail=true;break}}
 if(fail)continue;raw++;
 let opts=sel.map(([p,b,wp,wm,jreq])=>{let u=pc(p&pj),v=pc(b&m),z=pc(wp&pj)+pc(wm&m),o=[];for(let f of [0,1,-1,2]){if((jreq>>jj&1)&&f!=-1)continue;
 if(z&&f)continue;if(f==0&&(u>1||v>1)||f==1&&(u||v>4)||f==-1&&(u>4||v)||f==2&&(u||v))continue;o.push(f)}return o});if(opts.some(a=>!a.length))continue;let nsol=0;
 function rec(zz){let i=zz.length;if(i==sel.length){nsol++;poss.push([m,zz]);return}let [p,b,wp,wm,jreq,hs]=sel[i];for(let f of opts[i]){let bad=false;for(let j=0;j<i;j++){let [q,d,x,y,z]=sel[j],g=zz[j],h=hs[j];if(f*g==-1||pc(p&q)+ +(f==1&&g==1)>h||pc(b&d)+ +(f==-1&&g==-1)>h){bad=true;break}
 let lim=2-h;if(pc(wp&q)+ +(f==2&&g==1)>lim||pc(wm&d)+ +(f==2&&g==-1)>lim||pc(x&p)+ +(g==2&&f==1)>lim||pc(y&b)+ +(g==2&&f==-1)>lim||pc(x&wp)+pc(y&wm)+ +(g==2&&f==2)>2*lim){bad=true;break}}if(!bad)rec([...zz,f])}}rec([]);if(nsol){ok++;states+=nsol}}
 return {raw,ok,states,poss}})}

let nworld=0,wh={};let hist={};let jfail=0,jrecords=[],jpsd=0,nsig=0,jointdead=0;
const pop=x=>x?1+pop(x&(x-1)):0;
function perms(z){return z.length?z.flatMap((x,i)=>perms([...z.slice(0,i),...z.slice(i+1)]).map(a=>[x,...a])):[[]]}
const all=Array.from({length:64},(_,i)=>i);let trip=all.filter(t=>pop(t)==3),pairs=all.filter(t=>pop(t)==2),PER=perms([0,1,2,3,4,5]).filter(p=>p[0]<2&&p[1]<2).map(p=>all.map(x=>p.reduce((s,j,i)=>s+((x>>i&1)<<j),0)));
let ct=0,moms=0,nall=0,rc=0;let boards=[];
function exact(tr,db,pc,sys){let deg=[7,7,6,6,6,6].map((v,i)=>v-tr.reduce((s,j)=>s+(j>>i&1),0)),nd=Array(15).fill(0),loc=0;
  function rec(k){if(k==15){if(deg.some(x=>x))return;loc++;let neg=[...tr];for(let i=0;i<15;i++)for(let j=0;j<nd[i];j++)neg.push(pairs[i]);let code=neg.join(',');if(sys.some(p=>[...tr,...neg.slice(4).map(x=>p[x]).sort((a,b)=>a-b)].join(',')<code))return;boards.push(neg);rc++;return}let z=pairs[k],i=Math.log2(z&-z),j=Math.log2(z-(z&-z));let max=Math.min(pc[k],deg[i],deg[j]);for(let v=0;v<=max;v++){nd[k]=v;deg[i]-=v;deg[j]-=v;
  if(deg.every((d,t)=>d==0||pairs.slice(k+1).some((q,u)=>q>>t&1&&pc[k+1+u])))rec(k+1);
  deg[i]+=v;deg[j]+=v;}}rec(0);nall+=loc;}
function sel(t,k){if(t.length<4){for(let j=k;j<trip.length;j++)sel([...t,trip[j]],j+1);return}ct++;const key=t.join(',');if(PER.some(p=>t.map(v=>p[v]).sort((a,b)=>a-b).join(',')<key))return;let sys=PER.filter(p=>t.map(v=>p[v]).sort((a,b)=>a-b).join(',')==key);let pc=pairs.map(p=>(p==3?1:2)-t.filter(v=>(v&p)==p).length);if(Math.min(...pc)<0)return;
 let mates=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]].filter(m=>m.every(([i,j])=>pop(t[i]&t[j])<=1 && [0,1].every(a=>!(t[i]>>a&1&&(t[i]>>(1-a)&1)&&(t[j]>>a&1))&&!(t[j]>>a&1&&(t[j]>>(1-a)&1)&&(t[i]>>a&1)))));if(!mates.length)return;moms++;exact(t,0,pc,sys)}sel([],0);

const op=Array.from({length:1<<17},(_,i)=>i==0?0:0);for(let i=1;i<op.length;i++)op[i]=op[i>>1]+(i&1);
function psd(M){let last=1n;for(let k=0;k<M.length;k++){let d=M[k][k];if(d<0n)return false;if(!d){if(M[k].slice(k+1).some(x=>x!=0n))return false;continue}for(let i=k+1;i<M.length;i++)for(let j=k+1;j<M.length;j++){let num=M[i][j]*d-M[i][k]*M[k][j];if(num%last)throw Error('nonexact Schur');M[i][j]=num/last}last=d}return true}
let ctot=0;let counts=[0,0,0,0],worst=0,start=Date.now(),witness=[];
for(let bID=0;bID<boards.length;bID++){
 if(process.argv[3] && (bID%Number(process.argv[3]))!=Number(process.argv[4]))continue;let M=boards[bID],MM=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]].filter(m=>m.every(([i,j])=>pop(M[i]&M[j])<=1 && [0,1].every(a=>!(M[i]>>a&1&&(M[i]>>(1-a)&1)&&(M[j]>>a&1))&&!(M[j]>>a&1&&(M[j]>>(1-a)&1)&&(M[i]>>a&1)))));let Nmask=Array.from({length:6},(_,i)=>M.reduce((s,v,j)=>s+((v>>i&1)<<j),0));
 let J=pairs.flatMap(z=>Array((z==3?1:2)-M.filter(t=>(z&t)==z).length).fill(z));
 let big=1<<17;
 for(let mate of MM){
function getK(){let K=Array.from({length:23},(_,i)=>Array.from({length:46},(_,j)=>j>=23?BigInt(+(i==j-23)):BigInt(1+27*(i==j)-9*(i<6&&j<6?i<2&&j<2&&i!=j:i<6?M[j-6]>>i&1:j<6?M[i-6]>>j&1:mate.some(([x,y])=>i==6+x&&j==6+y||i==6+y&&j==6+x)))));let last=1n;for(let k=0;k<23;k++){let p=K[k][k];if(p<=0n)throw Error('not positive chart');for(let i=0;i<23;i++)if(i!=k){let f=K[i][k];for(let j=0;j<46;j++)if(j!=k)K[i][j]=(K[i][j]*p-f*K[k][j])/last;K[i][k]=0n}last=p}if(K.some((row,i)=>row.slice(0,23).some((x,j)=>x!=(i==j?last:0n))))throw Error('left-hand adjugate identity');return [last,K.map(row=>row.slice(23))]}
let [dk,ak]=getK();
const wdot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0n);
function cols(r){let F=Array.from({length:23},(_,j)=>BigInt(j<6?r.A>>j&1:-(r.B>>(j-6)&1))), T=F.map((v,j)=>-4n+9n*(v<0n?-v:v)+18n*BigInt(j<6?r.wp>>j&1:r.wm>>(j-6)&1));r.vec=[F,T];r.proj=[F,T].map(z=>ak.map(row=>wdot(row,z)*63n));r.own=block(r,r,0)}
function block(x,y,h){return [[(h?BigInt(2*h):14n)*dk-wdot(x.vec[0],y.proj[0]),-wdot(x.vec[0],y.proj[1])],[-wdot(x.vec[1],y.proj[0]),126n*(h==0?35n:h==1?-1n:-10n)*dk-wdot(x.vec[1],y.proj[1])]]}
const sOK=x=>x[0][0]>=0n&&x[1][1]>=0n&&x[0][0]*x[1][1]>=x[1][0]**2n;
const comb=new Map;function get(i,j,h){let k=(i*nm+j)*2+h;if(!comb.has(k))comb.set(k,block(named[i],named[j],h));return comb.get(k)}
function joint(sel){let p=sel.length,vv=Array.from({length:2*p},()=>Array(2*p).fill(0n));for(let k=0;k<p;k++)for(let l=0;l<=k;l++){let [x,hs]=sel[k],[y]=sel[l],bb=k==l?named[x].own:get(x,y,hs[l]);for(let a=0;a<2;a++)for(let b=0;b<2;b++)vv[2*k+a][2*l+b]=vv[2*l+b][2*k+a]=bb[a][b]}return psd(vv)}
function ext(r){
 const {A,B}=r, a=op[A],freeP=all[63]^A;let allowP=0,allowM=0,hasB=0,hasA=0;for(let i=0;i<6;i++){if(!(A>>i&1)&&!(B&Nmask[i])){hasB|=1<<i;if(!(i<2&&(A>>(1-i)&1)))allowP|=1<<i}}
 for(let i=0;i<17;i++)if(!(B>>i&1)&&!(M[i]&A)){hasA|=1<<i;let other=mate.flatMap(([j,k])=>i==j?[k]:i==k?[j]:[]);if(!other.some(j=>B>>j&1))allowM|=1<<i}
 const kept=mate.filter(([j,k])=>!(B>>j&1)&&!(B>>k&1)),km=kept.reduce((s,[j,k])=>s|(1<<j)|(1<<k),0); const va=r.v;
 let result=[];for(let wp=allowP;;wp=(wp-1)&allowP){
 const e2=+(!(A&3))+op[hasB&~wp], bnum=op[wp]+(a==2?6:0);
 if(e2<=1&&!(wp&1&&wp&2)&&(!wp||a==3)&&bnum<=op[allowM])
 for(let wm=allowM;;wm=(wm-1)&allowM){
 if(op[wm]==bnum&& kept.length+op[hasA&~wm]==e2+1&& !(km&hasA&~wm)&& !mate.some(([j,k])=>(wm>>k&1)&&(wm>>j&1)) && !Nmask.some((m,i)=>(wp>>i&1)&&(wm&m))){
  result.push({...r,wp,wm,e2});
 }
 if(!wm)break;
 }
 if(!wp)break;
 }return result
}
function blindOK(x,y,h){
 if(h==2)return !((x.wp&(y.A|y.wp))||(x.wm&(y.B|y.wm))||(y.wp&x.A)||(y.wm&x.B));
 return op[x.wp&y.A]<=1&&op[x.wm&y.B]<=1&&op[y.wp&x.A]<=1&&op[y.wm&x.B]<=1&&op[x.wp&y.wp]+op[x.wm&y.wm]<=2;
}
let rows={},hasA={}; for(let A of all)if((op[A]===2||op[A]===3)&&(A&3)!=3){
 let a=op[A],req=M.reduce((s,x,k)=>s+(op[x&A]>=2?1<<k:0),0),jreq=J.reduce((s,x,k)=>s+((x&A)==x?1<<k:0),0), indep=a==3&&M.includes(A),limit=Array(64).fill(0),pat=M.map(v=>v&A);for(let v of all.filter(v=>(v&A)==v))limit[v]=a==2?(v?2:1):indep?(v?1:0):(v==0?1:op[v]==2?2:0);
 for(let j=0;j<J.length;j++)if(jreq>>j&1)limit[J[j]]--;
 if(op[jreq]>a||op[req]>7-a||limit.some(v=>v<0))continue;let pool=[],sels=[];
 for(let k=0;k<17;k++)if(req>>k&1){if(--limit[pat[k]]<0)break}else if(limit[pat[k]]>0)pool.push(k);
 if(limit.some(v=>v<0))continue;
 function act(B,ll,t){
 if(mate.some(([i,j])=>(B>>i&1)&&(B>>j&1)))return;
 if(t==0){if(Nmask.some((v,i)=>!(A>>i&1)&&op[B&v]>1))return;
 
 let r={A,B,J:jreq};{let q=ext(r);if(q.length)sels.push(...q)}return}
 for(let ix=ll;ix<=pool.length-t;ix++){let k=pool[ix],z=pat[k];if(limit[z]<=0)continue;limit[z]--;act(B|(1<<k),ix+1,t-1);limit[z]++}
 }
 act(req,0,7-a-op[req]);if(sels.length)rows[A]=sels;
 }
 function compatible(x,y,h){
 let P=x.A&y.A, b=x.B&y.B, jj=x.J&y.J;if(op[b]+op[jj]>h || op[P]>h)return false;
 for(let i=0;i<6;i++)if(P>>i&1){if(b&~Nmask[i])return false;for(let k=0;k<J.length;k++)if((jj>>k&1)&&!(J[k]>>i&1))return false}
 return true;
 }
 let named=Object.values(rows).flat();counts[1]+=named.length;named.forEach(cols);named=named.filter(x=>sOK(x.own));let n=named.length,nm=n,cache={};counts[4]=(counts[4]||0)+n;
 function getgood(i,h){let key=i*2+h;if(!cache[key]){let x=named[i];cache[key]=named.map((y,j)=>compatible(x,y,h)&&blindOK(x,y,h))}return cache[key]}
 
// Condition all station/field products at a single real J site against the 23-site and eight-field Gram.
// Compute LDL on the residual column gram once. Record nonzero prefix pivots and the echelon row coefficients.
function jp(w,ss,rows){
let p=ss.length,L=2*p,vec=ss.map(([k])=>named[k]),kk=Array.from({length:L},()=>Array(L).fill(0n));
for(let i=0;i<p;i++)for(let j=0;j<=i;j++){let [k,h]=ss[i],[r]=ss[j],bb=i==j?vec[i].own:get(k,r,h[j]);for(let a=0;a<2;a++)for(let b=0;b<2;b++)kk[2*i+a][2*j+b]=kk[2*j+b][2*i+a]=63n*bb[a][b]}
let fac=[],last=1n;
for(let k=0;k<L;k++){let v=kk[k][k];if(v<0n)throw Error('base PSD');if(!v){if(kk[k].slice(k+1).some(e=>e!=0n))throw 1;fac.push([0n,last,[]]);continue}fac.push([v,last,kk[k].slice()]);for(let i=k+1;i<L;i++)for(let j=k+1;j<L;j++)kk[i][j]=(kk[i][j]*v-kk[i][k]*kk[k][j])/last;last=v}
let known=new Map;function evaluate(j,m,st){let key=j+':'+m;if(!known.has(key)){let nm=w.J[j]+(m<<6),x=Array.from({length:23},(_,i)=>BigInt(1-9*(nm>>i&1))),Kx=ak.map(q=>wdot(x,q)),r0=28n*dk-wdot(x,Kx),offset=vec.flatMap(q=>q.vec.map(z=>wdot(z,Kx)));known.set(key,[r0,offset,x,Kx])}let [r0,off,x,Kx]=known.get(key);if(r0<0n)return false;let b=[];for(let i=0;i<p;i++){let f=st[i],u=f==2?0:f,t=-4+9*(f==-1||f==1)+18*(f==2);b.push(63n*(BigInt(u)*dk-off[2*i]),63n*(BigInt(t)*dk-off[2*i+1]))}
let bc=[];for(let k=0;k<L;k++){bc.push(b[k]);let [v,prev,rr]=fac[k];if(!v){if(b[k])return false;continue}r0=(r0*v-b[k]*b[k])/prev;if(r0<0n)return false;for(let i=k+1;i<L;i++)b[i]=(b[i]*v-b[k]*rr[i])/prev}return {diag:r0,bc,x,Kx,nbr:w.J[j]+(m<<6),st,j,idx:0}}
let pools=rows.map((r,j)=>r.poss.map(([m,ss])=>evaluate(j,m,ss)).filter(Boolean));if(pools.some(r=>!r.length))return 0;
let N0=Array.from({length:23},(_,i)=>i<6?M.reduce((s,z,k)=>s+((z>>i&1)<<(k+6)),(i<2?1<<(1-i):0)):M[i-6]+mate.reduce((s,[j,k])=>s+(j+6==i?1<<(k+6):k+6==i?1<<(j+6):0),0));
let triples3=choose(17,3);function single0(){let stock=Array.from({length:6},()=>[]);for(let p0=0;p0<6;p0++){let p1=1<<p0;for(let m of triples3){let nm=p1+(m<<6);let bad=false;for(let a=0;a<23&&!bad;a++){if(pc(N0[a]&nm)>2-(nm>>a&1)){bad=true;break}if(nm>>a&1)for(let b=0;b<a;b++)if((nm>>b&1)&&pc(N0[a]&N0[b])>=2-(N0[a]>>b&1)){bad=true;break}}if(bad)continue;
  let opts=vec.map(q=>{let ph=pc(q.A&p1),mh=pc(q.B&m),wn=pc(q.wp&p1)+pc(q.wm&m);return [-1,0,1,2].filter(f=>(!wn||f==0)&&(f==1?ph==0&&mh<=4:f==-1?ph<=4&&mh==0:f==0?ph<=1&&mh<=1:!ph&&!mh))});
  function gen(st){let a=st.length;if(a<p){for(let f of opts[a]){let q=vec[a],allowed=true;for(let b=0;b<a;b++){let v=vec[b],g=st[b],h=ss[a][1][b],w=2-h;if(f*g==-1||pc(q.A&v.A)+ +(f==1&&g==1)>h||pc(q.B&v.B)+ +(f==-1&&g==-1)>h||pc(q.wp&v.A)+ +(f==2&&g==1)>w||pc(q.wm&v.B)+ +(f==2&&g==-1)>w||pc(v.wp&q.A)+ +(g==2&&f==1)>w||pc(v.wm&q.B)+ +(g==2&&f==-1)>w||pc(q.wp&v.wp)+pc(q.wm&v.wm)+ +(g==2&&f==2)>2*w){allowed=false;break}}if(allowed)gen([...st,f])}return}
    // Temporarily expose this single-parent chart as a generic fifth slot to evaluate.
    let j=4+p0;w.J[j]=p1;let a1=evaluate(j,m,st);w.J.length=4;if(a1)stock[p0].push({m,...a1})}
 gen([])
 }}return stock}
let singles;let singleMemo=new Map;function attainable(p0,cho){let pats=cho.filter(u=>u.nbr>>p0&1).map(u=>u.st), key=[p0,...pats.map(t=>t.join(''))].join('/');if(singleMemo.has(key))return singleMemo.get(key);
let minor=N0[p0],r=14-pc(minor)-pats.length;let req=vec.flatMap((q,k)=>{let tag=q.A>>p0&1?1:q.wp>>p0&1?2:0;
return [1,-1,2].map(f=>{let b=f==1?+(tag==0):f==-1?tag==0?1:tag==1?4:0:tag==0?3:0;let known=f==1?pc(q.A&minor):f==-1?pc(q.B&(minor>>6)):pc(q.wp&minor)+pc(q.wm&(minor>>6));for(let st of pats)known+=+(st[k]==f);return b-known})});
if(req.some(x=>x<0)){singleMemo.set(key,false);return false}
let weights=[1,-1,2], candidates=singles[p0].map(q=>[q.m,q.st.flatMap((f,i)=>f==0?[]:[3*i+weights.indexOf(f)])]).filter(([,tt])=>tt.every(x=>req[x]>0));
for(let t=0;t<req.length;t++)if(req[t]>new Set(candidates.filter(([,ts])=>ts.includes(t)).map(a=>a[0])).size){singleMemo.set(key,false);return false}
let tt=Array.from(new Map(candidates.map(([,w])=>[w.join(),w])).values()),memo=new Map;
function rec(req,r){if(!r)return !req.some(x=>x);let ii=req.findIndex(x=>x);if(ii==-1)return true;let k=req.join(',')+'/'+r;if(memo.has(k))return memo.get(k);for(let sig of tt)if(sig.includes(ii)&&sig.every(j=>req[j])){let n=req.slice();for(let t of sig)n[t]--;if(rec(n,r-1)){memo.set(k,true);return true}}memo.set(k,false);return false}
let ok=rec(req,r);singleMemo.set(key,ok);return ok};let physMemo=new Map;
function eachCap(tags){let out=[];for(let i=0;i<p;i++){out.push(+(tags[i]==1),+(tags[i]==-1),+(tags[i]==2));for(let j=0;j<i;j++){let x=tags[i],y=tags[j];for(let [a,b] of [[1,1],[-1,-1],[2,1],[2,-1],[1,2],[-1,2],[2,2]])out.push(+(x==a&&y==b))}}return out}
let cap=[];for(let i=0;i<p;i++){cap.push(7,7,15);for(let j=0;j<i;j++){let h=ss[i][1][j],v=2-h;cap.push(h,h,v,v,v,v,2*v)}}for(let n=0;n<23;n++){let tags=vec.map(q=>n<6?q.A>>n&1?1:q.wp>>n&1?2:0:q.B>>(n-6)&1?-1:q.wm>>(n-6)&1?2:0),z=eachCap(tags);cap=cap.map((v,i)=>v-z[i])}
function costs(p0,cho){let pats=cho.filter(u=>u.nbr>>p0&1).map(u=>u.st),key=[p0,...pats.map(t=>t.join(''))].join('/');if(physMemo.has(key))return physMemo.get(key);let n=N0[p0],r=14-pc(n)-pats.length,order=[1,-1,2],req=vec.flatMap((q,k)=>{let tag=q.A>>p0&1?1:q.wp>>p0&1?2:0;return order.map(f=>{let b=f==1?+(tag==0):f==-1?tag==0?1:tag==1?4:0:tag==0?3:0;let a=f==1?pc(q.A&n):f==-1?pc(q.B&(n>>6)):pc(q.wp&n)+pc(q.wm&(n>>6));for(let v of pats)a+=+(v[k]==f);return b-a})});if(req.some(v=>v<0))return null;
let pats2=new Map;for(let u of singles[p0])if(!pats2.has(u.st.join()))pats2.set(u.st.join(),u.st);let types=Array.from(pats2.values()).map(st=>[st,st.flatMap((f,i)=>f==0?[]:[i*3+order.indexOf(f)]),eachCap(st)]).filter(([st,ti])=>ti.every(i=>req[i]>0)).filter(([st,ti])=>ti.length);
let base=Array(cap.length).fill(0),mi=Array(cap.length).fill(Infinity),rs=false;function rec(k,r){if(k==types.length||r==0){if(req.some(v=>v))return;rs=true;for(let i=0;i<mi.length;i++)mi[i]=Math.min(mi[i],base[i]);return}let [,ii,vc]=types[k],a=Math.min(r,...ii.map(i=>req[i]));for(let t=0;t<=a;t++){rec(k+1,r-t);if(t<a){for(let i of ii)req[i]--;for(let i=0;i<vc.length;i++)base[i]+=vc[i]}}for(let i of ii)req[i]+=a;for(let i=0;i<vc.length;i++)base[i]-=a*vc[i]}rec(0,r);let ans=rs?mi:null;physMemo.set(key,ans);return ans}
function testCap(cho){let avail=cap.slice();for(let q of cho){let t=eachCap(q.st);for(let i=0;i<avail.length;i++)avail[i]-=t[i]}for(let c=0;c<6;c++){let t=costs(c,cho);if(!t)return false;for(let i=0;i<avail.length;i++)avail[i]-=t[i]}return Math.min(...avail)>=0}
let allN=0;for(let p of pools)for(let u of p)u.idx=allN++;
let rem=pools.sort((u,v)=>u.length-v.length),rsCache=new Map;
function cross(u,t,adj){let key=(u.idx*allN+t.idx)*2+adj;if(rsCache.has(key))return rsCache.get(key);let v=BigInt(1-9*adj)*dk-wdot(u.x,t.Kx);for(let k=0;k<L;k++){let [p,last]=fac[k];if(p)v=(v*p-u.bc[k]*t.bc[k])/last}rsCache.set(key,v);return v}
function budget(cho){for(let i=0;i<p;i++)for(let j=0;j<i;j++){let x=vec[i],y=vec[j],h=ss[i][1][j],w=2-h,up=h-op[x.A&y.A],un=h-op[x.B&y.B],b1=w-op[x.wp&y.A],b2=w-op[x.wm&y.B],b3=w-op[y.wp&x.A],b4=w-op[y.wm&x.B],bb=2*w-op[x.wp&y.wp]-op[x.wm&y.wm];for(let u of cho){let f=u.st[i],g=u.st[j];if(f==1&&g==1)up--;if(f==-1&&g==-1)un--;if(f==2&&g==1)b1--;if(f==2&&g==-1)b2--;if(g==2&&f==1)b3--;if(g==2&&f==-1)b4--;if(f==2&&g==2)bb--}if(Math.min(up,un,b1,b2,b3,b4,bb)<0)return false}return true}
function fdfs(cho,NN,Gs){let i=cho.length;if(i==rem.length){if(MODE==0)return true;if(!singles)singles=single0();nworld++;return [0,1,2,3,4,5].every(p0=>attainable(p0,cho)) && (MODE==1||testCap(cho))};for(let u of rem[i]){if(!budget([...cho,u]))continue;if(singles && ![0,1,2,3,4,5].every(p0=>{let nex=[...cho,u];return rem.slice(i+1).some(zz=>zz[0].nbr>>p0&1)||attainable(p0,nex)}))continue;for(let am=0;am<(1<<i);am++){let ok=true;for(let j=0;j<i;j++){let v=cho[j],edge=am>>j&1;if(pc(v.nbr&u.nbr)>2-edge){ok=false;break}if(edge&&u.st.some((f,k)=>f&&v.st[k]&&(f==2||v.st[k]==2||f==v.st[k]))){ok=false;break}}if(!ok)continue;
 let NN2=NN.slice();let nb=u.nbr+(am<<23), cur=23+i;for(let j=0;j<cur;j++)if(nb>>j&1)NN2[j]|=1<<cur;NN2.push(nb);
 for(let j=0;j<cur&&ok;j++){if(pc(NN2[j]&nb)>2-(nb>>j&1)){ok=false;break}if(nb>>j&1)for(let k=0;k<j;k++)if((nb>>k&1)&&pc(NN2[j]&NN2[k])>2-(NN2[j]>>k&1)){ok=false;break}}if(!ok)continue;
 for(let j=0;j<=i&&ok;j++){let v= j==i?u:cho[j],n=NN2[23+j];
 for(let k=0;k<p;k++){let q=vec[k],f=v.st[k],ph=pc(q.A&n),mh=pc(q.B&(n>>6));for(let t=0;t<=i;t++)if(n>>(23+t)&1){let g=(t==i?u:cho[t]).st[k];ph+=+(g==1);mh+=+(g==-1)}let pl=f==0?1:f==-1?4:0,ml=f==0?1:f==1?4:0;if(ph>pl||mh>ml){ok=false;break}}}if(!ok)continue;
 let cc=cho.map((v,j)=>cross(u,v,am>>j&1));if(cc.some((x,j)=>x*x>u.diag*cho[j].diag))continue;let G2=Gs.map((v,j)=>[...v,cc[j]]);G2.push([...cc,u.diag]);if(i>1&&!psd(G2.map(v=>v.slice())))continue;if(fdfs([...cho,u],NN2,G2))return true;
 }}return false}return fdfs([],N0,[])?2:1; }
let pairOK=new Map;function geth(x,y){let key=x*n+y;if(!pairOK.has(key)){let a=[];for(const h of [1,2])if(compatible(named[x],named[y],h)&&blindOK(named[x],named[y],h)&&joint([[y,[]],[x,[h]]]))a.push(h);pairOK.set(key,a)}return pairOK.get(key)}
 function dfs(sel,opts){for(let k=0;k<opts.length;k++){let [x,hs]=opts[k],ss=[...sel,[x,hs]];if(ss.length>2&&!joint(ss))continue;if(ss.length==GOAL){ctot++;let w={bID,M,mate,J,sel:ss.map(([i,h])=>[named[i].A,named[i].B,named[i].wp,named[i].wm,named[i].J,h])};let r=checkJ(w);if(r.some(q=>!q.states)){jfail++;if(GOAL==5)jrecords.push([bID,r.map(q=>[q.raw,q.ok,q.states])])}else {let code=jp(w,ss,r);if(!code)jpsd++;else if(code==1)jointdead++;else {nsig++;if(witness.length<10)witness.push(w);if(!hist[bID])hist[bID]=0;hist[bID]++}}continue}let next=[];for(let j=k+1;j<opts.length;j++){let [y,hh]=opts[j];if(y<=x)continue;for(let h of geth(y,x))next.push([y,[...hh,h]])}if(next.length)dfs(ss,next)}}dfs([],named.map((x,i)=>[i,[]]));counts[0]++;
 }
 if(bID%20==19)console.log('stage',WORD,bID,counts,Math.round((Date.now()-start)/1000))
}

if(!process.argv[3]&&(boards.length!=137||counts.join()!=[180,14872,0,0,13036].join()||ctot!=1955||jfail!=263||jpsd!=1498||nsig!=[47,2,0][MODE]))throw Error('unexpected universal quartet census');
console.log("PASS", WORD, boards.length, counts, ctot,jfail,jpsd,jointdead,nsig,witness.length,JSON.stringify(hist),JSON.stringify(witness));
