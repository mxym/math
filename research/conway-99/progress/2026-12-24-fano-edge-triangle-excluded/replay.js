// No dependent packages; exact negative integer quadratics are required. Zhang, Yongxian.
'use strict';
const I=[0,1,2],BB=[0,1,2,3],R=Array.from({length:12},(_,i)=>i),N=Array.from({length:18},(_,i)=>i),P=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],TT=BB.map(i=>7<<(3*i)),S12=4095;
function pop(x){let n=0;while(x){x&=x-1;n++;}return n}function list(x){let a=[];while(x){a.push(31-Math.clz32(x&-x));x&=x-1;}return a}
const si=v=>v/6|0,sj=v=>v%3,neg=v=>v%6>=3,op=v=>v+3-6*neg(v);
function mate(pair){if(!pair)return [3,6,9,0,7,10,1,4,11,2,5,8];let [i,j]=pair,k=I.find(x=>x!==i&&x!==j),a=3*i,b=3*j,c=3*k,ret=[];for(const [u,v]of [[a,b],[a+1,b+1],[a+2,c],[b+2,c+1],[c+2,9],[10,11]])ret[u]=v,ret[v]=u;return ret}
function opt(i,M,dbl){let out=[],K=R.filter(k=>k<M[k]&&(k/3|0)!==i&&(M[k]/3|0)!==i).map(k=>[k,M[k]]);for(let m=0;m<8;m++){let U=I.map(j=>(1<<K[j][m>>j&1])|(1<<K[(j+1)%3][1-(m>>((j+1)%3)&1)]));if(U.some(v=>I.some(x=>pop(v&TT[x])>1)))continue;for(let p of P){let Z=p.map(j=>U[j]),a=Z.map(v=>I.reduce((s,j)=>s+(!!(TT[j]&v)<<j),0));let j=dbl?.includes(i)?dbl.find(k=>k!==i):null;
 for(let e of (j===null?[-1]:I.filter(h=>!(a[h]>>j&1)))){let active=a.slice();if(e>=0)active[e]|=1<<j;let db=active.includes(0);out.push({Z,active,db,e});}}}return out}
