'use strict';const arg=JSON.parse(process.argv[2]||'{}');const known=arg.words??[[0,0,2,2,4,4],[0,1,3,4,2,5],[0,5,4,1,2,2],[0,2,2,5,5,0],[0,3,4,5,3,1]], OLD=arg.edges??[[0,1],[2,3]];
const R=[],loc=[],LX=[];function mk(xs){if(xs.length===6){if([0,1,2].some(c=>xs.filter(t=>(t>>1)===c).length!==2))return;if(xs[0]!==0)return;R.push(xs.slice());let q=0;for(let v of xs)q=6*q+v;LX[q]=R.length-1;loc.push(xs.findIndex((v,i)=>i>0&&v<2)*2-2+xs[xs.findIndex((v,i)=>i>0&&v<2)]);return}for(let k=0;k<6;k++)mk([...xs,k])}mk([]);const nn=R.length;if(nn!==960)throw Error('bank');const menu=Array.from({length:10},(_,i)=>loc.map((p,j)=>p===i?j:-1).filter(j=>j>=0));
const R0=new Int8Array(nn*nn),RM=new Int16Array(nn*nn),RP=new Int16Array(nn*nn),ME=new Int8Array(nn*nn);
const mod=x=>(x%7+7)%7, inv=[0,1,4,5,2,3,6],square=x=>x===1||x===2||x===4;
for(let i=0;i<nn;i++)for(let j=0;j<=i;j++){let ds=0,E=0,T=0,meet=0;for(let k=0;k<6;k++){const a=R[i][k],b=R[j][k],sg=((a^b)&1)?-1:1;ds+=sg;if((a>>1)===(b>>1)){E++;T+=sg;if(a===b)meet++}}let l=nn*i+j,h=nn*j+i;R0[l]=R0[h]=mod(1+ds+E+2*T);RM[l]=RM[h]=25-3*ds-10*E-6*T;RP[l]=RP[h]=2+2*ds-5*E-10*T;ME[l]=ME[h]=meet}
function finite(a,n){let r=0,d=1;let tab=Int8Array.from(a);function sw(i,j){if(i===j)return;for(let k=0;k<n;k++){let t=tab[i*n+k];tab[i*n+k]=tab[j*n+k];tab[j*n+k]=t}for(let k=0;k<n;k++){let t=tab[k*n+i];tab[k*n+i]=tab[k*n+j];tab[k*n+j]=t}}while(r<n){let u=r;while(u<n&&!tab[u*n+u])u++;if(u<n){sw(r,u);let v=tab[r*n+r];d=mod(d*v);for(let i=r+1;i<n;i++){let z=mod(tab[i*n+r]*inv[v]);for(let k=i;k<n;k++){let t=mod(tab[i*n+k]-z*tab[r*n+k]);tab[i*n+k]=tab[k*n+i]=t}}r++}else{let i=-1,j=-1;for(let h=r;h<n&&i<0;h++)for(let k=h+1;k<n;k++)if(tab[h*n+k]){i=h;j=k;break}if(i<0)break;sw(r,i);sw(r+1,j);let v=tab[r*n+r+1];d=mod(-d*v*v);for(let h=r+2;h<n;h++){let p=mod(tab[h*n+r]*inv[v]),q=mod(tab[h*n+r+1]*inv[v]);for(let k=h;k<n;k++){let t=mod(tab[h*n+k]-p*tab[(r+1)*n+k]-q*tab[r*n+k]);tab[h*n+k]=tab[k*n+h]=t}}r+=2}if(r>7)return [-1,0]}return [r,d]}
function sig(m,n){let t=Array.from(m,BigInt),den=1n;for(let i=0;i<n;i++){let d=t[n*i+i];if(d<=0n){if(d<0n)return false;for(let j=i+1;j<n;j++)if(t[i*n+j])return false;continue}for(let j=i+1;j<n;j++)for(let k=j;k<n;k++){let v=(d*t[j*n+k]-t[i*n+j]*t[i*n+k])/den;t[j*n+k]=t[k*n+j]=v}den=d}return true}
let rrows=known.map(x=>LX[x.reduce((a,k)=>6*a+k,0)]),ports=rrows.map(i=>loc[i]),mt=new Int8Array(10).fill(-1),cm=new Int8Array(10),cc=new Int8Array(30),ct={};for(let l of ports)cm[l]=1;for(let i of rrows)for(let k=1;k<6;k++)cc[6*(k-1)+R[i][k]]++;for(let[i,j]of OLD){if(i>=rrows.length||j>=rrows.length)continue;mt[ports[i]]=ports[j];mt[ports[j]]=ports[i]}
const ctadd=n=>ct[n]=(ct[n]||0)+1,debug=arg.debug??0,preds=arg.looseReal??false;let matsz=Array.from({length:11},(_,n)=>new Int8Array(n*n)), matm=Array.from({length:11},(_,n)=>new Int16Array(n*n)),matp=matm.map(m=>new Int16Array(m.length));const m7=[1,2,2,2,2,2,2,2,3,4,5];

