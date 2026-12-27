const n=65536,R=[53,77,83,106,154,166,169,212],N=R.map(x=>x<<8).concat(R.map((x,j)=>R.reduce((t,y,i)=>t|(((y>>j)&1)<<i),0)));
const pc=new Uint8Array(n), ed=new Uint8Array(n),dm=new Uint8Array(n),df=new Uint8Array(n);const bc=x=>pc[x],id=x=>31-Math.clz32(x&-x);
for(let s=1;s<n;s++){let k=id(s),a=s&(s-1);pc[s]=pc[a]+1;ed[s]=ed[a]+bc(N[k]&a);dm[s]=Math.max(dm[a],bc(N[k]&a));for(let z=N[k]&a;z;z&=z-1)dm[s]=Math.max(dm[s],bc(s&N[id(z)]));}
for(let s=1;s<n;s++){let k=id(s),a=s&(s-1);df[s]=df[a];for(let z=a;z;z&=z-1)df[s]+=bc(N[k]&N[id(z)])==1}function shape(P,M,t){let F=255;let C=[P&F,P&(65280),M&F,M&(65280)],a=pc[C[0]],d=pc[C[1]],c=pc[C[2]],b=pc[C[3]];if(a+b-c-d!=t)return;if(t==7&&(!d||c))return;if(t==-7&&(!a||b))return;let e=0;for(let i=0;i<4;i++){let X=C[i],pos=i<2,opp=pos?M:P;let same=pos?P:M, need=(pos?6:2)*pc[X];for(let z=X;z;z&=z-1){let j=id(z),r=bc(opp&N[j]);if(r>(pos?7:3))return;need+=bc(same&N[j])-r;if(pos)e+=r}let U=(pos?17:6)-pc[opp];if(need>U+Math.min(U,df[X]))return}
return [a,b,c,d,e]}
const I=(m)=>{let q=[];for(;m;m&=m-1)q.push(id(m));return q};
let ctotal=0, set=new Set(),keys=[],km=new Map(),seen=new Map();
const key=s=>{if(!km.has(s)){keys.push(s);km.set(s,keys.length-1)}return km.get(s)};
const flip=(m,pi)=>I(m).reduce((v,i)=>v|1<<pi[i],0);
let EX=[];for(let a=0;a<65536;a++)if(pc[a]<=4&&pc[a&255]==pc[a>>8]&&I(a).every(i=>I(a&((1<<i)-1)).every(j=>pc[N[i]&N[j]]<=1))&&Array.from({length:16},(_,i)=>pc[N[i]&a]<=2-((a>>i)&1)).every(Boolean))EX.push(a);
const S=255,T=65280,F=65535,SM=m=>pc[m&S]-pc[m&T];
let cts={},by=new Map();let ci=[];for(let m=0;m<=F;m++)if(!ed[m])ci.push(m);
const GG=[];const p8=[0,3,7,6,2,5,1,4];for(let off=0;off<8;off++)for(let sg of[-1,1]){
 let t=Array(16);for(let k=0;k<8;k++)t[p8[k]]=p8[(off+sg*k+8)%8];for(let i=8;i<16;i++){let u=0;for(let z=N[i];z;z&=z-1)u|=1<<t[id(z)];t[i]=N.indexOf(u,8)}if(t.every(x=>x>=0))GG.push(t)}
