const pc=a=>{let z=0;for(;a;a&=a-1)z++;return z};const C=(n,k)=>Array.from({length:1<<n},(_,i)=>i).filter(x=>pc(x)==k);
const G=[53,77,83,106,154,166,169,212];function tG(){let a=Array(8).fill(0);for(let i=0;i<8;i++)for(let j=0;j<8;j++)if(G[i]>>j&1)a[j]|=1<<i;return a}
const GT=tG(),cols=[];for(let a of C(8,4))for(let b of C(8,4)){
let e=0;for(let i=0;i<8;i++)if(a>>i&1)e+=pc(G[i]&b);
if(e<11||e>12)continue;let ok=true;for(let i=0;i<8;i++)if(pc(G[i]&(a>>i&1?b:255^b))==4||pc(GT[i]&(b>>i&1?a:255^a))==4)ok=false;if(ok)cols.push([a|b<<8,e]);}
const nb=Array.from({length:16},(_,i)=>i<8?G[i]<<8:GT[i-8]);const occ=(S,T)=>{let k=0;for(let i=0;i<16;i++)if(S>>i&1)k+=pc(nb[i]&T);return k};
function one(j){
const rs=[];let ct=0;let top=-1,prof={},w=null;
for(let O of C(16,j)){if(j==2&&Boolean(occ(O,O))!==ADJ)continue;
for(let A of C(16,j+2)){if((O&A)||occ(O,A))continue;
let ap=pc(A&255),an=pc(A>>8),op=pc(O&255),on=pc(O>>8);let pp=8-ap-on,pn=8-an-op;
let sum=0,cs=[],map=[];
for(let [s,e] of cols){if(s&O)continue;let t=s&A,tp=pc(t&255),tn=pc(t>>8);let cap=Math.min(e==11?2:3,Math.floor(pp/(4-tp)),Math.floor(pn/(4-tn)));sum+=cap;cs.push(cap);map.push([t,cap,e,s]);}
ct++;prof[sum]=(prof[sum]||0)+1;rs.push([A,O,map]);if(sum>top){top=sum;w=[A,O,cs]};}}
console.log(j,ct,top,prof,w);return rs}
console.log("colors",cols.length);
function check(ls,l,hard=0){
let e=ls.length, qa=inds(65535).filter(i=>!ls.includes(i)),ra=inds(65535).filter(i=>!l.includes(i));let src=[...ls,...qa,...ra.map(x=>x+16)],nn=src.length;
const qw=[...ls,...qa,...ra.map(()=>-1)],rw=[...l,...qa.map(()=>-1),...ra],adj=src.map((x,i)=>src.map((y,j)=>((qw[i]>=0&&qw[j]>=0&&(nb[qw[i]]>>qw[j]&1))||(rw[i]>=0&&rw[j]>=0&&(nb[rw[i]]>>rw[j]&1)))?1:0));
for(let i=0;i<nn;i++)for(let j=0;j<i;j++){let ds=0;for(let k=0;k<nn;k++)ds+=adj[i][k]*adj[j][k];if(ds>2-adj[i][j])return false;}
for(let i=0;i<nn;i++){for(let w of [qw,rw])if(w[i]<0){let a=0,b=0;for(let k=0;k<nn;k++)if(adj[i][k]&&w[k]>=0){if(w[k]<8)a++;else b++}if(Math.max(a,b)>2)return false;}}
return true}