// Full far-capacity calculation (independent of real floating point).
const YW=[];for(let n=0;n<46656;n++){let h=n,w=Array(6);for(let k=5;k>=0;k--){w[k]=h%6;h=Math.floor(h/6)}if(w[0]!==0&&[0,1,2].every(c=>w.filter(v=>(v>>1)==c).length===2))YW.push(w)}
const ny=YW.length,YM=new Int8Array(nn*ny),YG=new Int8Array(nn*ny),yb=Int8Array.from(YW,w=>((w[0]>>1)===0||!(w[0]&1))?1:2);if(ny!==4800)throw Error('far-count')
for(let i=0;i<nn;i++)for(let j=0;j<ny;j++){let e=0,s=0,t=0,ov=0;for(let k=0;k<6;k++){let a=R[i][k],b=YW[j][k],ds=(a^b)&1?-1:1;s+=ds;if((a>>1)===(b>>1)){e++;t+=ds}ov+=Number(a===b)}YG[i*ny+j]=mod(1+s+e+2*t);YM[i*ny+j]=ov}
const pa=(i,v)=>6*i+v,need=(x,y)=>((x%6)>>1)===((y%6)>>1)?1:2
function invert(a,p){let n=p.length,b=Array.from({length:n},(_,i)=>p.map(j=>a[10*p[i]+j]).concat(Array.from({length:n},(_,j)=>Number(i===j))));for(let i=0;i<n;i++){let h=i;while(h<n&&!b[h][i])h++;if(h===n)throw Error('basis');[b[h],b[i]]=[b[i],b[h]];let q=inv[b[i][i]];for(let j=0;j<2*n;j++)b[i][j]=mod(b[i][j]*q);for(let h=0;h<n;h++)if(h!==i){let q=b[h][i];for(let j=0;j<2*n;j++)b[h][j]=mod(b[h][j]-q*b[i][j])}}return b.map(row=>row.slice(n))}
function basis(m){let t=Int8Array.from(m),p=[];for(let j=0;j<10;j++){let k=p.length,h=k;while(h<10&&!t[h*10+j])h++;if(h===10)continue;for(let l=0;l<10;l++){let x=t[k*10+l];t[k*10+l]=t[h*10+l];t[h*10+l]=x}let z=inv[t[k*10+j]];for(let l=j;l<10;l++)t[k*10+l]=mod(t[k*10+l]*z);for(let h=k+1;h<10;h++){let z=t[h*10+j];for(let l=j;l<10;l++)t[h*10+l]=mod(t[h*10+l]-z*t[k*10+l])}p.push(j)}return p}
function fc(g,rs,ps,mt,rank,det){
 if(rank<6)return [-1,-1,-1];let P=basis(g);if(P.length!==rank)throw Error('corank');let I=invert(g,P),O=[0,1,2,3,4,5,6,7,8,9].filter(i=>!P.includes(i));
 let pi=Array.from({length:10},(_,i)=>P.indexOf(i)),mu=ps.map(v=>ps.indexOf(mt[v])),sum=new Int16Array(36*36),high=Array.from({length:6},()=>new Int16Array(6)),candidates=Array.from({length:3},()=>new Map()),a0=new Int8Array(10),hh=new Int16Array(rank);
 function trans(x){
  let k=0,q=0;for(let i=0;i<rank;i++){let v=0,ir=I[i];for(let h=0;h<rank;h++)v+=ir[h]*x[P[h]];hh[i]=mod(v);q+=hh[i]*x[P[i]]}
  for(let j of O){let v=x[j];for(let h=0;h<rank;h++)v-=hh[h]*g[10*P[h]+j];k=k*7+mod(v)}return [k,mod(q)]
 }
 for(let i=0;i<10;i++){let w=R[rs[i]],a=R[rs[mu[i]]];for(let k=0;k<6;k++){
   if((w[k]>>1)===(a[k]>>1)||((w[k]^a[k])&1)===0)high[k][a[k]]|=1<<i;
   for(let l=k+1;l<6;l++){let j=pa(k,w[k])*36+pa(l,w[l]);sum[j]++}
 }}
 for(let i=0;i<10;i++)for(let j=i;j<10;j++){
  let b=1+Number(i!==j);if(i!==j&&(mu[i]===j||ME[rs[i]*nn+rs[j]]>=2))continue;
  a0.fill(0);a0[i]=a0[j]=1;let[key,q]=trans(a0),mm=(1<<i)|(1<<j);let arr=candidates[b].get(key);if(!arr){arr=[];candidates[b].set(key,arr)}arr.push([mm,pi[i],i===j?-1:pi[j],q])
 }
 let count=0,num=0,covered=new Int16Array(36*36);
 Y:for(let h=0;h<ny;h++){let w=YW[h],forbid=0;for(let k=0;k<6;k++){forbid|=high[k][w[k]];let u=pa(k,w[k]);for(let l=k+1;l<6;l++){let v=pa(l,w[l]);if(sum[36*u+v]>=need(u,v))continue Y}}
  for(let i=0;i<10;i++){let j=rs[i]*ny+h,t=YM[j];if(t>2)continue Y;if(t===2)forbid|=(1<<i)|(1<<mu[i]);a0[i]=YG[j]}
  let[key,q]=trans(a0),C=candidates[yb[h]].get(key);if(!C)continue;let found=false;
  for(let [mask,u,v,z] of C){if(mask&forbid)continue;let y=mod(-q+2*((u<0?0:hh[u])+(v<0?0:hh[v]))-z);if(rank===7?y!==0:(y!==0&&!square(mod(y*det))))continue;found=true;num++}
  if(found){count++;for(let k=0;k<6;k++)for(let l=k+1;l<6;l++)covered[36*pa(k,w[k])+pa(l,w[l])]++}
 }
 let missing=0;for(let k=0;k<6;k++)for(let l=k+1;l<6;l++)for(let x=0;x<6;x++)for(let y=0;y<6;y++){let u=pa(k,x),v=pa(l,y);if(sum[36*u+v]+covered[36*u+v]<need(u,v))missing++}
 return [count,num,missing]
}

