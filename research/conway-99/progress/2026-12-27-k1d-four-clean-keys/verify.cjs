function gfGraph(G,Nb,Vv,FF){
let n=G.length+FF.length,M=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>i===j?0:((i<G.length?(j<G.length?(G[i]>>j&1):(Nb[i]>>(j-G.length)&1)):(j<G.length?(Vv[i-G.length]>>j&1):(FF[i-G.length]>>(j-G.length)&1)))?6:1)));
return M}
function red(M,n){let S=M.map((b,i)=>{let a=new Int8Array(n+n);a.set(b);a[n+i]=1;return a}), invers=[0,1,4,5,2,3,6], piv=[], k=0;
for(let j=0;j<n;j++){let v=k;while(v<n&&!S[v][j])v++;if(v===n)continue;let t=S[k];S[k]=S[v];S[v]=t;let a=S[k],u=invers[a[j]];for(let g=j;g<2*n;g++)a[g]=u*a[g]%7;for(let i=0;i<n;i++)if(i!==k&&S[i][j]){let b=S[i],w=7-b[j];for(let g=j;g<2*n;g++)b[g]=(b[g]+w*a[g])%7}piv.push(j);k++}
return [S,piv]}
function glift(G,Nb,Vv,F){let M=gfGraph(G,Nb,Vv,F), n=M.length,[S,piv]=red(M,n),r=piv.length;

if(r>38)return {no:1,r};let base=S.map(a=>a.slice(n).reduce((t,x)=>t+x,0)%7);let lookup=[];
function doRow(a,i,w,z){let sum=base[i];for(let m=w;m;m&=m-1)sum-=2*a[n+31-Math.clz32(m&-m)];for(let m=z;m;m&=m-1)sum-=2*a[n+29+31-Math.clz32(m&-m)];return (sum%7+7)%7}
let check=(w,z)=>{if(r<=36)return true;for(let j=r;j<n;j++)if(doRow(S[j],j,w,z))return false;
 let co=piv.map((t,j)=>doRow(S[j],j,w,z)),su=co.reduce((t,x)=>t+x,0);let c=i=>i<29?(w>>i&1?6:1):(z>>(i-29)&1?6:1),diag=co.reduce((t,x,j)=>t+x*c(piv[j]),0)%7;if(r===38&&diag)return false;
 let act=piv.map((i,j)=>c(i)===6?j:-1).filter(x=>x>=0);lookup.push({w,z,co,su,d:(7-diag)%7,act});return true};
function fit(){if(r<37)return true;for(let a of (r===38?[1]:[1,3])){let modes=[];for(let v of lookup){for(let t=0;t<7;t++)if(a*t*t%7===v.d)modes.push([v,t])}
 if(modes.length<54)continue;if(modes.length>4000)return true;let banks=[];for(let [v,t] of modes){let bc=-1;for(let k=0;k<banks.length;k++){let use=true;for(let [u,h] of banks[k]){let d=(u.su+a*t*h-v.act.reduce((s,j)=>s+2*u.co[j],0))%7;if(d===1||d===6||d===-1||d===-6){use=false;break}}if(use){bc=k;break}}if(bc<0){banks.push([]);bc=banks.length-1}banks[bc].push([v,t]);if(banks.length>=54)break}if(banks.length>=54)return true}return false}
return {r,check,fit}};

const R=[53,77,83,106,154,166,169,212],N=R.map(x=>x<<8).concat(R.map((_,j)=>R.reduce((a,w,i)=>a+((w>>j&1)<<i),0))),A=Array.from({length:16},(_,i)=>i),pc=x=>{let s=0;for(;x;x&=x-1)s++;return s},v=Array.from({length:65536},(_,z)=>A.filter(i=>z>>i&1)), ed=(i,j)=>N[i]>>j&1,bm=a=>a.reduce((s,i)=>s|1<<i,0),msk=(m,i)=>m>>i&1;
let ext=[];for(let w=0;w<65536;w++){if(pc(w&255)!==pc(w>>8)||pc(w)>4)continue;if(v[w].some(i=>v[w].some(j=>j<i&&pc(N[i]&N[j])>=2-ed(i,j))))continue;if(A.some(i=>pc(w&N[i])>2-msk(w,i)))continue;ext.push(w)}let hi=ext.filter(w=>pc(w)===4),u=[...new Set(hi.map(w=>w&255))],v00=[...new Set(hi.map(w=>w>>8))],ct={},group=[];function gen(n,vused,fields,rest){if(n===8){ct[0]=(ct[0]||0)+1;group.push(fields.slice());return}for(let w of hi)if((w&255)===u[n]&&!vused.includes(w>>8)){let rem=rest.slice(),ok=true;for(let i of v[w&255])for(let j of v[w&65280]){let k=8*i+j-8;if(!rem[k])ok=false;rem[k]--}if(ok)gen(n+1,vused.concat(w>>8),fields.concat(w),rem)}}gen(0,[],[],A.slice(0,8).flatMap(i=>A.slice(8).map(j=>2-ed(i,j))));
const c0mask=new Map;for(let w of ext){let pop=pc(w),L=[];if(pop===0){for(let j=0;j<=11;j++)L[j]=(1n<<BigInt(group.length))-1n}
else{for(let i=0;i<group.length;i++){let k=pop===4?(group[i].includes(w)?1:0):(2-ed(v[w][0],v[w][1])-group[i].filter(z=>(z&w)===w).length);for(let j=1;j<=k;j++)L[j]=(L[j]||0n)|(1n<<BigInt(i))}}c0mask.set(w,L)}
const banksAll=(1n<<BigInt(group.length))-1n;

