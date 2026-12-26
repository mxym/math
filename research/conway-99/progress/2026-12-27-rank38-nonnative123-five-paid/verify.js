const WORD=Number(process.argv[2]);if(![0,1].includes(WORD))throw new Error("select mother 0 or 1");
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

const WORDS=['aaaaacacaacaaaa','aaaacccacaccaaa'], H=Array.from({length:6},()=>Array(6).fill(0));let ip=0;for(let i=0;i<6;i++)for(let j=0;j<i;j++)H[i][j]=H[j][i]=1+ +(WORDS[WORD][ip++]=='c');
const op=Array.from({length:1<<17},(_,i)=>i==0?0:0);for(let i=1;i<op.length;i++)op[i]=op[i>>1]+(i&1);
function det(M){if(M.length==0)return 1n;return M[0].reduce((s,x,i)=>s+(i%2?-1n:1n)*BigInt(x)*det(M.slice(1).map(q=>q.filter((_,j)=>j!=i))),0n)}
function adj(M){return M.map((_,i)=>M.map((_,j)=>(i+j)%2?-det(M.filter((_,k)=>k!=j).map(w=>w.filter((_,k)=>k!=i))):det(M.filter((_,k)=>k!=j).map(w=>w.filter((_,k)=>k!=i)))))}
let h=H.map((r,i)=>r.map((v,j)=>i==j?14:2*v)),beta=H.map((r,i)=>r.map((v,j)=>i==j?35:v==1?-1:-10)),dh=det(h),db=det(beta),ah=adj(h),ab=adj(beta);if(dh<=0n||db<=0n)throw 1;
const par=Array.from({length:64},(_,i)=>[0,1,2,3,4,5].map(k=>i>>k&1)),v1=par[63],cacheP=new Map, cacheT=new Map;let cp=0,ctot=0;
function dot(x,B,y){return B.reduce((s,row,i)=>s+BigInt(x[i])*row.reduce((t,b,j)=>t+b*BigInt(y[j]),0n),0n)}
function price(spectrum,UM,WM,y){let key=((spectrum*64+UM)*64+WM)*2+(y==1?1:0); if(cacheP.has(key))return cacheP.get(key);let T=par[spectrum].map(k=>-13+18*k),u=par[UM].map(x=>x*y),t=par[UM].map((x,i)=>-4+9*x+18*par[WM][i]);let D=dh*db,rx=56n*D-126n*db*dot(u,ah,u)-dh*dot(t,ab,t),ry=2744n*D-6174n*db*dot(v1,ah,v1)-49n*dh*dot(T,ab,T),delta=BigInt(126*y+14)*D-882n*db*dot(v1,ah,u)-7n*dh*dot(T,ab,t);
let ok=rx>=0n&&ry>=0n&&delta**2n<=rx*ry;cacheP.set(key,ok);return ok}
function psd(M){let last=1n;for(let k=0;k<M.length;k++){let d=M[k][k];if(d<0n)return false;if(!d){if(M[k].slice(k+1).some(x=>x!=0n))return false;continue}for(let i=k+1;i<M.length;i++)for(let j=k+1;j<M.length;j++)M[i][j]=(M[i][j]*d-M[i][k]*M[k][j])/last;last=d}return true}
const pairCache=new Map;function good6(sel,named,M,mate){let q=[];for(let [i,k] of sel)q[i]=named[k];let sp=q.reduce((s,r,i)=>s+((op[r.A]-2)<<i),0), T=par[sp].map(k=>-13+18*k), D=dh*db;
let ry=2744n*D-6174n*db*dot(v1,ah,v1)-49n*dh*dot(T,ab,T), vv=[];
for(let j=0;j<23;j++){let U=q.reduce((s,r,i)=>s+((j<6?r.A>>j&1:r.B>>(j-6)&1)<<i),0),W=q.reduce((s,r,i)=>s+((j<6?r.wp>>j&1:r.wm>>(j-6)&1)<<i),0),y=j<6?1:-1;if(!price(sp,U,W,y))return false;
let ky=sp+';'+U+';'+W+';'+y;if(!cacheT.has(ky)){let u=par[U].map(x=>x*y),t=par[U].map((x,i)=>-4+9*x+18*par[W][i]),rx=56n*D-126n*db*dot(u,ah,u)-dh*dot(t,ab,t),delta=BigInt(126*y+14)*D-882n*db*dot(v1,ah,u)-7n*dh*dot(T,ab,t);cacheT.set(ky,[u,t,rx,delta,ky])}vv.push(cacheT.get(ky))}
let R=Array.from({length:24},()=>Array(24).fill(0n));R[0][0]=ry;for(let i=0;i<23;i++){R[i+1][0]=R[0][i+1]=vv[i][3];R[i+1][i+1]=vv[i][2]}for(let i=0;i<23;i++)for(let j=0;j<i;j++){let [u,t,x,a,ki]=vv[i],[uu,tt,z,b,kj]=vv[j];let edge=(i<6&&j<6?i<2&&j<2:j<6?M[i-6]>>j&1:mate.some(([x,y])=>i==6+x&&j==6+y||i==6+y&&j==6+x));let akey=ki+":"+kj;if(!pairCache.has(akey))pairCache.set(akey,126n*db*dot(u,ah,uu)+dh*dot(t,ab,tt));let r=BigInt(2-18*edge)*D-pairCache.get(akey);R[i+1][j+1]=R[j+1][i+1]=r;if(r*r>x*z||ry*x*z+2n*a*b*r-ry*r*r-x*b*b-z*a*a<0n)return false}return psd(R)}