function faces(ls,l){
let qa=inds(65535).filter(i=>!ls.includes(i)),ra=inds(65535).filter(i=>!l.includes(i));let qw=[...ls,...qa,...ra.map(()=>-1)],rw=[...l,...qa.map(()=>-1),...ra],n=qw.length;
let QP=0,QN=0,RP=0,RN=0;for(let i=0;i<n;i++){if(qw[i]>=0){if(qw[i]<8)QP|=1<<i;else QN|=1<<i}if(rw[i]>=0){if(rw[i]<8)RP|=1<<i;else RN|=1<<i}}let Q=QP|QN,R=RP|RN;
let G=qw.map((u,i)=>qw.reduce((s,v,k)=>s+(((u>=0&&v>=0&&(nb[u]>>v&1))||(rw[i]>=0&&rw[k]>=0&&(nb[rw[i]]>>rw[k]&1)))?1<<k:0),0));
let ch=(a,k)=>k==0?[0]:k<0?[]:k==1?a:a.flatMap((x,i)=>a.slice(0,i).map(y=>x|y));
let rows=[];for(let i=0;i<n;i++){
if(qw[i]>=0&&rw[i]>=0){rows.push([G[i]]);continue;}
let p=qw[i]>=0?RP:QP,m=qw[i]>=0?RN:QN,sg=qw[i]>=0?Q:R;
let cand=(pat)=>{let a=[];for(let k=0;k<n;k++)if(pat>>k&1&&!(sg>>k&1)){
 if(pc(G[i]&G[k])<=1)a.push(1<<k)}
return a},pos=cand(p),neg=cand(m);
let options=[];
for(let h=0;h<=2;h++)for(let a of ch(pos,h-pc(G[i]&p)))for(let b of ch(neg,h-pc(G[i]&m))){let ma=a|b,ng=G[i]|ma,ok=true;
for(let k=0;k<n;k++)if(k!=i&&pc(ng&G[k])>2-(ng>>k&1))ok=false;if(ok)options.push(ng)}
rows.push(options);
}
return function(qa,ra){
let X=0;for(let i=0;i<n;i++){let t=qw[i]>=0?(qa>>qw[i]&1):(ra>>rw[i]&1);if(qw[i]>=0&&rw[i]>=0&&t!==(ra>>rw[i]&1))return false;X+=t<<i}
let XP=X&(QP|RP),XN=X&(QN|RN);if(XP&XN)return false;
let pos0=X&QP | X&(RP&~Q),neg0=X&QN | X&(RN&~Q),lsP=[pos0, (pos0&~Q)|(QN&~neg0), (pos0&~R)|(RN&~neg0)],lsN=[neg0,(neg0&~Q)|(QP&~pos0),(neg0&~R)|(RP&~pos0)];
let pRem=9-pc(pos0),nRem=9-pc(neg0);if(Math.min(pRem,nRem)<0)return false;
for(let i=0;i<n;i++){let a=lsP.findIndex((p,k)=>(p|lsN[k])>>i&1);if(a<0)throw "station";
let cp=(lsP[a]>>i)&1;
let ok=false;for(let mask of rows[i]){let pp=4*(1-cp)-pc(mask&lsP[a]),nn=4*cp-pc(mask&lsN[a]);
if(pp<0||nn<0||pp>pRem||nn>nRem)continue;let good=true;for(let k=0;k<3;k++){
let u=pc(mask&lsP[k])+pp,v=pc(mask&lsN[k])+nn;if(lsP[k]>>i&1){if(u||v!=4)good=false}else if(lsN[k]>>i&1){if(v||u!=4)good=false}else if(u!==v||u>3)good=false;}
if(good){ok=true;break}}
if(!ok)return false;
}
return true}
}

function fullRows(ls,l,qa,ra,hist,stopAfter=0){
let qs=inds(65535).filter(i=>!ls.includes(i)),rs=inds(65535).filter(i=>!l.includes(i));
let qw=[...ls,...qs,...rs.map(()=>-1)],rw=[...l,...qs.map(()=>-1),...rs];
const sg=i=>i<0?0:i<8?1:-1;
let q=qw.map(sg),r=rw.map(sg),x=qw.map((u,i)=>u<0?(ra>>rw[i]&1)*r[i]:(qa>>u&1)*q[i]);
let np=9-x.filter(n=>n===1).length,nn=9-x.filter(n=>n===-1).length;for(let j=0;j<np+nn;j++){qw.push(-1);rw.push(-1);q.push(0);r.push(0);x.push(j<np?1:-1)}
let f=[q,r,x,x.map((v,i)=>v-q[i]),x.map((v,i)=>v-r[i])];let n=x.length;let nr=[2,2,3,3,3],bits=Array.from({length:n},(_,i)=>1n<<BigInt(i));
const pop=b=>pc(Number(b&0xffffffffn))+pc(Number(b>>32n));
let edges=Array.from({length:n},()=>Array(n).fill(-1));
for(let i=0;i<n;i++)for(let k=0;k<=i;k++){
let t=i==k?0:-1;if(qw[i]>=0&&qw[k]>=0)t=nb[qw[i]]>>qw[k]&1;if(rw[i]>=0&&rw[k]>=0){let u=nb[rw[i]]>>rw[k]&1;if(t>=0&&t!=u)throw "graph";t=u}
if(f.some(g=>g[i]&&g[i]==g[k])){if(t==1)return 0;t=0}
edges[i][k]=edges[k][i]=t;}
let dg=edges.map(es=>es.reduce((a,v,i)=>v==1?a|bits[i]:a,0n));
for(let i=0;i<n;i++)for(let k=0;k<i;k++){let c=pop(dg[i]&dg[k]);if(c>2-Number(edges[i][k]==1))return 0;if(c==2&&edges[i][k]<0)edges[i][k]=edges[k][i]=0}
let dom=Array(n);for(let i=0;i<n;i++){
let un=edges[i].map((v,j)=>v<0?j:-1).filter(v=>v>=0),F=dg[i],d0=pop(F),tot=f.map(g=>{let p=0,m=0;for(let j=0;j<n;j++)if(edges[i][j]==1){if(g[j]==1)p++;if(g[j]==-1)m++}return [p,m]});
let ps=un.map(k=>f.map(g=>g[k]>0?0:g[k]<0?1:-1)),subs=Array.from({length:un.length+1},()=>f.map(g=>[0,0]));
for(let a=un.length-1;a>=0;a--)for(let c=0;c<5;c++)for(let b=0;b<2;b++)subs[a][c][b]=subs[a+1][c][b]+Number(ps[a][c]==b);
let arr=[];function rec(a,m,d){
if(d>14)return;for(let c=0;c<5;c++){let [P,N]=tot[c],[ap,an]=subs[a][c],v=f[c][i];if(v){let pp=4*(v<0),np=4*(v>0);if(P>pp||N>np||P+ap<pp||N+an<np)return}else if(P>nr[c]||N>nr[c]||P+ap<N||N+an<P)return}
if(a==un.length){for(let k=0;k<n;k++)if(k!=i&&pop(m&dg[k])>2-Number(Boolean(m&bits[k])))return;arr.push(m);return}
rec(a+1,m,d);for(let c=0;c<5;c++)if(ps[a][c]>=0)tot[c][ps[a][c]]++;rec(a+1,m|bits[un[a]],d+1);for(let c=0;c<5;c++)if(ps[a][c]>=0)tot[c][ps[a][c]]--}
rec(0,F,d0);if(!arr.length)return 0;dom[i]=arr}
if(stopAfter==1)return 1;
let ret=domains(dom,bits,pop,stopAfter);hist[ret]=(hist[ret]||0)+1;return ret>0;
}
function domains(dom,bits,pop,stopAfter){let n=bits.length,all=bits.reduce((a,b)=>a|b,0n);function prop(t){
while(true){if(t.some(x=>!x.length))return false;let L=t.map(a=>a.reduce((l,m)=>l&m,all)),U=t.map(a=>a.reduce((l,m)=>l|m,0n)),chg=false;
for(let i=0;i<n;i++){let lo=0n,hi=0n;for(let k=0;k<n;k++){if(L[k]&bits[i])lo|=bits[k];if(U[k]&bits[i])hi|=bits[k];}
let a=t[i].filter(m=> {if((m&lo)!=lo||(m&hi)!=m)return false;for(let k=0;k<n;k++)if(k!=i&&pop(m&L[k])>2-Number(Boolean(m&bits[k])))return false;return true});
if(!a.length)return false;if(a.length<t[i].length){t[i]=a;chg=true}}
if(!chg)return true}}
let nodes=0;function branch(d){nodes++;if(!prop(d))return false;if(stopAfter==2)return true;let i=-1;for(let k=0;k<n;k++)if(d[k].length>1&&(i==-1||d[k].length<d[i].length))i=k;if(i<0)return true;
for(let m of d[i]){let dd=d.slice();dd[i]=[m];if(branch(dd))return true}return false}
return branch(dom)?1:-1;}