let cy=[0,3,7,6,2,5,1,4], aut=[];for(let off=0;off<8;off++)for(let sign of [-1,1]){let t=[];for(let j=0;j<8;j++)t[cy[j]]=cy[(off+sign*j+8)%8];for(let j=8;j<16;j++)t[j]=N.indexOf(bm(v[N[j]].map(i=>t[i])),8);if(t.some(z=>z<0))continue;if(!A.every(i=>A.every(j=>ed(i,j)===ed(t[i],t[j]))))throw Error('not a symmetry');aut.push(t)}
function canon(flip){let out=new Map;for(let p=0;p<8;p++)for(let q=8;q<16;q++)for(let r=(flip?8:0);r<(flip?16:8);r++){if([p,q].includes(r)||ed(p,q)||ed(p,r)||ed(q,r))continue;let k=Math.min(...aut.map(t=>256*t[p]+16*t[q]+t[r]));out.set(k,[k>>8,(k>>4)&15,k&15])}return [...out].sort((a,b)=>a[0]-b[0]).map(a=>a[1])}
const xf=canon(false),yf=canon(true);

let cy2=[8];while(cy2.length<8){let i=cy2.at(-1),j=A.find(j=>j>=8&&j!==i&&!cy2.includes(j)&&pc(N[i]&N[j])===1);if(j===undefined)throw Error('cycle');cy2.push(j)}
let sw=[];for(let b=0;b<8;b++)for(let e of [1,-1]){let s=[];for(let j=0;j<8;j++)s[cy[j]]=cy2[(b+8+e*j)%8];for(let j=8;j<16;j++)s[j]=N.indexOf(bm(v[N[j]].map(i=>s[i])));if(A.every(i=>s[i]>=0&&A.every(j=>ed(i,j)===ed(s[i],s[j]))))sw.push(s)}if(sw.length!==8)throw Error('flips');let sh=(a,B)=>{let t=sw[0];let u=[t[a[1]],t[a[0]],t[a[2]]];let k=Math.min(...aut.map(t=>256*t[u[0]]+16*t[u[1]]+t[u[2]]));return B.findIndex(v=>256*v[0]+16*v[1]+v[2]===k)};
let IDs=[];for(let i=0;i<12;i++)for(let j=0;j<12;j++){let g=12*i+j,h=12*sh(yf[j],xf)+sh(xf[i],yf),x=xf[i],y=yf[j];if(pc(N[x[0]]&N[x[2]])===2&&pc(N[y[1]]&N[y[2]])===2&&g<=h)IDs.push(g)};if(IDs.length!==55||sw.length!==8||aut.length!==8||xf.length!==12||yf.length!==12||group.length!==1820)throw Error('rooted orbits or native stocks');
let why={},nCert=0;function trip(x,y,lim=0){let roots=[x,y],m=roots.map(bm),priv=m.map(s=>v[65535^s]),glob=[A.slice(),[]];let nx=16;for(let j of A)glob[1][j]=(y.includes(j)?x[y.indexOf(j)]:nx++);const inds=Array.from({length:29},(_,i)=>i),gg=[...Array(29)].map(()=>0);for(let k of [0,1])for(let i of A)for(let j of v[N[i]])gg[glob[k][i]]|=1<<glob[k][j];
let [p,q,r]=x,f=inds.map(i=>i>=16?0:i<8?1:-1),g=inds.map(i=>{let k=glob[1].indexOf(i);return k===-1?0:k<8?1:-1}),sg=inds.map(i=>3*(i===r)-msk(gg[i],r)-f[i]+g[i]),wsg=inds.map(i=>3*((i===p)-(i===q))-msk(gg[i],p)+msk(gg[i],q)-f[i]-g[i]), sgM=k=>bm(inds.filter(i=>sg[i]===k)), wM=k=>bm(inds.filter(i=>wsg[i]===k)), P=sgM(1),M=sgM(-1),W=[wM(-1),wM(1)],f0=65535,g0=bm(glob[1]);let tags=[],dom=[],err=undefined;
for(let k of [0,1])for(let i of priv[k]){
 let l=1-k,I=glob[k][i],seen=gg[I],needed=bm(roots[l].filter((j,t)=>ed(i,roots[k][t]))),d=[];for(let s of ext){if((s&m[l])!==needed)continue;let add=v[s&(65535^m[l])].reduce((u,j)=>u|1<<glob[l][j],0),nb=seen|add;
 if(roots[k].some((j,h)=>pc(N[i]&N[j])+pc(s&N[roots[l][h]]&~m[l])>2-ed(i,j)))continue;
 let py=pc(nb&P),ny=pc(nb&M);if(sg[I]===1&&py>1||sg[I]===-1&&(ny>2)||sg[I]===0&&py>3)continue;
 // Every missing negative neighbour of I is exterior and precisely adjacent to r.
 let extneg=2-msk(gg[I],r)-pc(gg[r]&nb),want=py+4*sg[I]+2;if(ny+extneg!==want)continue;
 if(sg[I]===-1 && want>2)continue; // true minus degree <=2
 if(wsg[I]!==0&&pc(nb&W[+(wsg[I]>0)])>1)continue;
 d.push({s,add,nb,py,ny});}
 tags.push([k,i,I]);dom.push(d)}

let maps=ext.map(w=>v[w].reduce((u,j)=>u|1<<glob[1][j],0));
let maskList=[...new Set(ext.flatMap(w=>maps.filter(b=>(b&m[0])===(w&m[0])).map(b=>b|w)))],byRoot=x.map(r=>maskList.filter(w=>msk(w,r))), 
cnTotal=0,evenTotal=0,half=0,capCnt=[0,0,0],firstboards=[];

let cols=maskList.filter(w=>{let k=pc(w&P),isN=msk(w,r),u=msk(w,q)-msk(w,p);if(isN?(k<2||k>4):k>3)return false;if(u&&pc(w&W[(u+1)/2])>1)return false;return pc(w&M)+2-isN-pc(w&gg[r])===k-4*isN+2}),wc=cols.map(w=>msk(w,q)-msk(w,p)), kc=cols.map(w=>pc(w&P)), ncols=cols.length;
function bits(cond){let a=[];for(let j=0;j<ncols;j+=28){let block=0;for(let h=0;h<Math.min(28,ncols-j);h++)if(cond(cols[j+h],j+h))block|=1<<h;a.push(block.toString(16).padStart(7,'0'))}return BigInt('0x'+a.reverse().join(''))}
let all=(1n<<BigInt(ncols))-1n, cb=inds.map(i=>bits(w=>msk(w,i))),cb2=inds.map(i=>inds.map(j=>cb[i]&cb[j])),HB=[f0,g0].map(B=>bits(w=>pc(w&B)===4)),Yh=[0,1,2,3,4].map(k=>bits((w,j)=>!msk(w,r)&&kc[j]===k)), SH=[-1,1].map(z=>bits((w,j)=>wc[j]===z&&pc(w&W[(z+1)/2])>0)),WKh=[-1,1].map(z=>bits((w,j)=>wc[j]===z)),fnCache=new Map;
function rowfil(i,nb){let key=i+'|'+nb;if(fnCache.has(key))return fnCache.get(key);
 let a=bits(w=>pc(w&nb)<=2-msk(w,i));
 for(let k of [0,1]){let B=k?g0:f0;if(!msk(B,i)&&pc(nb&B)===4)a&=~(cb[i]&HB[k]);}
 if(!sg[i]){let k=pc(nb&P);if(k>=2)a&=~(cb[i]&Yh[3]);if(k===3)a&=~(cb[i]&Yh[2]);}
 fnCache.set(key,a);return a}
let outsideCost=Array.from({length:12},(_,d)=>bits((w,j)=>kc[j]-2*msk(w,r)>d)),surv=0,tall=0;
let toNat=Array.from({length:2},()=>new Map);
function nmask(w,b){if(!b)return w&65535;w=w&g0;if(toNat[b].has(w))return toNat[b].get(w);let c=0;for(let j of A)if(msk(w,glob[b][j]))c|=1<<j;toNat[b].set(w,c);return c}
function updateStock(st,rows){let r=st.map(z=>[z[0],new Map(z[1])]);for(let [b,x]of rows){let w=nmask(x,b),k=1+(r[b][1].get(w)||0);r[b][1].set(w,k);r[b][0]&=c0mask.get(w)?.[k]||0n;if(!r[b][0])return null}return r}
function bothStocks(st,rows){return updateStock(st,rows.flatMap(x=>[[0,x],[1,x]]))}
function fast(G){let stock=updateStock([[banksAll,new Map],[banksAll,new Map]],inds.flatMap((i)=>[0,1].filter(b=>!msk(b?g0:f0,i)).map(b=>[b,G[i]])));if(!stock)return 'nativeStock29';

 let allowed=all,score=G.map((z,i)=>pc(z&P)-2*(sg[i]===-1));for(let i of inds){allowed&=rowfil(i,G[i]);if(sg[i]===0){let residual=10-3*score[i]-inds.reduce((t,j)=>t+msk(G[i],j)*score[j],0);if(residual<0)return 'budget';if(residual<11)allowed&=~(cb[i]&outsideCost[residual])}}for(let z=0;z<2;z++)if(inds.some(i=>msk(W[z],i)&&pc(G[i]&W[z])))allowed&=~SH[z];
 let rm=inds.map(()=>0),dn=[];for(let i of inds){for(let j=0;j<i;j++){
 let need=2-msk(G[i],j)-pc(G[i]&G[j]);if(need<0)throw Error('pairgraph');if(!need)allowed&=~cb2[i][j];else dn.push([i,j,need])
 }}
 if(dn.some(([i,j])=>!(allowed&cb2[i][j])))return 'empty'; ++tall;

 let row=[];for(let i=0;i<cols.length;i++){}
 let ca=allowed;let valid=[];while(ca){let w=Number(ca&1048575n),j=0;while(w){let u=w&-w;valid.push(20*row.length+31-Math.clz32(u));w-=u}ca>>=20n;row.push(0)}
 


let mut=0;
function transport29(){
 const nn=1+29+406, allM=ext.length, nm=nn+2*allM, mid=new Map(ext.map((w,j)=>[w,j]));
 let tr=Array(nm).fill(0),fixed=Array(nm).fill(0);
 function idij(i,j){return 30+i*(i-1)/2+j}
 tr[0]=70;for(let i of inds){tr[1+i]=14-pc(G[i]);for(let j=0;j<i;j++)tr[idij(i,j)]=2-msk(G[i],j)-pc(G[i]&G[j])}
 for(let u=0;u<nn;u++)fixed[u]=tr[u];for(let b=0;b<2;b++)for(let mi=0;mi<allM;mi++){let w=ext[mi],a=nn+b*allM+mi,k0=stock[b][1].get(w)||0,aa=c0mask.get(w);let max=0,min=0;for(let t=k0+1;t<aa.length;t++){let can=aa[t]||0n;if(stock[b][0]&can)max=t-k0;if(!(stock[b][0]&~can))min=t-k0}
 tr[a]=max;fixed[a]=min}
 let avail=[], cc=[], al=[], au=[],sl=new Int32Array(nm),su=new Int32Array(nm),rev=Array.from({length:nm},()=>[]),srec=[];
 for(let j of valid){let w=cols[j],row=[0],I=inds.filter(i=>msk(w,i));for(let ii=0;ii<I.length;ii++){row.push(1+I[ii]);for(let jj=0;jj<ii;jj++)row.push(idij(I[ii],I[jj]))}for(let b=0;b<2;b++)row.push(nn+b*allM+mid.get(nmask(w,b)));
 let up=Math.min(w?(I.length>2?1:2):11,...row.map(u=>tr[u]));if(!up)continue;let k=al.length;al.push(0);au.push(up);srec.push(j);cc.push(row);for(let u of row){rev[u].push(k);su[u]+=up}}
 let q=tr.map((_,i)=>i),inq=new Uint8Array(nm).fill(1),qq=0;
 while(qq<q.length){let c=q[qq++];inq[c]=0;if(sl[c]>tr[c]||su[c]<fixed[c])return false;
 if(su[c]<=tr[c]&&sl[c]>=fixed[c])continue;
 let lost=su[c]-fixed[c],gain=tr[c]-sl[c];
 for(let j of rev[c]){let vl=al[j],vu=au[j],nL=Math.max(vl,vu-lost),nU=Math.min(vu,vl+gain);if(nL>nU)return false;if(nL!==vl||nU!==vu){al[j]=nL;au[j]=nU;for(let t of cc[j]){sl[t]+=nL-vl;su[t]+=nU-vu;if(!inq[t]){q.push(t);inq[t]=1}}}}
 }
 valid=srec.filter((_,i)=>au[i]>0);
 return true
}if(!transport29())return 'flow29';
function minKeys(){
 let PP=inds.filter(i=>msk(P,i)&&i!==r),MM=inds.filter(i=>msk(M,i)),P7=PP.concat(r),pairs=[];for(let u=0;u<7;u++)for(let v=0;v<u;v++)pairs.push([u,v]);
 let cnt=new Int8Array(21),cln=new Int8Array(21),cap=new Int8Array(21),U=[],h0=MM.filter(m=>pc(G[m]&P)===4).length,anum=PP.reduce((t,i)=>t+pc(G[i]&P),0)/2,hm=Math.min(2,1+anum)-h0;
 for(let [i,u]of PP.entries())U[i]=2-msk(G[r],u)-pc(G[r]&G[u]);for(let k=0;k<pairs.length;k++){let [u,v]=pairs[k].map(j=>P7[j]),X=MM.filter(m=>msk(G[m],u)&&msk(G[m],v));cnt[k]=X.length;cln[k]=+X.some(m=>pc(G[m]&P)===2);cap[k]=2-msk(G[u],v)-pc(G[u]&G[v])}
 let opts=new Set;for(let j of valid){let z=cols[j];if(msk(z,r)){let m=bm(PP.map((u,i)=>msk(z,u)?i:-1).filter(i=>i>=0));if(m)opts.add(m)}}let ws=[...opts].sort((a,b)=>b-a),wp=ws.map(w=>pairs.flatMap(([u,v],k)=>(u===6||msk(w,u))&&msk(w,v)?[k]:[])),val=99,nodes=0;
 function go(j,left,hh,chosen){
 nodes++;if(!left){if(U.some(Boolean))return;let bb=0;for(let k=0;k<21;k++)if(cnt[k]===2&&cln[k]&&!msk(G[P7[pairs[k][0]]],P7[pairs[k][1]]))bb++;val=Math.min(val,bb);return}
 if(j>=ws.length||U.some(u=>u>left))return;
 let n=U.reduce((a,b)=>a+b,0);if(n<left||n>2*left+hh)return;
 for(let t=j;t<ws.length;t++){let w=ws[t],d=pc(w),ids=wp[t];if(d===3&&!hh||chosen.some(m=>pc(m&w)>1)||PP.some((_,i)=>msk(w,i)&&!U[i])||ids.some(k=>!cap[k]))continue;
 let old=[];for(let k of ids){old.push(cln[k]);cap[k]--;cnt[k]++;if(d===1)cln[k]=1}for(let i=0;i<6;i++)U[i]-=msk(w,i);chosen.push(w);
 go(t,left-1,hh-(d===3),chosen);chosen.pop();
 for(let i=0;i<6;i++)U[i]+=msk(w,i);for(let l=0;l<ids.length;l++){let k=ids[l];cap[k]++;cnt[k]--;cln[k]=old[l]}
 }}
 if(hm>=0)go(0,6,hm,[]);return val}
function Bpack(sl){let PS=inds.filter(i=>msk(P,i)),ns=inds.filter(i=>msk(M,i)).map(i=>G[i]&P).concat(sl.map(j=>cols[j]&P)),a=0;for(let i of PS)for(let k of PS)if(k<i&&!msk(G[i],k)){let b=(1<<i)|(1<<k),tt=ns.filter(n=>(n&b)===b);if(tt.length===2&&tt.some(n=>pc(n)===2))a++}return a}
if(minKeys()>3)return 'keys4project';


function back(L,b,n){let x=Array.from(b);for(let i=n-1;i>=0;i--){let w=x[i];for(let j=i+1;j<n;j++)w-=L[j][i]*x[j];x[i]=w/L[i][i]}return x}
function beforePivot(B,i){return back(B, Array.from({length:i},(_,j)=>-B[i][j]),i).concat(1)}
function failInt(xx,rows=[],edg=[]){
 let sa=xx.reduce((q,z)=>q+Math.abs(z),0);if(!Number.isFinite(sa)||sa<=0)return false;
 let sc=6e6/sa, X=xx.map(z=>Math.round(z*sc)),m=X.length,sq=X.reduce((q,z)=>q+z*z,0),sum=X.reduce((q,z)=>q+z,0),Nold=Math.min(29,m);let zz=0;
 for(let i=0;i<Nold;i++){let k=0;for(let w=G[i]&((1<<i)-1);w;w&=w-1)k+=X[31-Math.clz32(w&-w)];zz+=X[i]*k;}
 for(let j=0;j<m-29;j++){let k=0;for(let w=rows[j];w;w&=w-1)k+=X[31-Math.clz32(w&-w)];for(let a=0;a<j;a++)if(edg[j]>>a&1)k+=X[29+a];zz+=X[29+j]*k}
 // ||X||_1 <= 6000023, so all intermediate integers have absolute value below 2^53.
 let Q=27*sq+sum*sum-18*zz;if(Q<0){nCert++;return true}return false}
function badRows(ws,edg,a){let h=Array(29).fill(0);for(let j=0;j<a.length;j++)if(a[j]){let z=vrow(ws[j]).vv;for(let i=0;i<29;i++)h[i]-=a[j]*z[i]}
 return failInt(back(L,h,29).concat(a),ws,edg)}

 let A0=inds.map(i=>inds.map(j=>(i===j?27:0)+1-9*msk(G[i],j))),L=inds.map(()=>new Float64Array(29)),diag=new Float64Array(29),pr=inds.map(i=>i),enable=true;
 for(let i=0;i<29;i++){let d=A0[i][i]+0.000001;for(let k=0;k<i;k++)d-=L[i][k]*L[i][k];if(d< -0.00001&&failInt(beforePivot(L,i)))return 'gram29diag';if(d<=0){enable=false;break}L[i][i]=Math.sqrt(d);for(let j=i+1;j<29;j++){let u=A0[j][i];for(let k=0;k<i;k++)u-=L[i][k]*L[j][k];L[j][i]=u/L[i][i]}}
 let virtual=new Map,angular=new Map;function vrow(w){if(virtual.has(w))return virtual.get(w);let vv=new Float64Array(29),diam=28;for(let i=0;i<29;i++){let u=1-9*msk(w,i);for(let j=0;j<i;j++)u-=vv[j]*L[i][j];vv[i]=u/L[i][i];diam-=vv[i]*vv[i]}let c={vv,d:diam};virtual.set(w,c);return c}
 if(enable){valid=valid.filter(j=>!x.some(i=>msk(cols[j],i))||vrow(cols[j]).d>=-0.0001||!badRows([cols[j]],[0],[1]));}
 function pairZ(w,t){if(!enable)return 3;let k=BigInt(Math.min(w,t))<<29n|BigInt(Math.max(w,t));if(angular.has(k))return angular.get(k);let a=vrow(w),b=vrow(t),x=0;for(let j=0;j<29;j++)x+=a.vv[j]*b.vv[j];let rad=a.d*b.d,ans=0;for(let e of [0,1]){let y=(e?-8:1)-x;if(y*y<=rad+.0001){ans|=1<<e;continue}let l=(a.d+b.d-Math.hypot(a.d-b.d,2*y))/2,v=Math.abs(y)>1e-12?[y,l-a.d]:a.d<=b.d?[1,0]:[0,1];if(!badRows([w,t],[0,e],v))ans|=1<<e}angular.set(k,ans);return ans}

 let rs=[];for(let trial of [1,0])for(let a0 of [r,p,q]){let vlist=valid.filter(j=>msk(cols[j],a0));let left=inds.map(i=>i===a0?0:2-msk(G[i],a0)-pc(G[a0]&G[i])),U=bm(inds.filter(i=>left[i])),D=bm(inds.filter(i=>left[i]===2)),hs=[f0,g0].map(B=>2-inds.filter(j=>msk(G[a0],j)&&!msk(B,j)&&pc(B&G[j])===4).length),local=new Map;
 let choices=new Map,extra=sg[a0]===0?10-3*score[a0]-inds.reduce((t,j)=>t+msk(G[a0],j)*score[j],0):null;
 function rec(U,D,n,opts,sl,kk,h0,h1){
   if(!n){if(U||kk||h0||h1||(a0===r&&Bpack(sl)>3)||!bothStocks(stock,sl.map(j=>cols[j])))return false;let idxs=sl.map((j,i)=>cols[j]&G[a0]?-1:i).filter(i=>i>=0), X=sl.map(j=>vrow(cols[j])), n0=sl.length, match=sl.map(()=>-1);
function fullGram(){if(!enable)return true;let B=Array.from({length:n0},()=>new Float64Array(n0));for(let i=0;i<n0;i++)for(let j=0;j<=i;j++){let y=(i===j?27.000001:0)+1-9*(match[i]===j);for(let k=0;k<29;k++)y-=X[i].vv[k]*X[j].vv[k];for(let k=0;k<j;k++)y-=B[i][k]*B[j][k];if(i===j){if(y<-.0001&&badRows(sl.slice(0,i+1).map(z=>cols[z]),match.slice(0,i+1).map(k=>k<0?0:1<<k),beforePivot(B,i)))return false;if(y<=0)return true;B[i][i]=Math.sqrt(y)}else B[i][j]=y/B[j][j]}return true}
function mt(vs){if(!vs.length)return fullGram();let i=vs[0],w=cols[sl[i]];for(let a=1;a<vs.length;a++){let j=vs[a],t=cols[sl[j]];if(pc(t&w)>1||[f0,g0].some(B=>pc(t&B)===4&&pc(w&B)===4))continue;if(!msk(t,r)&&!msk(w,r)&&pc(w&P)>=2&&pc(t&P)>=2&&(pc(w&P)===3||pc(t&P)===3))continue;match[i]=j;match[j]=i;let z=mt(vs.slice(1,a).concat(vs.slice(a+1)));match[i]=-1;match[j]=-1;if(z)return true}return false}if(!mt(idxs))return false;let key=sl.slice().sort((a,b)=>a-b).join(',');if(!choices.has(key))choices.set(key,sl.slice());return !!trial}
 if(!U||h0<0||h1<0||h0>n||h1>n||kk<0)return false;
 let ok=opts.filter(j=>{let w=cols[j]&~(1<<a0);return !(w&~U)&&!sl.some(i=>pc(w&cols[i])>1||!pairZ(cols[j],cols[i]))});if(!ok.length)return false;
 let best;for(let i of inds)if(msk(U,i)){let bk=ok.filter(j=>msk(cols[j],i));if(!bk.length||msk(D,i)&&bk.length===1&&pc(cols[bk[0]])>2)return false;if(!best||bk.length<best.length)best=bk}
 for(let j of best){let w=cols[j],dw=w&~(1<<a0);if(rec(U&~(dw&~D),D&~dw,n-1,ok,sl.concat(j),kk===null?null:kk-(kc[j]-2*msk(w,r)),h0-(pc(w&f0)===4),h1-(pc(w&g0)===4)))return true}return false
 }
 rec(U,D,6,vlist,[],extra,hs[0],hs[1]);if(!choices.size)return 'ln'+a0;if(!trial)rs[[r,p,q].indexOf(a0)]=[...choices.values()];
 }
 let hsh=new Map;for(let t of rs[2]){let k=t.filter(j=>msk(cols[j],p)).sort((i,j)=>i-j).join(',');if(!hsh.has(k))hsh.set(k,[]);hsh.get(k).push(t)}
for(let s of rs[1]){let k=s.filter(j=>msk(cols[j],q)).sort((i,j)=>i-j).join(',');for(let t of hsh.get(k)||[]){let privateq=t.filter(j=>!msk(cols[j],p));if(s.some(j=>privateq.some(i=>pc(cols[j]&cols[i])>2)))continue;for(let v of rs[0]){if(v.some(i=>s.concat(privateq).some(j=>pc(cols[j]&cols[i])>2)))continue;let V16=v.concat(s,privateq).map(j=>cols[j]),newbits=inds.map(a=>bm(V16.map((w,i)=>msk(w,a)?i:-1).filter(u=>u>=0)));let stock45=bothStocks(stock,V16);if(!stock45||dn.some(([i,j,need])=>pc(newbits[i]&newbits[j])>need))continue;if(V16.some((w,i)=>V16.slice(0,i).some(t=>!pairZ(w,t))))continue;
const V=Array.from({length:16},(_,i)=>i), es=V16.map((z,i)=>V.map((w,j)=>i!==j&&pc(z&V16[j])<=1&&![f0,g0].some(B=>pc(B&z)===4&&pc(B&V16[j])===4)&&!(!msk(z,r)&&!msk(V16[j],r)&&kcOf(z)>=2&&kcOf(V16[j])>=2&&(kcOf(z)===3||kcOf(V16[j])===3))));
function kcOf(w){return pc(w&P)}
let rowD=[],broken=false;
for(let i of V){let z=V16[i],rb=inds.map(j=>2-msk(z,j)-pc(z&G[j])),targ=[rb[r],rb[p],rb[q]],
 poss=V.filter(j=>(pairZ(z,V16[j])&2)&&es[i][j]&&inds.every(u=>!msk(V16[j],u)||rb[u]>0)),tarPol=kcOf(z)-2*msk(z,r);
 let dv=[];function rr(j,bb,l,nd){
 if(l.some(x=>x<0))return;
 if(j===poss.length){if(l.some(x=>x))return;if(inds.some(u=>pc(bb&newbits[u])>rb[u])||V.some(j=>j!==i&&!(pairZ(z,V16[j])&(1<<msk(bb,j)))))return;dv.push(bb);return}
 rr(j+1,bb,l,nd);let v=poss[j],w=V16[v];rr(j+1,bb|(1<<v),l.map((a,k)=>a-msk(w,[r,p,q][k])),nd)}
 rr(0,0,targ,0);if(!dv.length){broken=true;break}rowD.push(dv);
}if(broken)continue;
while(!broken){let ch=false;for(let i of V){let vv=rowD[i].filter(d=>V.every(j=>j===i||rowD[j].some(e=>msk(e,i)===msk(d,j)&&pc(e&d)+pc(V16[i]&V16[j])<=2-msk(d,j))));if(!vv.length){broken=true;break}if(vv.length<rowD[i].length){rowD[i]=vv;ch=true}}if(!ch)break}
if(broken)continue;let ans=false;

function outer45(F,spec=null){const mod=glift(G,newbits,V16,F);if(mod.no)return false;
 const dga=inds.map((b,i)=>inds.map(j=>i===j?14-pc(G[i])-pc(newbits[i]):2-msk(G[i],j)-pc(G[i]&G[j])-pc(newbits[i]&newbits[j]))),dgb=inds.map(i=>V.map((_,j)=>2-msk(V16[j],i)-pc(G[i]&V16[j])-pc(newbits[i]&F[j]))),dgc=V.map((_,i)=>V.map((_,j)=>i===j?14-pc(V16[i])-pc(F[i]):2-msk(F[i],j)-pc(V16[i]&V16[j])-pc(F[i]&F[j])));
 if([dga,dgb,dgc].some(u=>u.some(v=>v.some(t=>t<0))))return false;
 let may=allowed&~(cb[p]|cb[q]|cb[r]);for(let [i,j,n]of dn)if(!dga[i][j])may&=~cb2[i][j];
 let oldW=valid.filter(j=>!x.some(i=>msk(cols[j],i)));let Areq=inds.map(i=>bm(inds.filter(j=>dga[i][j]>0))),Breq=V.map(j=>bm(inds.filter(i=>dgb[i][j]>0))),Creq=V.map(i=>bm(V.filter(j=>dgc[i][j]>0))),Aocc=inds.map(()=>0),Bocc=V.map(()=>0),Cocc=V.map(()=>0);
 let highN=[f0,g0].map(B=>bm(V.filter(i=>pc(V16[i]&B)===4))),nP=V.map(i=>kcOf(V16[i])-2*msk(V16[i],r));let al0=new Map(),visited=0;
 for(let j of oldW){let w=cols[j];if(!bothStocks(stock45,[w]))continue;if(!(may&(1n<<BigInt(j))))continue;let om=G.map((ww,i)=>2-msk(w,i)-pc(w&ww)),nm=V.map(i=>2-pc(w&V16[i]));if(nm.some(d=>d<0))continue;
 let allowN=bm(V.filter(i=>nm[i]>=1 && !(w&~Breq[i])));if(pc(w&f0)===4)allowN&=~highN[0];if(pc(w&g0)===4)allowN&=~highN[1];let l0=om[r],l1=om[p],l2=om[q];
 let code=allowN*27+l0*9+l1*3+l2,zs=al0.get(code);if(!zs){zs=[];for(let z=allowN;;z=(z-1)&allowN){if(pc(z&newbits[r])===l0&&pc(z&newbits[p])===l1&&pc(z&newbits[q])===l2)zs.push(z);if(!z)break}al0.set(code,zs)}
 let budget=10-3*pc(w&P)-inds.reduce((a,i)=>a+msk(w,i)*score[i],0),ow=W.map(a=>pc(w&a)), dO=[];
 for(let z of zs){if(V.some(i=>pc(z&F[i])>nm[i]-msk(z,i)||(msk(z,i)&&(z&~Creq[i]&~(1<<i)))))continue;
 if(inds.some(i=>pc(z&newbits[i])>om[i]))continue;if(V.reduce((a,i)=>a+msk(z,i)*nP[i],0)>budget)continue;
 if(spec&&!spec(w,z)||!mod.check(w,z))continue;
 visited++;
 for(let i of V)if(msk(z,i)){Bocc[i]|=w;Cocc[i]|=z}
 dO.push(z)
 }if(dO.length){for(let i of inds)if(msk(w,i))Aocc[i]|=w}
 }
 return inds.every(i=>!(Areq[i]&~Aocc[i]))&&V.every(i=>!(Breq[i]&~Bocc[i])&&!(Creq[i]&~Cocc[i]))&&mod.fit()}
function complete45(F){
 if(F.length<16){let i=F.length;for(let mask of rowD[i])if(F.every((z,j)=>msk(mask,j)===msk(z,i))){complete45(F.concat(mask));if(ans)return}return}
 if(!enable){ans=outer45(F);return}
 let zz=V16.map(vrow),B=Array.from({length:16},()=>new Float64Array(16));for(let i=0;i<16;i++)for(let j=0;j<=i;j++){let y=(i===j?27.000001:0)+1-9*msk(F[i],j);for(let k=0;k<29;k++)y-=zz[i].vv[k]*zz[j].vv[k];for(let k=0;k<j;k++)y-=B[i][k]*B[j][k];if(i===j){if(y< -.0001&&badRows(V16.slice(0,i+1),F.slice(0,i+1),beforePivot(B,i)))return;if(y<=0){ans=outer45(F);return}B[i][i]=Math.sqrt(y)}else B[i][j]=y/B[j][j];}
 let mmax=0;function addRow(w,z){let zz0=vrow(w),vv=new Float64Array(16),d=zz0.d;if(d<-.0001&&badRows([w],[0],[1]))return false;for(let i of V){let u=1-9*msk(z,i);for(let k=0;k<29;k++)u-=zz0.vv[k]*zz[i].vv[k];for(let k=0;k<i;k++)u-=vv[k]*B[i][k];vv[i]=u/B[i][i];d-=vv[i]*vv[i];if(d<-.0001){let a=back(B,Array.from(vv.slice(0,i+1),z=>-z),i+1).concat(1);return !badRows(V16.slice(0,i+1).concat(w),F.slice(0,i+1).concat(z),a)}}return true}ans=outer45(F,addRow);if(ans)console.log('QUAD '+JSON.stringify({idx:hGlob,G,x,y,p,q,r,f,g,sg,wsg,V16,F,newbits}));
}complete45([]);if(ans)return null}}}return 'joint3'}

function complete(G){let a=0,h=0,h3=0;for(let i of inds){let py=pc(G[i]&P),ny=pc(G[i]&M);if(sg[i]===1)a+=py;if(sg[i]===-1)h+=(py===4);if(sg[i]===0)h3+=(py===3)}if(a>4||h>Math.min(2,1+a/2)||a/2+Math.max(pc(G[p]&P),pc(G[q]&P))+Math.min(pc(G[p]&P),pc(G[q]&P))>6)return'125';let py=G.map(x=>pc(x&P)),pd=py.map((v,i)=>sg[i]===-1?v-2:v),hi=inds.filter(i=>sg[i]===0&&py[i]>=2),neg=inds.filter(i=>sg[i]===-1),pos=inds.filter(i=>sg[i]===1);
if(hi.some(i=>inds.reduce((u,j)=>u+msk(G[i],j)*pd[j],0)>10-3*py[i]))return 'Yzero';
if(hi.some(i=>hi.some(j=>i<j&&a/2+py[i]+py[j]+msk(G[i],j)>6)))return'ypair';
if(neg.some(i=>pd[i]>2 || pd[i]<0 || (pd[i]===2 && neg.some(j=>msk(G[i],j)&&pd[j]===2))))return'ypath';
let es=[0,0];for(let u of pos)for(let v of pos)if(v<u){if(msk(G[u],v)){
 if(pc(G[u]&G[v]&M)===0&&(!msk(G[r],u)&&!msk(G[r],v))&& ((pc(G[u]&G[r])===2&&u!==r)||(pc(G[v]&G[r])===2&&v!==r)))return'yedge';}
}
let pc3=hi.filter(i=>py[i]===3).length;if(hi.length+2*pc3>12-5*(a/2)-h)return'hi';
for(let s of W)if(inds.reduce((a,i)=>a+(msk(s,i)?pc(G[i]&s):0),0)>2)return'020e';return fast(G)}
let n=tags.length,comp=Array.from({length:n},()=>[]);for(let i=0;i<n;i++)for(let j=0;j<i;j++){let [b,u,U]=tags[i],[c,t,T]=tags[j],di=dom[i],dj=dom[j];comp[i][j]=di.map(di=>dj.map(dj=>{if(b===c){if(ed(u,t)&&pc(di.s)===4&&pc(dj.s)===4)return false}else if(msk(di.s,t)!==msk(dj.s,u))return false;let et=msk(di.nb,T);if(pc(di.nb&dj.nb)>2-et)return false;if(et&&sg[U]===0&&sg[T]===0&&(di.py===3&&dj.py>=2||dj.py===3&&di.py>=2))return false;if(sg[U]===1&&sg[T]===1&&et&&di.py+dj.py>2)return false;return true}))}
let cnt=0,nodes=0,passed=0;function rec(ds){nodes++;let change=true;while(change){change=false;for(let i=0;i<n;i++){let tested=ds[i].filter(s=>ds.every((dd,j)=>i===j||dd.some(t=>i>j?comp[i][j][s][t]:comp[j][i][t][s])));if(!tested.length)return;if(tested.length!==ds[i].length){ds[i]=tested;change=true}}}let wh=-1;for(let i=0;i<n;i++)if(ds[i].length>1&&(wh<0||ds[wh].length>ds[i].length))wh=i;
if(wh<0){cnt++;let G=gg.slice();for(let i=0;i<n;i++)G[tags[i][2]]=dom[i][ds[i][0]].nb;let why0=complete(G);if(why0){why[why0]=(why[why0]||0)+1;return;}passed++;return}
for(let d of ds[wh]){let cp=ds.slice();cp[wh]=[d];rec(cp);if(lim&&passed>=lim)return}}
rec(dom.map(z=>z.map((_,i)=>i)));return[nodes,cnt,passed]}
let hGlob;let zsum=[0,0,0],nrun=0;for(let h of IDs){if(process.argv[2]!==undefined&&h%3!==+process.argv[2])continue;hGlob=h;let v=trip(xf[h/12|0],yf[h%12],0);nrun++;if(v[2])throw Error('unresolved '+h+' '+v);for(let i=0;i<3;i++)zsum[i]+=v[i];console.log('TALLY',h,v,'cert',nCert)}console.log('PASS',nrun,zsum,why,'cert',nCert);if(process.argv[2]===undefined && (nrun!==55||String(zsum)!=='128829,65837,0'))throw Error('coverage');