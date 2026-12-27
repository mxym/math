const WORD=Number(process.argv[2]);if(![0,1,2,3].includes(WORD))throw new Error("select mother 0 or 1");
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

const WORDS=["aaaaacacaa","aaaacccaca","aaccaacccc","aaccccccca"], H=Array.from({length:5},()=>Array(5).fill(0));let ip=0;for(let i=0;i<5;i++)for(let j=0;j<i;j++)H[i][j]=H[j][i]=1+ +(WORDS[WORD][ip++]=='c');
const op=Array.from({length:1<<17},(_,i)=>i==0?0:0);for(let i=1;i<op.length;i++)op[i]=op[i>>1]+(i&1);
function psd(M){let last=1n;for(let k=0;k<M.length;k++){let d=M[k][k];if(d<0n)return false;if(!d){if(M[k].slice(k+1).some(x=>x!=0n))return false;continue}for(let i=k+1;i<M.length;i++)for(let j=k+1;j<M.length;j++){let num=M[i][j]*d-M[i][k]*M[k][j];if(num%last)throw Error('nonexact Schur');M[i][j]=num/last}last=d}return true}
let ctot=0;let counts=[0,0,0,0],worst=0,start=Date.now(),witness=[];
for(let bID=0;bID<boards.length;bID++){
 let M=boards[bID],MM=[[[0,1],[2,3]],[[0,2],[1,3]],[[0,3],[1,2]]].filter(m=>m.every(([i,j])=>pop(M[i]&M[j])<=1 && [0,1].every(a=>!(M[i]>>a&1&&(M[i]>>(1-a)&1)&&(M[j]>>a&1))&&!(M[j]>>a&1&&(M[j]>>(1-a)&1)&&(M[i]>>a&1)))));let Nmask=Array.from({length:6},(_,i)=>M.reduce((s,v,j)=>s+((v>>i&1)<<j),0));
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
function joint(sel){let p=sel.length,vv=Array.from({length:2*p},()=>Array(2*p).fill(0n));for(let k=0;k<p;k++)for(let l=0;l<=k;l++){let [i,x]=sel[k],[j,y]=sel[l],bb=k==l?named[x].own:get(x,y,H[i][j]);for(let a=0;a<2;a++)for(let b=0;b<2;b++)vv[2*k+a][2*l+b]=vv[2*l+b][2*k+a]=bb[a][b]}return psd(vv)}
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
 let any=false;let spectrum=Array.from({length:5},(_,i)=>Array.from({length:n},(_,j)=>j));
 function DFS(rem,sel){if(!rem.length){ctot++;if(!joint(sel))return false;counts[2]++;if(witness.length<2)witness.push([bID,mate,sel.map(([i,j])=>[i,named[j]])]);return true}
 rem.sort((x,y)=>x[1].length-y[1].length);let [i,opt]=rem[0];for(let j of opt){let next=[];for(let [k,C] of rem.slice(1)){let g=getgood(j,H[i][k]),z=C.filter(t=>g[t]);if(!z.length)break;next.push([k,z])}if(next.length==rem.length-1&&(sel.length==0||sel.length==4||joint([...sel,[i,j]]))&&DFS(next,[...sel,[i,j]]))return true}return false}
 any=DFS(spectrum.map((c,i)=>[i,c]),[]);counts[0]++;if(any)counts[3]++;
 }
 if(bID%20==19)console.log('stage',WORD,bID,counts,Math.round((Date.now()-start)/1000))
}

if(boards.length!=137||counts.join()!=[180,14872,0,0,13036].join()||ctot!=[1708,1364,0,240][WORD])throw Error('unexpected counts');
console.log("PASS", WORD, boards.length, counts, ctot,witness);
