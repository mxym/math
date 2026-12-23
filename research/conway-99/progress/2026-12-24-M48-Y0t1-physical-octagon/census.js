"use strict";const assert=require('assert'),zl=require('zlib');const P=[[2,0],[4,4],[0,2],[3,4],[5,0],[3,3],[0,5],[4,3]],mod=x=>(x%7+7)%7;
function good(a,n,x,y,d){
 if(a<0)return good(-a,n,mod(-x),mod(-y),-d);
 if(n<11*a||(n-a)%2!=0||a==0&&(0<n&&n<=20||n==24)||a==1&&(n<=21||n==27)||a==2&&[24,26,28].includes(n)||a==3&&[33,35,37].includes(n))return false;
 if(mod(9*n-11*a*a-6*(x*x+y*y))||mod(9*d-44*a-12*x)||(9*d-44*a)**2>220*(9*n-11*a*a))return false;
 if(a==4&&n==44)return P.some(p=>p[0]==x&&p[1]==y)&&0<=d&&d<=44&&((x==2&&y==0)==(d==44));
 return a!=2||n!=22||0<=d&&d<=22}
let allowedCache=new Map();function legal(a,n,x,y,d){if(n<0)return false;assert(n<512&&Math.abs(d)<400);let old=(((a*512+n)*7+x)*7+y)*1024+d+400;if(allowedCache.has(old))return allowedCache.get(old);let yes=true;for(let m=-6;m<=6;m++){let u=a+4*m,k=Math.floor((u+4)/9);if(!good(u-9*k,n+44*m*m+2*m*d-22*u*k+99*k*k,mod(x+2*m),y,d+44*m-44*k)){yes=false;break}}allowedCache.set(old,yes);return yes}
const alphabet=[[44],[7,14,21,28],[11,18,25],[15,22,29],[6,13,20,27]],aph=(i,j)=>alphabet[Math.min(Math.abs(i-j),8-Math.abs(i-j))], B=Array.from({length:8},()=>Array(8).fill(44)), quad=[],sum=x=>x.reduce((a,b)=>a+b,0);
function range(n){return [...Array(n).keys()]}
function each(choices,f){let a=Array(choices.length);function rec(i){if(i==a.length)f(a);else for(a[i]of choices[i])rec(i+1)}rec(0)}
function sorted(ss){return ss.slice().sort((a,b)=>a-b)}
function build(I){let es=[],as=[], cs=[];for(let i=0;i<4;i++)for(let j=0;j<i;j++){es.push([I[j],I[i]]);as.push(aph(I[j],I[i]))}
each(Array(4).fill([-1,0,1]),t=>{if(t.find(x=>x)!=1)return;let q0=4*sum(t),k=Math.floor((q0+4)/9),q=q0-9*k,ss=q<0?-1:1,dx=mod(ss*sum(t.map((v,i)=>v*P[I[i]][0]))),dy=mod(ss*sum(t.map((v,i)=>v*P[I[i]][1])));let jtrue=q*ss==4?P.findIndex(([x,y])=>x==dx&&y==dy):-1;cs.push({t:t.slice(),q:Math.abs(q),k,ss,co:-22*k*q0+99*k*k,jtrue,xy:I.map(l=>[mod(4*(P[l][0]*dx+P[l][1]*dy)),mod(4*(P[l][0]*dy-P[l][1]*dx))])})});
let ok=new Uint8Array(4096);let nvalid=0;each(as,v=>{let key=0;for(let i=0;i<6;i++){let [x,y]=es[i];B[x][y]=B[y][x]=v[i];key=4*key+(v[i]-as[i][0])/7}let good=true;
for(let {t,q,k,ss,co,jtrue,xy}of cs){let d=I.map(i=>sum(I.map((l,j)=>B[i][l]*t[j])));let n=co+sum(t.map((v,i)=>v*d[i]));for(let u=0;u<4;u++){let e=ss*(d[u]-44*k);if(!legal(q,n,...xy[u],e)||q==4&&n==44&&I.includes(jtrue)&&B[jtrue][I[u]]!=e){good=false;break}}if(!good)break}
if(good){ok[key]=1;nvalid++}});
let meta={I,es,as,ok,nvalid,test(){let key=0;for(let i=0;i<6;i++)key=4*key+(B[es[i][0]][es[i][1]]-as[i][0])/7;return ok[key]==1}};quad.push(meta);return meta}
for(let i=0;i<5;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<7;k++)for(let l=k+1;l<8;l++)build([i,j,k,l]);
// Verify by direct permutation of all six-edge base-four indices, before symmetry compression.
for(let q of quad)for(let sg of[-1,1])for(let rot=0;rot<8;rot++){
 let x=i=>(8+sg*i+rot)%8, qq=quad.find(r=>r.I.join()==sorted(q.I.map(x)).join());
 let jp=qq.es.map(([i,j])=>q.es.findIndex(([u,v])=>(x(u)==i&&x(v)==j)||(x(u)==j&&x(v)==i)));
 for(let c=0;c<4096;c++){let y=0;for(let u of jp)y=4*y+((c>>(2*(5-u)))&3);assert.strictEqual(q.ok[c],qq.ok[y])}}