let counts=[0,0,0,0],worst=0,start=Date.now(),witness=[];
for(let bID=0;bID<boards.length;bID++){
 let M=boards[bID],MM=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]].filter(m=>m.every(([i,j])=>pop(M[i]&M[j])<=1 && [0,1].every(a=>!(M[i]>>a&1&&(M[i]>>(1-a)&1)&&(M[j]>>a&1))&&!(M[j]>>a&1&&(M[j]>>(1-a)&1)&&(M[i]>>a&1)))));let Nmask=Array.from({length:6},(_,i)=>M.reduce((s,v,j)=>s+((v>>i&1)<<j),0));
 let J=pairs.flatMap(z=>Array((z==3?1:2)-M.filter(t=>(z&t)==z).length).fill(z));
 let big=1<<17;
 for(let mate of MM){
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
 let named=Object.values(rows).flat(), n=named.length, cache={};
 function getgood(i,h){let key=i*2+h;if(!cache[key]){let x=named[i];cache[key]=named.map((y,j)=>compatible(x,y,h)&&blindOK(x,y,h))}return cache[key]}
 let any=false;let spectrum=Array.from({length:6},(_,i)=>Array.from({length:n},(_,j)=>j));counts[1]+=n;
 function DFS(rem,sel){if(!rem.length){ctot++;if(!good6(sel,named,M,mate))return false;counts[2]++;if(witness.length<2)witness.push([bID,mate,sel.map(([i,j])=>[i,named[j]])]);return true}
 rem.sort((x,y)=>x[1].length-y[1].length);let [i,opt]=rem[0];for(let j of opt){let next=[];for(let [k,C] of rem.slice(1)){let g=getgood(j,H[i][k]),z=C.filter(t=>g[t]);if(!z.length)break;next.push([k,z])}if(next.length==rem.length-1&&DFS(next,[...sel,[i,j]]))return true}return false}
 any=DFS(spectrum.map((c,i)=>[i,c]),[]);counts[0]++;if(any)counts[3]++;
 }
 if(bID%20==19)console.log('stage',WORD,bID,counts,Math.round((Date.now()-start)/1000))
}
if(boards.length!==137 || counts.join()!=[180,14872,0,0].join() || ctot!==[0,216][WORD])throw Error("unexpected census");
console.log("PASS", WORD, boards.length, counts, ctot, cacheP.size);