const act=(p,m)=>{let u=0;for(let z=m;z;z&=z-1)u|=1<<p[id(z)];return u};
for(let p of GG){if(new Set(p).size!=16||Array.from({length:16},(_,i)=>act(p,N[i])!=N[p[i]]).some(Boolean))throw Error("invalid symmetry")}let can=new Map();function glob(x,y){let t=1e30;for(let pi of GG){let v=act(pi,x),u=act(pi,y);t=Math.min(t,Math.min(u*65536+v,v*65536+u))}return t}
for(let i=0;i<ci.length;i++)for(let j=i;j<ci.length;j++){
 let x=ci[i],y=ci[j],f=x|y;if(x&y)continue;let a=Math.abs(SM(x)-SM(y)),k=(pc[f]-a)/2;if(a!=3||k==0)continue;
 if(I(F^f).some(z=>pc[N[z]&x]>2||pc[N[z]&y]>2))continue;
 let key=a+':'+k;cts[key]=(cts[key]||0)+1;let h=glob(x,y);can.set(h,[h>>16,h&65535,a,k])
}
const jobs=[...can.values()];const ED=function(i,j){return N[i]>>j&1}, pl=(x)=>pc[x];
const extRec=new Map();
function part(S,Rm,from,to){
 let sh=from,dual=to,O=F^Rm;let verts=I(F^S),opp=I(O),d=[];
 for(let i of verts){
  let need=0;for(let j=0;j<sh.length;j++)if(ED(i,sh[j]))need|=1<<dual[j];
  let arr=EX.filter(w=>(w&Rm)==need&&sh.every((k,j)=>pc[N[i]&N[k]]+pc[w&N[dual[j]]&O]<=2-ED(i,k)));
  if(!arr.length)return null;d.push(arr)
 }return {vs:verts,os:opp,dom:d,S,B:Rm}
}
let nodes=0,boards=[],images=new Set();let embedN=0,passN=0,acN=0;
function geomOne(S,B,xx,yy,edge){
 let l=part(S,B,xx,yy),r=part(B,S,yy,xx);if(!l||!r)return false;
 let o=F^B,z=F^S;let rs=[l,r];
 let keyPivot=xx.findIndex((v,k)=>(v<8)!=(yy[k]<8));let pivot=[xx[keyPivot],yy[keyPivot]],eps=pivot[0]<8?1:-1;
 const yv=[Array(16).fill(0),Array(16).fill(0)], sg=i=>i<8?1:-1, Os=[xx,yy];
 const labels=[Array.from({length:16},(_,i)=>i),Array.from({length:16},(_,i)=>yy.includes(i)?xx[yy.indexOf(i)]:16+i)];
 for(let h=0;h<2;h++)for(let i=0;i<16;i++){
  let l=Os[h].indexOf(i);let w=((h?-1:1)*sg(i)+(l<0?0:(h?1:-1)*sg(Os[1-h][l])))*eps;
  yv[h][i]=i==pivot[h]?3-w: -ED(i,pivot[h])-w;
 }
 let pos=Array.from(new Set(labels.flatMap((aa,h)=>aa.filter((t,i)=>yv[h][i]==1))));
 if(pos.length!=5)throw Error('not all 121 positives mapped');
 let rem=pos.filter(t=>t!=pivot[0]);const epi=rem[edge[0]],epj=rem[edge[1]],ep=x=>x==epi||x==epj;
 for(let h=0;h<2;h++)for(let j=0;j<16;j++)for(let i=0;i<j;i++){
   if(yv[h][i]==1&&yv[h][j]==1&&ED(i,j)!= (ep(labels[h][i])&&ep(labels[h][j])))return false;
   if(yv[h][i]==-1&&yv[h][j]==-1&&ED(i,j))return false;
 }
 for(let h=0;h<2;h++)for(let q=0;q<rs[h].vs.length;q++){
  let v=rs[h].vs[q],Y=yv[h][v],name=labels[h][v];
  rs[h].dom[q]=rs[h].dom[q].filter(s=>{
   let cn=pc[N[v]&N[pivot[h]]]+pc[s&N[pivot[1-h]]&(F^rs[h].B)];let a=0,b=0,pe=0;
   const bi=I(N[v]).map(i=>[h,i]).concat(I(s&(F^rs[h].B)).map(i=>[1-h,i]));
   for(let [g,i]of bi){if(yv[g][i]==1){a++;if(ep(labels[g][i]))pe++}else b+=yv[g][i]==-1}
   if(Y==-1&&(a!=2||b))return false;if(Y==1&&(a!=+ep(name)||ep(name)!=!!pe||cn!=(ep(name)?0:1)))return false;
   if(Y==0&&a>2)return false;
   return b+2-ED(v,pivot[h])-cn-a==2+4*Y
  });
  if(!rs[h].dom[q].length)return false
 }
 function bit(x,i){return x>>i&1}
 // Same-home and cross-home pairs must simultaneously respect incidence and the union codegrees.
 let defs=[[],[]];
 for(let h=0;h<2;h++){
   let v=rs[h],t=rs[1-h];for(let q=0;q<v.vs.length;q++){
    let i=v.vs[q];defs[h][q]=[];
    for(let q2=0;q2<v.vs.length;q2++)if(q!=q2){
     let k=v.vs[q2],lim=2-ED(i,k)-pc[N[i]&N[k]];defs[h][q].push([h,q2,(a,b)=>!(ED(i,k)&&pc[a]==4&&pc[b]==4)&&pc[a&b&(F^v.B)]<=lim]);
    }
    for(let j2=0;j2<t.vs.length;j2++){
     let j=t.vs[j2];defs[h][q].push([1-h,j2,(a,b)=>bit(a,j)==bit(b,i)&&pc[a&N[j]]+pc[b&N[i]&(F^v.S)]<=2-bit(a,j)]);
    }
   }
 }
 function rec(dom){
  nodes++;
  for(let rep=0;rep<1000;rep++){
   let changed=false;for(let h=0;h<2;h++)for(let q=0;q<rs[h].vs.length;q++){
    let before=dom[h][q],after=before.filter(a=>defs[h][q].every(([side,k,f])=>dom[side][k].some(b=>f(a,b))));
    if(!after.length)return;if(after.length!=before.length){dom[h][q]=after;changed=true}
   }
   if(!changed)break
  }
  let best=999,j0=-1,h0;
  for(let h=0;h<2;h++)for(let q=0;q<dom[h].length;q++){let l=dom[h][q].length;if(l>1&&l<best){best=l;j0=q;h0=h}}
  if(j0<0){let data=[xx.slice(),yy.slice(),pivot.slice(),epi,epj,dom[0].map(k=>k[0])];
   let key=data.map(k=>Array.isArray(k)?k.join(','):k).join('/');if(!images.has(key)){images.add(key);boards.push(data)}return}
  for(let v of dom[h0][j0]){let out=[dom[0].slice(),dom[1].slice()];out[h0][j0]=[v];rec(out)}
 }
 rec(rs.map(l=>l.dom));return false
}
function viable(x,y,a,k){
 if(SM(x)-SM(y)<0)[x,y]=[y,x];
 // Distinct same-sign doubles of the norm-26 near difference at nonadjacent sites are impossible (charge2 floor 22).
 if(a==3&&(pc[x&T]>1||pc[y&255]>1))return false;
 if(a==3&&k==2 && !(N[id(x&T)]&(y&255)))return false;
 let S=x|y;if(3*Math.abs(SM(S))>16-pc[S])return false;
 let xx=I(S).sort((i,j)=>pc[N[j]&S]-pc[N[i]&S]),yy=Array(xx.length);
 function dfs(p,used,gg){
  if(p==xx.length){if(k>=2)throw Error("nonempty k>=2 embedding");embedN++;for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)if(geomOne(S,used,xx,yy,[i,j]))return true;return false}
  let i=xx[p],opts=(x>>i&1?255:65280)&~used;
  for(let k=0;k<p;k++){if(ED(i,xx[k]))opts&=N[yy[k]];else opts&=~N[yy[k]]}
  for(let m=opts;m;m&=m-1){
   let j=id(m);if(gg.some(pi=>pi[j]<j))continue;
   let bad=false;for(let q=0;q<p;q++){
    let l=xx[q],b=yy[q];if(pc[N[i]&N[l]&~S]+pc[N[j]&N[b]]>2-ED(i,l)){bad=true;break}
   }if(bad)continue;yy[p]=j;
   if(dfs(p+1,used|1<<j,gg.filter(pi=>pi[j]==j)))return true
  }return false
 }return dfs(0,0,GG)
}

const passes={};for(const [x,y,a,k]of jobs){passes[k]=(passes[k]||0)+1;viable(x,y,a,k)}
const same=(a,b)=>JSON.stringify(a)==JSON.stringify(b);
if(!(GG.length==8&&EX.length==113&&cts['3:1']==3488&&cts['3:2']==2000&&cts['3:3']==16&&passes[1]==436&&passes[2]==250&&passes[3]==2&&Object.keys(passes).length==3&&embedN==784&&nodes==288&&boards.length==72))throw Error('coverage totals');
console.error('covers 3488+2000+16 colorings, 436+250+2 representatives. k>=2 has no embedding; k1 gives 784 embeddings, 288 propagated assembly nodes, 72 complete boards.');
console.log(JSON.stringify(boards));