function startSide(dbl){let M=mate(dbl),D=I.map(i=>opt(i,M,dbl));return {M,D,dbl}}
function genbits(o,g){let F=N.map(v=>I.reduce((s,k)=>s+(k!==sj(v))*(1<<(6*si(v)+(neg(v)?0:3)+k)),0));let pos=0;for(const i of I)for(const j of I)if(i!==j){let ps=I.filter(k=>o[i].active[k]>>j&1),ns=I.filter(k=>o[j].active[k]>>i&1);if(ps.length!==2||ns.length!==2)throw 123;
for(let h=0;h<2;h++){let a=6*i+ps[h],b=6*j+3+ns[h^(g>>pos&1)];F[a]|=1<<b;F[b]|=1<<a;}pos++}return F}
function side(side0,o,g,flips=0){let {M,dbl}=side0,F=genbits(o,g),X=N.map(v=>neg(v)?o[si(v)].Z[sj(v)]:(TT[si(v)]^(1<<(3*si(v)+sj(v)))));
let Ed=Array(18).fill(0);if(dbl){let [a,b]=dbl.map(i=>6*i+3+o[i].e);Ed[a]|=1<<b;Ed[b]|=1<<a;}
let E=F.map((v,i)=>v|Ed[i]),W=I.map(i=>N.reduce((s,v)=>s+((si(v)!==i&&!(o[si(v)].active[sj(v)]>>i&1))*(1<<v)),0));if(E.some((e,v)=>W.some(w=>(w>>v&1)&&(w&e))))return;
let xn=R.map(j=>N.reduce((s,v)=>s+((X[v]>>j&1)*(1<<v)),0));for(let a=0;a<12;a++)for(let b=0;b<a;b++)if(pop(xn[a]&xn[b])+(M[a]===b)>1)return;
for(let a=0;a<18;a++){for(let b=0;b<a;b++)if(pop(X[a]&X[b])+pop(E[a]&E[b])+(E[a]>>b&1)+((si(a)===si(b))&&neg(a)&&neg(b))>2)return;
 for(let j=0;j<12;j++)if(pop(xn[j]&E[a])+(X[a]>>M[j]&1)+(X[a]>>j&1)+(neg(a)&&(j/3|0)===si(a)&&j%3!==sj(a))>2)return;}
let perm=I.map(i=>I.slice().sort((a,b)=>o[i].active[a]-o[i].active[b]||((flips>>i&1)?b-a:a-b)));let map=N.map(v=>v-sj(v)+perm[si(v)][sj(v)]),inv=map.map((_,v)=>map.indexOf(v)),rem=x=>list(x).reduce((s,j)=>s+(1<<inv[j]),0);
F=map.map(v=>rem(F[v]));Ed=map.map(v=>rem(Ed[v]));X=map.map(v=>X[v]);E=F.map((b,i)=>b|Ed[i]);let key=N.filter(v=>!neg(v)).map(v=>F[v]).join(','),keyT=N.filter(v=>!neg(v)).map(v=>list(F[op(v)]).reduce((s,j)=>s+(1<<op(j)),0)).join(',');
return {M,dbl,X,F,Ed,perm,key,keyT,db:o.reduce((s,c,i)=>s+(c.db<<i),0)}}
function gopts(o){let g=[0],p=0;for(let i of I)for(let j of I)if(i!==j){let k=3-i-j,ab=I.filter(h=>o[i].active[h]>>j&1),cb=I.filter(h=>o[j].active[h]>>i&1);let z=[];for(let t=0;t<2;t++)if(![0,1].some(h=>!(o[i].active[ab[h]]>>k&1)&&!(o[j].active[cb[h^t]]>>k&1)))z.push(t);g=g.flatMap(v=>z.map(t=>v+(t<<p)));p++;}return g}
function fullside(M,pair,grouponly=-1){let v=startSide(pair),ct=Array(8).fill(0),st=ct.slice(),OK=[],total=0;
for(let a=0;a<v.D[0].length;a++)for(let b=0;b<v.D[1].length;b++)for(let c=0;c<v.D[2].length;c++){let o=[v.D[0][a],v.D[1][b],v.D[2][c]],db=o.reduce((s,v,i)=>s+(v.db<<i),0);if(grouponly!==-1&&db!==grouponly)continue;st[db]++;for(let g of gopts(o)){total++;let b0=side(v,o,g);if(b0){OK.push([a,b,c,g]);ct[db]++;}}}return {ct,st,total,OK}}const Nkeep=N;const TRICACHE={};function legmin(q,tol=1e-7){let {F,X,Y,ym,xm:M}=q,key=M.join(',')+';'+ym.join(',');let N=25;let L=TRICACHE[key];if(!L){L=Array.from({length:N},(_,i)=>Float64Array.from({length:N},(_,j)=>(i===j?28:(i>0&&j>0&&((i<13&&j<13&&M[i-1]===j-1)||(i>=13&&j>=13&&ym[i-13]===j-13)||Math.abs(i-j)===12)?-8:1))));for(let i=0;i<N;i++)for(let j=0;j<=i;j++){let v=L[i][j];for(let k=0;k<j;k++)v-=L[i][k]*L[j][k];L[i][j]=i===j?Math.sqrt(v):v/L[j][j];}TRICACHE[key]=L;}
let T=Nkeep.map(z=>{let t=new Float64Array(N);for(let i=0;i<N;i++){let v=i===0?1:(i<13?(X[z]>>(i-1)&1):(Y[z]>>(i-13)&1))?-8:1;for(let k=0;k<i;k++)v-=L[i][k]*t[k];t[i]=v/L[i][i];}return t;});
let S=Nkeep.map(z=>{let s=new Float64Array(18);for(let j=0;j<=z;j++){let v=z===j?28:(F[z]>>j&1)?-8:1;for(let k=0;k<N;k++)v-=T[z][k]*T[j][k];s[j]=v;}return s;});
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
}return 3;} if(v<=tol)return 1;S[i][i]=Math.sqrt(v);}else S[i][j]=v/S[j][j];}return 2;}function prepare(v,code,f=0,doY=false){let [a,b,c,g]=code,t=side(v,[v.D[0][a],v.D[1][b],v.D[2][c]],g,f);if(!t)throw 'missing seed';let opmask=m=>list(m).reduce((s,z)=>s+(1<<op(z)),0);if(doY){t.X=N.map(i=>t.X[op(i)]);t.Ed=N.map(i=>opmask(t.Ed[op(i)]));t.F=N.map(i=>opmask(t.F[op(i)]));t.key=t.keyT;}t.xn=R.map(j=>N.reduce((s,v)=>s+(t.X[v]>>j&1)*(1<<v),0));let E=t.F.map((s,i)=>s|t.Ed[i]), lo=new Int32Array(5),hi=new Int32Array(5),c1=new Int32Array(5),c2=new Int32Array(5);
 for(let i=0,k=0;i<18;i++)for(let j=0;j<i;j++,k++){let b=pop(t.X[i]&t.X[j]),a=2-pop(E[i]&E[j])-(E[i]>>j&1)-b;if(a<=0)lo[k>>>5]|=1<<(k%32);if(a<=1)hi[k>>>5]|=1<<(k%32);if(b>0)c1[k>>>5]|=1<<(k%32);if(b>1)c2[k>>>5]|=1<<(k%32);}t.st={lo,hi,c1,c2};return t;}