const perm=(a)=>a.length?a.flatMap(x=>perm(a.filter(y=>y!==x)).map(b=>[x,...b])):[[]];
const inds=m=>Array.from({length:16},(_,i)=>i).filter(i=>m>>i&1),remap=(m,p)=>inds(m).reduce((a,i)=>a|1<<p[i],0);
const auto=[];for(let p of perm(inds(255))){let q=G.map(m=>G.indexOf(remap(m,p)));if(q.every(x=>x>=0))auto.push([...q,...p.map(x=>x+8)])}
function run(j,adj){ADJ=adj;let rs=one(j).filter(([a,o])=>auto.every(p=>a*65536+o<=remap(a,p)*65536+remap(o,p)));
const ss=rs.map(([a,o])=>[inds(a&255),inds(a&65280),inds(o&255),inds(o&65280)]),str=ls=>ls.map(i=>ls.map(k=>nb[i]>>k&1).join("")).join("");
let num=0,two=0,pass=0,st=0,done=0,types={};
for(let i=0;i<rs.length;i++){let ls=ss[i].flat(),g=str(ls);
for(let j2=0;j2<rs.length;j2++){let sg=[ss[j2][0],ss[j2][1],ss[j2][3],ss[j2][2]];if(sg.some((v,k)=>v.length!=ss[i][k].length))continue;
for(let a of perm(sg[0]))for(let b of perm(sg[1]))for(let c of perm(sg[2]))for(let d of perm(sg[3])){
let l=[...a,...b,...c,...d];if(str(l)!=g)continue;num++;if(!check(ls,l))continue;two++;let f=faces(ls,l);
for(let [t,cap,e,s] of rs[i][2])for(let [t2,cap2,e2,s2] of rs[j2][2])if(f(s,s2)){pass++;let K=pc(t);if(K!==2+j)throw "partially aligned overlap";types[[K,e,e2]]=(types[[K,e,e2]]||0)+1;
if(j==1){let branchStats={};if(fullRows(ls,l,s,s2,branchStats,2)){st++;if(fullRows(ls,l,s,s2,{},0))throw "surviving 33-site core";}done++;}
}}}}
console.log('FINAL',j,adj,rs.length,num,two,pass,st,done,types);
if(j==1&&(rs.length!==330||num!==10944||two!==944||pass!==300||st!==40||done!==300))throw "bad one-double totals";
if(j==2&&adj&&(rs.length!==280||num!==15716||two!==327||pass!==1099))throw "bad adjacent two-double totals";
if(j==2&&!adj&&(rs.length!==486||two!==131||pass!==14))throw "bad nonadjacent two-double totals";}
let ADJ;const args=process.argv.slice(2);if(!args.length||args.includes('one'))run(1,false);if(!args.length||args.includes('adj'))run(2,true);if(!args.length||args.includes('nonadj'))run(2,false);

