// Exhaustive proof for independent-shore common-edge triples. Zhang, Yongxian.
'use strict';
const I=[0,1,2],B=[0,1,2,3],R=Array.from({length:12},(_,i)=>i);const M=R.map(n=>{let i=n/3|0,j=B.filter(j=>j!==i)[n%3];return 3*j+B.filter(a=>a!==j).indexOf(i)}),P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],TT=B.map(i=>7<<(3*i));
function pop(a){let n=0;while(a){a&=a-1;n++;}return n;}
function list(m){let a=[];while(m){let k=31-Math.clz32(m&-m);a.push(k);m&=m-1}return a}
function options(i){let O=[];let U=R.filter(k=>M[k]>k&&(M[k]/3|0)!==i&&(k/3|0)!==i).map(k=>[k,M[k]]);for(let m=0;m<8;m++){let Z=I.map(j=>1<<U[j][m>>j&1]|1<<U[(j+1)%3][1-(m>>((j+1)%3)&1)]);if(Z.some(x=>I.some(t=>pop(x&TT[t])>1)))continue;
for(const perm of P){let Zp=perm.map(j=>Z[j]),active=Zp.map(x=>I.map(j=>j!==i&&!!(TT[j]&x)));let neg=Zp.map(x=>list(x));O.push({Z:Zp,neg,active,db:active.some(a=>!a.includes(true))});}}return O}
const O=I.map(options);const NN=Array.from({length:18},(_,v)=>v),ii=v=>v/6|0,jj=v=>v%3,isNeg=v=>v%6>=3, FAR=v=>1<<v;const Y0=NN.map(v=>isNeg(v)?TT[ii(v)]^(1<<(3*ii(v)+jj(v))):0);
function xbase(o){let X=NN.map(v=>isNeg(v)?o[ii(v)].Z[jj(v)]:TT[ii(v)]^(1<<(3*ii(v)+jj(v))));let xn=R.map(k=>NN.reduce((s,v)=>s+(X[v]>>k&1)*(1<<v),0));for(let a=0;a<12;a++)for(let b=0;b<a;b++)if(pop(xn[a]&xn[b])>1-(M[a]===b))return null;return {X,xn}}
function econ(o){let edges=NN.map(v=>I.reduce((s,j)=>s+(j!==jj(v))*(1<<(6*ii(v)+(isNeg(v)?0:3)+j)),0));
let opts=[];for(let i of I)for(let j of I)if(i!==j){let A=I.filter(k=>o[i].active[k][j]).map(k=>6*i+k),B=I.filter(k=>o[j].active[k][i]).map(k=>6*j+3+k);if(A.length!==2||B.length!==2)throw 'bad';opts.push([A,B]);}
return {edges,opts}}
function crossok(o,full=false){let b=xbase(o);if(!b)return [];let {X,xn}=b,{edges:E,opts}=econ(o);let good=[],xs=O.map((arr,i)=>arr.indexOf(o[i]));
let yk=Y0.slice();let piv=[];for(let a=0;a<18;a++)for(let b=0;b<a;b++)piv.push([a,b,2-pop(X[a]&X[b])-pop(yk[a]&yk[b])]);
let W=I.map(i=>NN.reduce((s,v)=>s+((ii(v)!==i&&!o[ii(v)].active[jj(v)][i])*(1<<v)),0));for(let v=0;v<64;v++){let e=E.slice();for(let k=0;k<6;k++){let [aa,bb]=opts[k];for(let t=0;t<2;t++){let a=aa[t],b=bb[t^(v>>k&1)];e[a]|=1<<b;e[b]|=1<<a;}}
if(e.some((r,v)=>W.some(w=>(w>>v&1)&&(w&r))))continue;
if(piv.some(([a,b,h])=>pop(e[a]&e[b])+(e[a]>>b&1)>h))continue;
let ok=true;outer:for(let a of R)for(let z of NN)if(pop(xn[a]&e[z])+(X[z]>>M[a]&1)+(yk[z]>>a&1)+(X[z]>>a&1)>2){ok=false;break outer;}
if(ok)good.push(v);
} return good}
function board(o,v,flip=0){let b=xbase(o),{edges:e,opts}=econ(o);
for(let k=0;k<6;k++){let [A,B]=opts[k];for(let l=0;l<2;l++){let x=A[l],y=B[l^(v>>k&1)];e[x]|=1<<y;e[y]|=1<<x}}
let perm=I.map(i=>I.slice().sort((a,b)=>{let val=k=>o[i].active[k].reduce((s,x,j)=>s+(x<<j),0);return val(a)-val(b)||((flip>>i&1)?b-a:a-b)}));
let f=NN.map(v=>v-jj(v)+perm[ii(v)][jj(v)]),inv=f.slice().map((_,v)=>f.indexOf(v));
let F=e.map((_,v)=>list(e[f[v]]).reduce((s,k)=>s+(1<<inv[k]),0)),X=f.map(v=>b.X[v]);
let key=F.filter((_,v)=>!isNeg(v)).join(',');
let op=v=>v+3-6*isNeg(v);let keyT=NN.filter(v=>!isNeg(v)).map(v=>list(F[op(v)]).reduce((s,x)=>s+(1<<op(x)),0)).join(',');
return {perm,F,X,key,keyT}}
const TRICACHE={};function legmin(q,tol=1e-7){let {F,X,Y,ym}=q,key=ym.join(',');let N=25;let L=TRICACHE[key];if(!L){L=Array.from({length:N},(_,i)=>Float64Array.from({length:N},(_,j)=>(i===j?28:(i>0&&j>0&&((i<13&&j<13&&M[i-1]===j-1)||(i>=13&&j>=13&&ym[i-13]===j-13)||Math.abs(i-j)===12)?-8:1))));for(let i=0;i<N;i++)for(let j=0;j<=i;j++){let v=L[i][j];for(let k=0;k<j;k++)v-=L[i][k]*L[j][k];L[i][j]=i===j?Math.sqrt(v):v/L[j][j];}TRICACHE[key]=L;}
let T=NN.map(z=>{let t=new Float64Array(N);for(let i=0;i<N;i++){let v=i===0?1:(i<13?(X[z]>>(i-1)&1):(Y[z]>>(i-13)&1))?-8:1;for(let k=0;k<i;k++)v-=L[i][k]*t[k];t[i]=v/L[i][i];}return t;});
let S=NN.map(z=>{let s=new Float64Array(18);for(let j=0;j<=z;j++){let v=z===j?28:(F[z]>>j&1)?-8:1;for(let k=0;k<N;k++)v-=T[z][k]*T[j][k];s[j]=v;}return s;});
for(let i=0;i<18;i++)for(let j=0;j<=i;j++){let v=S[i][j];for(let k=0;k<j;k++)v-=S[i][k]*S[j][k];if(j===i){if(v< -tol){
let h=Array(N+i+1).fill(0);h[N+i]=1;
function ent(r,c){return r<N?L[r][c]:c<N?T[r-N][c]:S[r-N][c-N];}
for(let c=N+i-1;c>=0;c--){let z=0;for(let r=c+1;r<h.length;r++)z+=ent(r,c)*h[r];h[c]=-z/ent(c,c);}
let mx=Math.max(...h.map(Math.abs));for(let K of [100,1000,10000,1000000]){
let w=h.map(x=>Math.round(x*K/mx)),qp=w.reduce((s,x)=>s+x,0)**2+27*w.reduce((s,x)=>s+x*x,0),sumabs=Math.abs(qp);
function adj(a,b){if(a<N&&b<N)return a>0&&b>0&&((a<13&&b<13&&M[a-1]===b-1)||(a>=13&&b>=13&&ym[a-13]===b-13)||Math.abs(a-b)===12);
 if(b<N)return b>0&&(b<13?(X[a-N]>>(b-1)&1):(Y[a-N]>>(b-13)&1));return F[a-N]>>(b-N)&1;}
for(let a=0;a<w.length;a++)for(let b=0;b<a;b++)if(adj(a,b)){let u=18*w[a]*w[b];qp-=u;sumabs+=Math.abs(u);}
if(sumabs<2**52&&qp<0)return i-18;
if(sumabs>=2**52){let z=w.reduce((s,x)=>s+BigInt(x),0n)**2n+27n*w.reduce((s,x)=>s+BigInt(x)**2n,0n);for(let a=0;a<w.length;a++)for(let b=0;b<a;b++)if(adj(a,b))z-=18n*BigInt(w[a])*BigInt(w[b]);if(z<0n)return i-18;}
}return 3;} if(v<=tol)return 1;S[i][i]=Math.sqrt(v);}else S[i][j]=v/S[j][j];}return 2;}function mpermWord(oo,pp){let map=R.map(v=>{let a=v/3|0,j=B.filter(z=>z!==a)[v%3];return 3*pp[a]+B.filter(z=>z!==pp[a]).indexOf(pp[j]);});let masks=new Array(9);for(let i of I)for(let j of I){let ng=map[3*i+j],m=oo[i].Z[j];masks[ng]=list(m).reduce((s,k)=>s+(1<<map[k]),0);}return masks.join(',');}
function kstat(q){let X=q.X,F=q.F,op=v=>v+3-6*isNeg(v);let bits=()=>new Int32Array(5);let lo=bits(),hi=bits(),loT=bits(),hiT=bits();for(let i=0,k=0;i<18;i++)for(let j=0;j<i;j++,k++){let a=pop(X[i]&X[j]), b=2-pop(F[i]&F[j])-(F[i]>>j&1)-a,t=pop(X[op(i)]&X[op(j)]);
if(b<=0)lo[k>>>5]|=1<<(k%32);if(b<=1)hi[k>>>5]|=1<<(k%32);if(t>0)loT[k>>>5]|=1<<(k%32);if(t>1)hiT[k>>>5]|=1<<(k%32);}
return {lo,hi,loT,hiT};}
function massjoin(ax,ay,cb){let op=v=>v+3-6*isNeg(v),p=R.map(j=>{let i=j/3|0;return i===3?j:3*i+ax.perm[i][ay.perm[i].indexOf(j%3)]});let {F,X}=ax,Y=NN.map(v=>ay.X[op(v)]);let xn=ax.xn,yn=ay.yn;
for(const up of P){let pi=p.map((v,i)=>i<9?v:9+up[i-9]),ip=pi.map((_,v)=>pi.indexOf(v));let ok=1;
for(let a of R){if(!ok)break;for(let b of R){if(pop(xn[a]&yn[b])+(a===pi[b])+(M[a]===pi[b])+(pi[M[b]]===a)>2){ok=0;break;}}
for(const z of NN){if((X[z]>>a&1)+(X[z]>>M[a]&1)+(Y[z]>>ip[a]&1)+pop(xn[a]&F[z])>2){ok=0;break;}
if((Y[z]>>a&1)+(Y[z]>>M[a]&1)+(X[z]>>pi[a]&1)+pop(yn[a]&F[z])>2){ok=0;break;}}}
if(ok)cb({pi,F,X,Y:Y.map(mask=>list(mask).reduce((s,k)=>s+(1<<pi[k]),0)),ym:R.map(k=>pi[M[ip[k]]])});}}
function scan(db,keyslice=0,keymod=1){let storeY={}, storeX={}, pp=P.map(p=>[...p,3]).filter(p=>I.every(i=>!!(db>>i&1)===!!(db>>p[i]&1)));let Fsym=(1<<pop(db));let flips=[];for(let f=0;f<8;f++)if(!(f&~db))flips.push(f);
let sc=[0,0,0,0,0,0,0],holds=[],freq={};let ys=singleSide;
for(let [a,b,c,gg] of ys){let o=[O[0][a],O[1][b],O[2][c]];if(o.reduce((s,v,i)=>s+(v.db<<i),0)!==db)continue;let w=mpermWord(o,[0,1,2,3]),rep=pp.every(p=>mpermWord(o,p)>=w);for(let g of gg){let code=(((a*32+b)*32+c)*64+g)*8;for(let f of flips){let t=board(o,g,f);(storeY[t.keyT]||=[]).push(code+f);if(rep&&f===0)(storeX[t.key]||=[]).push(code);}}}
let keys=Object.keys(storeX).sort();for(let idx=keyslice;idx<keys.length;idx+=keymod){let key=keys[idx];if(!storeY[key])continue;let decode=code=>{let f=code&7;code=Math.floor(code/8);let g=code&63;code>>=6;let c=code&31,b=code>>5&31,a=code>>10;let v=board([O[0][a],O[1][b],O[2][c]],g,f);v.st=kstat(v);let op=z=>z+3-6*isNeg(z);v.xn=R.map(k=>NN.reduce((s,z)=>s+(v.X[z]>>k&1)*(1<<z),0));v.yn=R.map(k=>NN.reduce((s,z)=>s+(v.X[op(z)]>>k&1)*(1<<z),0));return v;};
let Y=storeY[key].map(decode);sc[0]+=Y.length;for(let axc of storeX[key]){let ax=decode(axc);sc[1]++;outer:for(let j=0;j<Y.length;j++){let ay=Y[j];sc[2]++;for(let k=0;k<5;k++)if((ax.st.lo[k]&ay.st.loT[k])||(ax.st.hi[k]&ay.st.hiT[k]))continue outer;sc[3]++;massjoin(ax,ay,q=>{sc[4]++;let v=legmin(q);freq[v]=(freq[v]||0)+1;if(v>=0){sc[5]++;holds.push(q);}});}}}return {sc,freq,holds,keys:keys.length};}
const singleSide=[],stat=[0,0,0,0],group=[0,0,0,0];for(let a=0;a<O[0].length;a++)for(let b=0;b<O[1].length;b++)for(let c=0;c<O[2].length;c++){let o=[O[0][a],O[1][b],O[2][c]],gg=crossok(o);let ds=o.filter(v=>v.db).length;group[ds]++;stat[ds]+=gg.length;if(gg.length)singleSide.push([a,b,c,gg]);}
if(JSON.stringify(group)!=='[13824,10368,2592,216]'||JSON.stringify(stat)!=='[0,0,8352,0]')throw [group,stat];
let ans=scan(3);if(ans.sc[4]!==1566||ans.sc[5]!==14)throw ans.sc;
console.error('PASS single-side configurations',group,'legal extensions',stat,'complete labeled joins after symmetry',ans.sc[4],'strict integer negative vectors',ans.sc[4]-ans.sc[5],'outward ledgers',ans.holds.length);
console.log(JSON.stringify(ans.holds));