function massgeneric(ax,ay,cb){let {F:F0,X,M}=ax,Y=ay.X,YM=ay.M,F=F0.map((b,i)=>b|ax.Ed[i]|ay.Ed[i]);for(let a=0;a<18;a++)for(let b=0;b<a;b++)if(pop(X[a]&X[b])+pop(Y[a]&Y[b])+pop(F[a]&F[b])+(F[a]>>b&1)>2)return;
let p=R.map(j=>{let i=j/3|0;return i===3?j:3*i+ax.perm[i][ay.perm[i].indexOf(j%3)]});let xn=ax.xn,yn=ay.xn;
for(const up of P){let pi=p.map((v,i)=>i<9?v:9+up[i-9]),ip=pi.map((_,v)=>pi.indexOf(v));let ok=true;
for(let a of R){if(!ok)break;for(let b of R)if(pop(xn[a]&yn[b])+(a===pi[b])+(M[a]===pi[b])+(pi[YM[b]]===a)>2){ok=false;break;}
for(const z of N){if((X[z]>>a&1)+(X[z]>>M[a]&1)+(Y[z]>>ip[a]&1)+pop(xn[a]&F[z])>2){ok=false;break;}
if((Y[z]>>a&1)+(Y[z]>>YM[a]&1)+(X[z]>>pi[a]&1)+pop(yn[a]&F[z])>2){ok=false;break;}}}
if(ok)cb({F,X,Y:Y.map(m=>list(m).reduce((s,j)=>s+(1<<pi[j]),0)),xm:M,ym:R.map(j=>pi[YM[ip[j]]])});}}
function couple(pairX,pairY,db,Xseed,Yseed,opt={}){let v=startSide(pairX),w=startSide(pairY),out={joins:0,psd:0,full:0,checks:0,holds:[]};let bucket={},Ydat={};
for(let x of Xseed){let [a,b,c,g]=x,o=[v.D[0][a],v.D[1][b],v.D[2][c]];if(o.reduce((s,x,i)=>s+(x.db<<i),0)!==db)continue;
let z=prepare(v,x);(bucket[z.key]||=[]).push(x);}
for(let x of Yseed){let [a,b,c,g]=x,o=[w.D[0][a],w.D[1][b],w.D[2][c]];if(o.reduce((s,x,i)=>s+(x.db<<i),0)!==db)continue;
for(let f=0;f<8;f++){if(f&~db)continue;let z=prepare(w,x,f,true);(Ydat[z.key]||=[]).push([x,f]);}}
let keys=Object.keys(bucket).sort();out.keys=keys.length;for(let h=opt.start||0;h<keys.length;h+=(opt.step||1)){let k=keys[h];if(!Ydat[k])continue;let J=Ydat[k].map(([c,f])=>prepare(w,c,f,true));for(let code of bucket[k]){let x=prepare(v,code);outer:for(let y of J){out.checks++;let a=x.st,b=y.st;for(let j=0;j<5;j++)if((a.lo[j]&b.c1[j])||(a.hi[j]&b.c2[j])||(b.lo[j]&a.c1[j])||(b.hi[j]&a.c2[j]))continue outer;out.full++;massgeneric(x,y,q=>{out.joins++;let v=legmin(q);if(v>=0){out.psd++;if(!opt.limit||out.holds.length<opt.limit)out.holds.push(q)}});}}}return out;}

const target=process.argv[2]||'all';
const scenarios=[
 ['e1',null,[0,1],3,1096],
 ['same0',[0,1],[0,1],0,57024],
 ['same1',[0,1],[0,1],1,240],
 ['same3',[0,1],[0,1],3,45072],
 ['different0',[0,1],[0,2],0,69696],
 ['different1',[0,1],[0,2],1,6960],
];
if(target!=='all'&&!scenarios.some(x=>x[0]===target))throw new Error('unknown case');
const cache={},outRows=new Map;
function seeds(pair,db){let key=JSON.stringify([pair,db]);if(!(key in cache)){let a=fullside(null,pair,db);cache[key]=a.OK;
console.error('side',pair,db,'assignments',a.st[db],'legal edge completions',a.ct[db]);}return cache[key];}
for(let [name,x,y,db,want]of scenarios){if(target!=='all'&&name!==target)continue;let ans=couple(x,y,db,seeds(x,db),seeds(y,db));console.error(name,'initial compatible joins',ans.checks,'passes intersection masks',ans.full,'complete 45-site joins',ans.joins,'not rejected by integer-negative vector',ans.psd);
 if(want!==null&&want!==ans.joins)throw new Error('unexpected join census');if(ans.psd!==(name==='same3'?576:0))throw new Error('unexpected PSD-candidate census');for(let q of ans.holds){let k=JSON.stringify(q);outRows.set(k,(outRows.get(k)||0)+1);}}

if(target==='all'||target==='same3'){if(outRows.size!==144||[...outRows.values()].some(v=>v!==4))throw new Error('unexpected literal multiplicities');}else if(outRows.size)throw new Error('unexpected residual');
console.log('['+[...outRows.keys()].join(',')+']');