function rec(){let n=ports.length;ctadd('d'+n);let g=matsz[n],gm=matm[n],gp=matp[n];for(let i=0;i<n;i++)for(let j=0;j<=i;j++){let o=rrows[i]*nn+rrows[j],e=Number(mt[ports[i]]===ports[j]),t=i*n+j,v=j*n+i,di=Number(j===i);g[t]=g[v]=mod(R0[o]-e+3*di);gm[t]=gm[v]=RM[o]-60*e+180*di;gp[t]=gp[v]=RP[o]+40*e+160*di}
const [r,q]=finite(g,n);if(r<0||r===7&&!square(q)){ctadd('f'+n);return}
if((n===10||!preds)&&( !sig(gm,n)||!sig(gp,n))){ctadd('r'+n);return}
if(n===10){ctadd('pass');const [f,h,z]=fc(g,rrows,ports,mt,r,q);console.log('TERM',r,ports.join(','),rrows.join(','),Array.from(mt).join(','),f,h,z);return}
let bestlist=[],u=-1,min=1000;
for(let l=0;l<10;l++)if(!cm[l]){let list=[];loop:for(let k of menu[l]){
for(let a=0;a<n;a++)if(ME[k*nn+rrows[a]]>(mt[l]===ports[a]?1:2))continue loop;
for(let t=1;t<6;t++){let v=R[k][t];if(cc[(t-1)*6+v]>=(v<2?1:2))continue loop}list.push(k)}if(list.length<min){u=l;bestlist=list;min=list.length;if(!min)break}}
if(!min){ctadd('z'+n);return}
cm[u]=1;ports.push(u);for(let k of bestlist){rrows.push(k);for(let t=1;t<6;t++)cc[(t-1)*6+R[k][t]]++;rec();for(let t=1;t<6;t++)cc[(t-1)*6+R[k][t]]--;rrows.pop()}ports.pop();cm[u]=0}
function match(){let i=mt.indexOf(-1);if(i<0){ctadd('mat');rec();return}for(let j=i+1;j<10;j++)if(mt[j]<0&&!(cm[i]&&cm[j])){mt[j]=i;mt[i]=j;match();mt[i]=mt[j]=-1}}
match();console.log('TOTAL',JSON.stringify(ct));