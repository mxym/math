const zlib=require('node:zlib'),assert=require('node:assert/strict'),range=n=>Array.from({length:n},(_,i)=>i);
function generateNative(){
 const I=range(8),J=I.map(i=>i+8),V=range(16),R=[53,77,83,106,154,166,169,212], E=(x,y)=>(x<8)!==(y<8)?(R[Math.min(x,y)]>>(Math.max(x,y)-8)&1):0;
 let N=V.map(x=>V.reduce((a,y)=>a|(E(x,y)<<y),0)),outer=[];
 for(let m=0;m<65536;m++){let a=pp(m&255),b=pp(m>>8);if(a!==b)continue;let nb=bitIndices(m);if(nb.some(x=>nb.some(y=>x<y&&pp(N[x]&N[y])>=2-E(x,y))))continue;if(V.some(v=>pp(N[v]&m)>2-(m>>v&1)))continue;outer.push(m)}assert.equal(outer.length,113);
 let allow={},tip={};
 for(let p of I)for(let q of J){if(E(p,q))continue;let ra=I.filter(s=>s!==p&&!E(s,q)),rb=J.filter(s=>s!==q&&!E(p,s));for(let a of perms3)for(let b of perms3){
  let L=[p,q,...a.map(i=>ra[i]),...b.map(i=>rb[i])],k=L.slice(2,5).reduce((v,x,r)=>v+L.slice(5).reduce((u,y,c)=>u+(E(x,y)<<(3*r+c)),0),0);if(k!==238&&k!==239)continue;
  let projMask=m=>L.reduce((v,x,j)=>v+((m>>x&1)<<j),0),Pr=I.filter(x=>E(x,q)).sort((x,y)=>projMask(N[x])-projMask(N[y])),Mr=J.filter(x=>E(x,p)).sort((x,y)=>projMask(N[x])-projMask(N[y])),sites=Pr.concat(Mr);
  allow[k]??=[new Set,new Set,new Set];tip[k]??=new Map;for(let s of outer)allow[k][0].add(projMask(s));for(let x of Pr)allow[k][1].add(projMask(N[x]));for(let x of Mr)allow[k][2].add(projMask(N[x]));
  let pat=sites.map(x=>projMask(N[x])),T=sites.map(x=>sites.reduce((v,y,j)=>v+(E(x,y)<<j),0));assert.equal(new Set(pat.slice(0,4)).size,4);assert.equal(new Set(pat.slice(4)).size,4);tip[k].set(JSON.stringify([pat,T]),[pat,T])}}
 return [Object.fromEntries(Object.entries(allow).map(([k,ss])=>[k,[ss.map(t=>[...t]),[]]])),Object.fromEntries(Object.entries(tip).map(([k,d])=>[k,[...d.values()]]))];}
function profiles(c){
 let ix8=range(256),parts=[];for(let a of ix8)if(pp(a)===3)for(let b of ix8)if(pp(b)===3&&!(a&b))parts.push([a,b,255^a^b]);assert.equal(parts.length,560);
 let rep=p=>range(8).map(j=>p.map(t=>t.findIndex(x=>x>>j&1)).join('')).sort().join('-'),from=k=>{let ww=k.split('-');return range(ww[0].length).map(i=>range(3).map(t=>ww.reduce((v,w,j)=>v+((Number(w[i])===t?1:0)<<j),0)))};
 let first=new Set(parts.map(p=>rep([parts[0],p]))),all=new Map;for(let k of first){let P=from(k);for(let p of parts){let a=P.concat([p]);if([[0,1],[0,2],[1,2]].some(([i,j])=>pp(a[i][2]&a[j][2])>1))continue;
  let ok=[[0,1],[0,2],[1,2]].every(([i,j],v)=>{let f=c[v],S=a[i],T=a[j];if(f===0)return S.slice(0,2).every(x=>T.slice(0,2).every(y=>pp(x&y)===1));let o=f-1,dd=[0,1].map(t=>pp(S[t]&T[t^o])),uu=[0,1].map(t=>pp(S[t]&T[t^o^1]));return Math.max(...dd)<=2&&dd[0]+dd[1]>=3&&Math.max(...uu)<=1;});
  if(ok){let key=rep(a);all.set(key,from(key));}}}return [...all.values()];}