function qs(I,n){let ix=new Set(I);return quad.filter(x=>x.I.filter(l=>ix.has(l)).length==n)}
function makeShore(I,J){let labs=[],as=[],QQ=qs(I,4)[0],ex=[];for(let j of J)ex[j]=[...quad.filter(x=>x.I.includes(j)&&x.I.filter(i=>I.includes(i)).length==3)];for(let e of QQ.es){labs.push(e);as.push(aph(...e))}
each(as,v=>{for(let [a,[x,y]]of labs.entries())B[x][y]=B[y][x]=v[a];if(!QQ.test())return;let row=I.map(i=>sum(I.map(j=>B[i][j]))),opts=[],pre=[];for(let j of J){opts[j]={};pre[j]={};each(I.map(i=>aph(i,j)),vs=>{for(let i=0;i<4;i++)B[I[i]][j]=B[j][I[i]]=vs[i];if(!ex[j].every(qq=>qq.test()))return;let s=sum(vs);if(!opts[j][s])opts[j][s]=[];opts[j][s].push(vs.slice());})}

let al={I,J,v:v.slice(),row,opts,pre,s:sum(row)};labs0.push(al)});
return labs0.splice(0)}
let labs0=[], E=[0,2,4,6],O=[1,3,5,7],a=makeShore(E,O),b=makeShore(O,E);
let hist=(arr,fn)=>arr.reduce((h,v)=>{let k=fn(v);h[k]=(h[k]||0)+1;return h},{});
console.log("QUADS",quad.length,"SHORES",a.length,b.length,JSON.stringify(hist(a,x=>x.s)));let pairs=[];
for(let aa of a)for(let bb of b)if(aa.s==bb.s){let row=E.map((e,i)=>bb.opts[e][aa.row[i]]),col=O.map((o,i)=>aa.opts[o][bb.row[i]]);if(row.every(x=>x)&&col.every(x=>x))pairs.push([aa,bb,row,col]);}
console.log("PAIRTEST",pairs.length,JSON.stringify(hist(pairs,x=>x[0].s)));