function mats(P,M,V,code){let n=22,I=Array.from({length:n},(_,i)=>i),F=I.map(i=>Array.from({length:6},(_,k)=>{let t=k>>1,u=k&1;return i<3?+(i===t):i<11?-(P[t][u]>>(i-3)&1):i<14?-(i===11+t):+(M[t][u]>>(i-14)&1)}));let K=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>{if(i===j)return 16;let a=i>>1,b=j>>1;if(a===b)return 2;if(a>b)[a,b]=[b,a];let z=code[a===0?b-1:2];return z?(z-1===((i^j)&1)?4:0):2}));
let D=[...Array.from({length:6},(_,i)=>[...K[i].map(x=>x*9),...I.map(j=>63*F[j][i])]),...I.map(i=>[...F[i].map(x=>63*x),...I.map(j=>7*(27*(i===j)-9*(V[i]>>j&1)+1))])];return [D,I.map(i=>I.map(j=>11*(4*(i===j)+(V[i]>>j&1))-2))];}
function psd(M){const n=M.length;let Q=M.map(x=>x.map(BigInt)),prev=1n;for(let i=0;i<n;i++){let d=Q[i][i];if(d<0n)return false;if(d===0n){if(Q[i].slice(i+1).some(x=>x!==0n))return false;continue}for(let j=i+1;j<n;j++)for(let k=j;k<n;k++){let z=d*Q[j][k]-Q[i][j]*Q[i][k];if(z%prev!==0n)throw Error('division');Q[j][k]=z/prev;}prev=d;}return true;}
function shores(Ps,c){const jj=[[0,1],[0,2],[1,2]];function get(c,i,j){if(i>j)[i,j]=[j,i];return c[i===0?j-1:2]}
function key(P,perm,flip){let W=Array.from({length:8},(_,i)=>perm.map(a=>{let j=P[a].findIndex(m=>m>>i&1);return j===2?2:j^(flip>>a&1)}).join('')).sort().join('-');return W}
const id=[0,1,2],map=new Map(Ps.map((p,i)=>[key(p,id,0),i])),acts=[];for(let a of id)for(let b of id)for(let z of id){if(new Set([a,b,z]).size<3)continue;let s=[a,b,z];for(let f=0;f<8;f++){let cc=jj.map(([i,j])=>{let k=get(c,s[i],s[j]);return k?1+((k-1)^(f>>s[i]&1)^(f>>s[j]&1)):0});if(cc.join()!=c.join())continue;let act=Ps.map(p=>map.get(key(p,s,f)));if(act.includes(undefined))throw Error('sym');acts.push(act)}}
let see=new Set,reps=[];for(let i=0;i<Ps.length;i++)for(let j=i;j<Ps.length;j++){let k=i*Ps.length+j;if(see.has(k))continue;let n=0;for(let a of acts){let x=a[i],y=a[j];if(x>y)[x,y]=[y,x];let ord=x*Ps.length+y;if(!see.has(ord))n++;see.add(ord);}reps.push([i,j,n])}return reps}
function screen(P,M,c,stop=true){let marks=(Q)=>ix(255).map(j=>Q.reduce((s,u,i)=>s+((u[2]>>j&1)<<i),0)),tP=marks(P),tM=marks(M);let v=Array(8).fill(0),z=Array(8).fill(0),blocks=[],drows={},maxs=[0,0],maxes=[];
for(let k=0;k<3;k++){let [i,j]=J[k],f=c[k]-1;
if(f<0)continue;let miss=[P,M].map(S=>2-(pc[S[i][0]&S[j][0^f]])),misses=[P,M].map(S=>[0,1].map(t=>2-pc[S[i][t]&S[j][t^f]]));if(misses.some((m,b)=>m[0]+m[1]+pc[(b===0?M:P)[i][2]&(b===0?M:P)[j][2]]>1))return [0,0];
for(let t=0;t<2;t++)for(let u=0;u<2;u++)for(let x of ix(P[i][t]&P[j][u]))v[x]|=M[i][t]&M[j][u];}
for(let i=0;i<3;i++)for(let t=0;t<2;t++){let x=ix(P[i][t]),b=M[i][t],y=ix(b),opts=pat.map(g=>x.map((_,r)=>y.reduce((s,c,j)=>s+((g>>(3*r+j)&1)<<c),0))).filter(o=>x.every((j,k)=>(v[j]&b&~o[k])===0));blocks.push([x,b,opts]);}
blocks.sort((a,b)=>a[2].length-b[2].length);
function chk(rv,zv,last){let cv=Array(8).fill(0),cz=last?Array(8).fill(0):null;for(let r=0;r<8;r++){for(let c of ix(rv[r]))cv[c]|=1<<r;if(last)for(let c of ix(zv[r]))cz[c]|=1<<r;}
for(let [s,zz,m,Q] of [[rv,zv,tP,M],[cv,cz,tM,P]]){let inc=0;for(let i=0;i<8;i++){inc+=Math.max(0,pc[s[i]]+pc[m[i]]-4);if(last&&8-pc[zz[i]]+pc[m[i]]<4)return false;for(let j=0;j<i;j++)if(pc[s[i]&s[j]]+pc[m[i]&m[j]]>2)return false;for(let k=0;k<3;k++)if(pc[s[i]&Q[k][2]]+pc[m[i]&(7^(1<<k))]>2)return false;}if(inc>4)return false;}return true;}
if(!chk(v,z,false)||blocks.find(b=>!b[2].length))return [0,0];return [1,Math.min(...blocks.map(b=>b[2].length))];}function insideSets(S){let ed=[];for(let i=0;i<8;i++)for(let j=0;j<i;j++)if(S.every(q=>!(q[0]>>i&1&&q[0]>>j&1)&&!(q[1]>>i&1&&q[1]>>j&1)))ed.push([i,j]);let arr=[[Array(8).fill(0)],[],[]];for(let e of ed){let x=Array(8).fill(0);x[e[0]]|=1<<e[1];x[e[1]]|=1<<e[0];arr[1].push(x);}for(let i=0;i<arr[1].length;i++)for(let j=0;j<i;j++){let x=arr[1][i].map((v,k)=>v|arr[1][j][k]);arr[2].push(x)}return arr}
function reach(P,M,rv,zv,stop=true,c){let W=[P,M],ii=P.map((q,i)=>ix(q[2])),jj=M.map((q,i)=>ix(q[2])), inside=W.map(insideSets);let optsR=Array.from({length:8},(_,v)=>Array.from({length:256},(_,s)=>s).filter(s=>(s&zv[v])===0&&(s&rv[v])===rv[v]));let mark=S=>ix(255).map(i=>S.reduce((m,q,j)=>m|((q[2]>>i&1)<<j),0));let p=mark(P),m=mark(M),cnt=0,first=null;
for(let e=0;e<=2;e++)for(let ip of inside[0][e]){let grow=optsR.map((rr,i)=>rr.filter(s=>pc[s]===4+pc[ip[i]]-pc[p[i]]));if(grow.some(r=>!r.length))continue;
for(let im of inside[1][e]){let cv=Array(8).fill(0),mat=Array(8).fill(0),goal=im.map((x,i)=>4+pc[x]-pc[m[i]]);
let ord=ix(255).slice().sort((i,j)=>grow[i].length-grow[j].length);function walk(z){if(z<8){let i=ord[z];for(let s of grow[i]){let cols=ix(s);if(cols.some(j=>pc[cv[j]]===goal[j]))continue;let pass=true;for(let t=0;t<z;t++){let j=ord[t];if(pc[p[i]&p[j]]+pc[ip[i]&ip[j]]+pc[s&mat[j]]>2-(ip[i]>>j&1)){pass=false;break}}if(!pass)continue;for(let j of cols)cv[j]|=1<<i;mat[i]=s;let yes=walk(z+1);for(let j of cols)cv[j]^=1<<i;if(yes)return true;}return false;}if(cv.some((s,j)=>pc[s]!==goal[j]))return false;
let V=Array(22).fill(0),F=Array(22).fill(0);function edge(x,y){V[x]|=1<<y;V[y]|=1<<x}for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j)edge(i,11+j);for(let i=0;i<8;i++){for(let j of ix(p[i]))edge(3+i,11+j);for(let j of ix(m[i]))edge(14+i,j);for(let j of ix(mat[i]))edge(3+i,14+j);for(let j of ix(ip[i]))edge(3+i,3+j);for(let j of ix(im[i]))edge(14+i,14+j);}
function n(x){return pc[x&255]+pc[(x>>8)&255]+pc[x>>16]}for(let i=0;i<22;i++)for(let j=0;j<i;j++)if(n(V[i]&V[j])>2-(V[i]>>j&1))return false;tt.n++;if(!mats(P,M,V,c).every(psd))return false;tt.ps++;vv.set(V.join(","),V);cnt++;if(!first)first=V.slice();return stop;
}if(walk(0)&&stop)return [cnt,first];}}return [cnt,first];}
const pc=Array.from({length:256},(_,i)=>i?0:0);for(let i=1;i<256;i++)pc[i]=pc[i>>1]+(i&1);
const IX=Array.from({length:256},(_,m)=>Array.from({length:8},(_,i)=>i).filter(i=>(m>>i)&1)),ix=m=>IX[m],J=[[0,1],[0,2],[1,2]],pat=[];for(let i=0;i<512;i++){let cnt=r=>pc[r],e0=[i&7,(i>>3)&7,i>>6],e1=[0,1,2].map(j=>(e0[0]>>j&1)+2*(e0[1]>>j&1)+4*(e0[2]>>j&1));if(e0.every(x=>cnt(x)>=2)&&e1.every(x=>cnt(x)>=2)&&e0.reduce((s,x)=>s+cnt(x),0)<=7)pat.push(i)}if(pat.length!==24)throw Error(pat.length);
function solve(P,M,c,stop=true){let marks=(Q)=>ix(255).map(j=>Q.reduce((s,u,i)=>s+((u[2]>>j&1)<<i),0)),tP=marks(P),tM=marks(M);let v=Array(8).fill(0),z=Array(8).fill(0),blocks=[],drows={},maxs=[0,0],maxes=[];
for(let k=0;k<3;k++){let [i,j]=J[k],f=c[k]-1;
if(f<0)continue;let miss=[P,M].map(S=>2-(pc[S[i][0]&S[j][0^f]])),misses=[P,M].map(S=>[0,1].map(t=>2-pc[S[i][t]&S[j][t^f]]));if(misses.some((m,b)=>m[0]+m[1]+pc[(b===0?M:P)[i][2]&(b===0?M:P)[j][2]]>1))return [0,0];
for(let t=0;t<2;t++)for(let u=0;u<2;u++)for(let x of ix(P[i][t]&P[j][u]))v[x]|=M[i][t]&M[j][u];}
for(let i=0;i<3;i++)for(let t=0;t<2;t++){let x=ix(P[i][t]),b=M[i][t],y=ix(b),opts=pat.map(g=>x.map((_,r)=>y.reduce((s,c,j)=>s+((g>>(3*r+j)&1)<<c),0))).filter(o=>x.every((j,k)=>(v[j]&b&~o[k])===0));blocks.push([x,b,opts]);}
blocks.sort((a,b)=>a[2].length-b[2].length);
function chk(rv,zv,last){let cv=Array(8).fill(0),cz=last?Array(8).fill(0):null;for(let r=0;r<8;r++){for(let c of ix(rv[r]))cv[c]|=1<<r;if(last)for(let c of ix(zv[r]))cz[c]|=1<<r;}
for(let [s,zz,m,Q] of [[rv,zv,tP,M],[cv,cz,tM,P]]){let inc=0;for(let i=0;i<8;i++){inc+=Math.max(0,pc[s[i]]+pc[m[i]]-4);if(last&&8-pc[zz[i]]+pc[m[i]]<4)return false;for(let j=0;j<i;j++)if(pc[s[i]&s[j]]+pc[m[i]&m[j]]>2)return false;for(let k=0;k<3;k++)if(pc[s[i]&Q[k][2]]+pc[m[i]&(7^(1<<k))]>2)return false;}if(inc>4)return false;}return true;}
let leaves=0,nodes=0,first=null;
function go(k,rv,zv){nodes++;if(!chk(rv,zv,k===6))return false;if(k===6){let [yes,mat]=reach(P,M,rv,zv,stop,c);if(!yes)return false;leaves+=yes;if(!first)first=mat;return stop;}let [a,b,opts]=blocks[k];for(let o of opts){if(a.some((r,i)=>(o[i]&zv[r])||(rv[r]&b&~o[i])))continue;let v=rv.slice(),z=zv.slice();for(let i=0;i<3;i++){let r=a[i];v[r]|=o[i];z[r]|=b^o[i];}if(go(k+1,v,z))return true;}return false;}
go(0,v,z);return [leaves,nodes,first];}
const perms3=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];function exterior(V,P,M,allow,c){const ix=x=>{let o=[];while(x){let v=x&-x;o.push(31-Math.clz32(v));x^=v}return o},pc=x=>{x-=x>>>1&1431655765;x=(x&858993459)+(x>>>2&858993459);return((x+(x>>>4)&252645135)*16843009)>>>24;},I=Array.from({length:22},(_,i)=>i);
let fs=Array.from({length:6},(_,k)=>{let i=k>>1,t=k&1,L=[i,11+i,...ix(M[i][t]).map(y=>y+14),...ix(P[i][t]).map(x=>x+3)];let code=L.slice(2,5).reduce((v,x,r)=>v+L.slice(5).reduce((u,y,c)=>u+(((V[x]>>y)&1)<<(r*3+c)),0),0);let src=L;outer:for(let x of perms3)for(let y of perms3){let nL=[L[0],L[1],...x.map(q=>L[2+q]),...y.map(q=>L[5+q])];let z=nL.slice(2,5).reduce((v,x,r)=>v+nL.slice(5).reduce((s,y,c)=>s+((V[x]>>y&1)<<(3*r+c)),0),0);if(z===238||z===239){src=nL;code=z;break outer;}}L=src;let [sets,hist]=allow[code];let ft=I.map(v=>(v===i||L.slice(2,5).includes(v))?1:(v===11+i||L.slice(5).includes(v))?-1:0);
return [L,sets.map(a=>new Set(a)),hist,ft,code]});
let useful=[],D=[],pair=[];for(let i of I)for(let j=0;j<i;j++){let v=2-(V[i]>>j&1)-pc(V[i]&V[j]);if(v<0)throw Error('invalid');if(v)pair.push([v,i,j]);}
let def=I.map(i=>14-pc(V[i])),F=fs.map(x=>x[3]);let R=V.map((_,i)=>I.reduce((s,j)=>s+((i!==j && pc(V[i]&V[j])>=2-(V[i]>>j&1)?1:0)<<j),0));let rows=[];
let prod=(i,j)=>{if((i>>1)===(j>>1))return 2;let l=i>>1,r=j>>1;if(l>r)[l,r]=[r,l];let z=c[l===0?r-1:2];return !z?2:((z-1)===((i^j)&1)?4:0)};
const C=[];for(let i=0;i<6;i++)for(let j=0;j<i;j++){let k=prod(i,j),a=Ftemp(i),b=Ftemp(j),L={};for(let u of [-1,1])for(let v of [-1,1])L[[u,v]]=I.filter(x=>a[x]===u&&b[x]===v);C.push([i,j,k,L]);}
function Ftemp(i){return fs[i][3]}
function row(a){let ds=[0,1,2].map(i=>(a>>(i+11)&1)-(a>>i&1)),active=ds.flatMap((v,i)=>v?[i]:[]);
let raw=fs.map(([L])=>L.reduce((s,v,i)=>s+((a>>v&1)<<i),0));
for(let h=0;h<1<<active.length;h++){let sign=[0,0,0,0,0,0];for(let [j,i]of active.entries())sign[2*i+(h>>j&1)]=ds[i];if(fs.some((f,i)=>!f[1][sign[i]===0?0:sign[i]>0?1:2].has(raw[i])))continue;
let ok=true;for(let [i,j,k,L]of C){let u=sign[i],v=sign[j];if(!u||!v)continue;if(k>0&&(u!==v||L[[u,v]].length>=k/2)||!k&&L[[u,v]].length>=1){ok=false;break;}if(k!==2&&L[[-u,-v]].some(x=>!(a>>x&1))){ok=false;break;}}
if(ok)rows.push([a,sign,raw]);}}
function rec(i,a,ban,b){if(b>0&&i>=11&&b>22-i)return;if(b<0&&i>=11)return;if(i===22){if(b===0)row(a);return}rec(i+1,a,ban,b);if(ban>>i&1)return;let t=a|(1<<i);if(V.some((w,j)=>pc(w&t)>2-(t>>j&1)))return;rec(i+1,t,ban|R[i],b+(i<11?1:-1));}
rec(0,0,0,0);const n=99-22;
let labels=fs.map(x=>x[2]);let observed=fs.map(([L,sets,hist,ft,code])=>{let ob=Array(256).fill(0);for(let i of I)if(!ft[i])ob[L.reduce((s,v,j)=>s+((V[i]>>v&1)<<j),0)]++;return [code,ob];});return {V,pair,def,F,labels,rows,C,observed};}
const pp=x=>{x-=x>>>1&1431655765;x=(x&858993459)+(x>>>2&858993459);return((x+(x>>>4)&252645135)*16843009)>>>24},bitIndices=m=>{let a=[];while(m){let x=m&-m;a.push(31-Math.clz32(x));m^=x}return a;};
function mixed30(o,t,tip,save,quick=false){let W=o.V,F=o.F,c=o.observed[t][0],N=22,Z=W.map((v,i)=>Int8Array.from(W.map((w,j)=>i===j?14-pp(v):2-((v>>j)&1)-pp(v&w))));let need=W.map((w,i)=>-4*F[t][i]-bitIndices(w).reduce((k,x)=>k+F[t][x],0));let stat=[];for(let [pat,TT]of tip[c]){let cand=pat.map((p,j)=>o.rows.filter(([a,ss,r])=>ss[t]==(j<4?1:-1)&&r[t]===p).map(([a,sg])=>[a,sg]));
let ord=bitIndices(255).sort((i,j)=>cand[i].length-cand[j].length||i-j),Wsg=need.slice(),choice=Array(8).fill(0),ss=Array(8).fill(null);let vset=new Set,nodes=0,cons=0,pas=0,ps=0;let suff=Array.from({length:9},()=>[Array(22).fill(0),Array(22).fill(0)]);for(let z=7;z>=0;z--){let j=ord[z],add=cand[j].reduce((a,b)=>a|b[0],0),must=cand[j].reduce((a,b)=>a&b[0],2**22-1);for(let i=0;i<22;i++){let lo=must>>i&1,hi=add>>i&1;suff[z][0][i]=suff[z+1][0][i]+(j<4?lo:-hi);suff[z][1][i]=suff[z+1][1][i]+(j<4?hi:-lo);}}
function rec(z){if(quick&&ps)return;nodes++;if(z===8){cons++;let V=W.map((u,i)=>choice.reduce((v,r,j)=>v+((r>>i&1)<<(22+j)),u)).concat(choice.map((r,j)=>r+(TT[j]<<22)));
for(let i=0;i<30;i++)for(let j=0;j<i;j++)if(pp(V[i]&V[j])>2-(V[i]>>j&1))return;pas++;
let G=F.map((f,k)=>f.concat(ss.map(s=>s[k]))),mats=buildJoint(V,G,o.C);if(!mats.every(psd))return;ps++;if(save)save(V,G);return;}
let j=ord[z],sg=j<4?1:-1;for(let [a,sg6] of cand[j]){
let hits=bitIndices(a);if(ord.slice(0,z).some(k=>pp(a&choice[k])+pp(TT[j]&TT[k])>2-(TT[j]>>k&1)))continue;let safe=true;for(let ii=0;ii<hits.length;ii++)for(let jj=0;jj<ii;jj++)if(Z[hits[ii]][hits[jj]]<=0){safe=false;break}if(!safe)continue;
if(Wsg.some((n,i)=>{let v=n-sg*(a>>i&1);return v<suff[z+1][0][i]||v>suff[z+1][1][i]}))continue;
choice[j]=a;ss[j]=sg6;for(let i of hits){Wsg[i]-=sg;for(let h of hits)if(h<i)Z[i][h]--;}
rec(z+1);for(let i of hits){Wsg[i]+=sg;for(let h of hits)if(h<i)Z[i][h]++;}}
}rec(0);stat.push([nodes,cons,pas,ps]);if(quick&&ps)return stat;}return stat;}
function buildJoint(V,F,C){let n=V.length,I=Array.from({length:n},(_,i)=>i),H=Array.from({length:6},(_,i)=>Array.from({length:6},(_,j)=>i===j?16:null));for(let [i,j,k]of C)H[i][j]=H[j][i]=k;
let D=[...Array.from({length:6},(_,i)=>[...H[i].map(x=>x*9),...I.map(j=>63*F[i][j])]),...I.map(i=>[...F.map(f=>63*f[i]),...I.map(j=>7*(27*(i===j)-9*(V[i]>>j&1)+1))])];return [D,I.map(i=>I.map(j=>11*(4*(i===j)+(V[i]>>j&1))-2))];}
function jointGroups(o,groups){
const n=o.V.length,V=o.V,I=range(n),rbase=V.map((v,i)=>I.map(j=>i===j?14-pp(v):2-(v>>j&1)-pp(v&V[j]))),gg=groups.flatMap((a,t)=>a?[[t,a]]:[]).sort((a,b)=>a[1].length-b[1].length);let nodes=0,leaves=0;
function add(i,rr,pts,done){nodes++;if(i===gg.length){leaves++;return true}const [t,opts]=gg[i],need=[...pts.values()].filter(p=>p.m>>t&1);for(let group of opts){
if(need.some(p=>!group.has(p.id)))continue;
let add=[...group.values()].filter(p=>!pts.has(p.id));if(add.some(p=>p.m&done))continue;
let ok=true,rr1=rr.map(a=>a.slice());for(let p of add){if([...pts.values()].some(q=>pp(p.row&q.row)>2)){ok=false;break}let a=bitIndices(p.row);for(let u of a)for(let v of a)if(u>=v&&--rr1[u][v]<0)ok=false;if(!ok)break}if(!ok)continue;let pp1=new Map(pts);for(let p of add)pp1.set(p.id,p);if(addRec(i+1,rr1,pp1,done|(1<<t)))return true;}return false};const addRec=add;return [add(0,rbase,new Map,0),nodes,leaves];}
function mixedwork(o,TIP){let ord=[0,1,2,3,4,5].sort((a,b)=>TIP[o.observed[a][0]].length-TIP[o.observed[b][0]].length),groups=[],vis=[];for(let t of ord){
let keys=new Map(),st=mixed30(o,t,TIP,(V,F)=>{let v=V.slice(22).map((r,k)=>{let ss=F.map(x=>x[22+k]),m=ss.reduce((a,s,i)=>a+((s!==0?1:0)<<i),0),sg=ss.reduce((a,s)=>a*3+s+1,0),row=r&((1<<22)-1),id=row+2**22*sg;return {row,id,m}}).sort((a,b)=>a.id-b.id);if(new Set(v.map(x=>x.id)).size!==8)throw Error('nonunique tip');keys.set(v.map(x=>x.id).join(','),new Map(v.map(x=>[x.id,x])))});
groups[t]=[...keys.values()];let r=jointGroups(o,groups);vis.push([t,keys.size,...r]);if(!r[0])return [false,vis]}return [true,vis];}

let tt,vv;const [ALLOW,TIP]=generateNative();function census(code,want){let P=profiles(code),orbit=shores(P,code);let n=0,a=0,b=0,r=0,left=0;for(let [i,j] of orbit){if(!screen(P[i],P[j],code)[0])continue;n++;tt={n:0,ps:0};vv=new Map;solve(P[i],P[j],code,false);assert.equal(vv.size,tt.ps);a+=tt.n;b+=tt.ps;for(let V of vv.values()){let o=exterior(V,P[i],P[j],ALLOW,code),ord=range(6).sort((u,v)=>TIP[o.observed[u][0]].length-TIP[o.observed[v][0]].length);
if(!ord.every(t=>mixed30(o,t,TIP,null,true).some(x=>x[3])))continue;r++;if(mixedwork(o,TIP)[0])left++;}}
let res=[P.length,orbit.length,n,a,b,r,left];console.log(code.join(''),res.join(' '));assert.deepEqual(res,want);}
census([0,0,1],[22,49,21,838,657,15,0]);census([1,1,2],[172,1302,15,338,253,0,0]);console.log('PASS one-pair and unbalanced triple-square branches');