const findq=I=>quad.find(q=>q.I.join()==sorted(I).join()), EQQ=findq(E),OQQ=findq(O);
function fill(vs,qq){for(let k=0;k<6;k++){let [i,j]=qq.es[k];B[i][j]=B[j][i]=vs[k]}}
const sem=[];
for(let sg of [1,-1])for(let rot=0;rot<8;rot++){let key=[...EQQ.es,...OQQ.es].map(([i,j])=>[(rot+sg*i+8)%8,(rot+sg*j+8)%8]);sem.push(key)}
function orbit(){let vv=sem.map(edges=>edges.reduce((k,[i,j])=>4*k+(B[i][j]-aph(i,j)[0])/7,0));return vv[0]==Math.min(...vv)?new Set(vv).size:0}
const out=Object.create(null),hm=Object.create(null),q22=qs(E,2),cm=0,quart2={};
for(let i=0;i<4;i++)for(let j=i+1;j<4;j++)quart2[4*i+j]=q22.filter(x=>x.I.includes(E[i])&&x.I.includes(E[j]));
const stat=new Map(); let prN=0,prW=0,tst=0,total=0,rep=0,raw=0,symcnt=0,start=Date.now(), sample=[];
function keyv(v){return ((v[0]*32+v[1])*32+v[2])*32+v[3]}
for(let [A,C,rows,cols]of pairs){fill(A.v,EQQ);fill(C.v,OQQ);let nrot=orbit();if(!nrot)continue;prN++;prW+=nrot; 
let mr=[],mi=[];for(let i=0;i<4;i++){
 let kk=rows[i].map(x=>keyv(x));mr.push(new Map(kk.map((v,i)=>[v,i])));mi.push(new Set(kk));}
const nr=rows.map(x=>x.length);let xcode=v=>v.reduce((k,q)=>k*32+q,0);
let prefixes=cols.map((opts)=>{let p=[new Set(),new Set(),new Set(),new Set(),new Set()];for(let c of opts){let k=0;for(let i=0;i<4;i++)p[i+1].add(k=k*32+c[i])}return p});
let co=Array.from({length:4},()=>[]);for(let j=0;j<4;j++)for(let i=0;i<j;i++){let qq=quart2[i*4+j],a=Array.from({length:nr[i]},()=>new Uint8Array(nr[j]));for(let ii=0;ii<nr[i];ii++){for(let k=0;k<4;k++)B[E[i]][O[k]]=B[O[k]][E[i]]=rows[i][ii][k];for(let jj=0;jj<nr[j];jj++){for(let k=0;k<4;k++)B[E[j]][O[k]]=B[O[k]][E[j]]=rows[j][jj][k];if(qq.every(q=>q.test()))a[ii][jj]=1}}
co[i][j]=a;}
let path=[-1,-1,-1,-1],pref=Array.from({length:5},()=>[0,0,0,0]),marg=Array.from({length:5},()=>[0,0,0,0]);function rec(i){let last=-1;if(i==3){let v=O.map((o,l)=>C.row[l]-marg[3][l]);last=mr[3].get(keyv(v));if(last===undefined||!v.every((a,k)=>a==rows[3][last][k]))return}
 for(let u=last<0?0:last;u<(last<0?nr[i]:last+1);u++){let v=rows[i][u];let yes=true;for(let j=0;j<i;j++)if(!co[j][i][path[j]][u]){yes=false;break}if(!yes)continue;
 for(let k=0;k<4;k++){let z=32*pref[i][k]+v[k];if(!prefixes[k][i+1].has(z)){yes=false;break}pref[i+1][k]=z;marg[i+1][k]=marg[i][k]+v[k]}if(!yes)continue;path[i]=u;
 if(i<3){rec(i+1);continue}rep++;total+=nrot;hm[A.s]=(hm[A.s]||0)+nrot;
for(let i2=0;i2<4;i2++){let vr=rows[i2][path[i2]];for(let j2=0;j2<4;j2++)B[E[i2]][O[j2]]=B[O[j2]][E[i2]]=vr[j2]}
let hi=Array(16).fill(0);for(let i2=0;i2<8;i2++)for(let l=1;l<5;l++){let j=(i2+l)%8;if(l==4&&i2>3)continue;let ix=aph(i2,j).indexOf(B[i2][j]);hi[(l-1)*4+ix]++}let kk=hi.join(',');stat.set(kk,(stat.get(kk)||0)+nrot);if(process.argv.includes("--matrices"))console.log("G",nrot,...A.v,...C.v,...path.flatMap((u,i)=>rows[i][u]));if(sample.length<2)sample.push([A.v,C.v,path.map((u,i)=>rows[i][u])]);}
}rec(0);
if(prN%100==0&&Date.now()-start>10000){console.log("progress",prN,prW,rep,total,Date.now()-start);start=Date.now()}
}
let sr=[...stat.keys()].sort(),sg=require('crypto').createHash('sha256').update(sr.join('\n')+'\n').digest('hex');assert.deepStrictEqual([a.length,b.length,pairs.length,prN,prW,rep,total,sr.length],[794,794,42397,2960,42397,54806,665455,6853]);assert.strictEqual(sg,'3628610c5dd890282f6c54eadf7099cd7a65aca2922ad62bb9aaea125ec944b8');console.log('TOTAL',a.length,b.length,pairs.length,prN,prW,rep,total,sr.length,sg);console.log('EXT',Array.from({length:16},(_,j)=>[Math.min(...sr.map(q=>Number(q.split(',')[j]))),Math.max(...sr.map(q=>Number(q.split(',')[j])))]));if(process.argv.includes('--packed'))console.log(zl.deflateSync(Buffer.from(sr.flatMap(s=>s.split(',').map(Number))),{level:9}).toString('base64'));
