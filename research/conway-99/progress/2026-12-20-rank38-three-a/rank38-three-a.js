// Node.js >=16; dependency-free, exact integer / finite-field certificate.
const F7=x=>(x%7+7)%7,enc=(a,b,c,d)=>49*(7*a+b)+7*c+d, normid=z=>Math.min(z,enc(...dig(z).map(x=>F7(-x)))),dig=z=>[Math.floor(z/343),Math.floor(z/49)%7,Math.floor(z/7)%7,z%7];
function setup(){
let G=Array.from({length:12},()=>new Set()),E=(a,b)=>{G[a].add(b);G[b].add(a)},mt=[[1,0,3,2],[2,3,0,1],[1,0,3,2]],ret=[0,2,1,3];
for(let h=0;h<3;h++)for(let i=0;i<4;i++)E(4*h+i,4*h+mt[h][i]);for(let i=0;i<4;i++){E(i,4+i);E(4+i,8+i);E(8+i,ret[i])}
const u=[1,4,3,6,6,4,3,1,0,0,0,0],v=[1,4,3,6,0,0,0,0,6,3,4,1],theta=x=>Math.floor(x/4);
let T=[],rhs=[],colid=(a,b)=>3*Math.min(a,b)+Math.max(a,b);
for(let h of [u,v])for(let i=0;i<12;i++)if(F7(3*h[i]-[...G[i]].reduce((s,j)=>s+h[j],0)))throw 'nonharmonic current';
for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){let w=2-Number(G[i].has(j))-Number(theta(i)===theta(j));for(let t of G[i])if(G[j].has(t))w--;if(w>0){T.push([[i,j],colid(theta(i),theta(j)),F7(u[i]+u[j])*7+F7(v[i]+v[j])]);rhs.push(w)}}
function perms(a){return a.length===0?[[]]:a.flatMap((x,i)=>perms(a.filter((e,j)=>j!==i)).map(t=>[x,...t]))}
const A=[];for(let z=0;z<2401;z++){let [a,b,c,d]=dig(z);if(F7(a*d-b*c)&&normid(z)===z)A.push([a,b,c,d])}
const ida=new Map(A.map((x,i)=>[enc(...x),i]));const mid=(a,b,c,d)=>ida.get(normid(enc(F7(a),F7(b),F7(c),F7(d))));
let maps=A.map(([a,b,c,d])=>Array.from({length:49},(_,i)=>{let x=Math.floor(i/7),y=i%7;return F7(a*x+b*y)*7+F7(c*x+d*y)}));
let mult=A.map(([a,b,c,d])=>Uint16Array.from(A,([e,f,g,h])=>mid(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)));
const I=mid(1,0,0,1);let inv=A.map((_,i)=>mult[i].indexOf(I));
const Q=[];let num=0, negAxisId=false;
for(let perm of perms([0,1,2]))for(let ord of perms([0,1,2,3].map(i=>i+4*perm[0]))){
 let f=ord.map(i=>[...G[i]].find(z=>theta(z)===perm[1])),g=f.map(i=>[...G[i]].find(z=>theta(z)===perm[2])),r=[...ord,...f,...g];
 if(!r.every((j,i)=>[...G[i]].every(v=>G[j].has(r[v]))))continue;
 let raw=[];for(let ix=0;ix<1008;ix++){for(let sg of [1,-1])if(r.every((j,i)=>maps[ix][7*u[i]+v[i]]===7*F7(sg*u[j])+F7(sg*v[j])))raw.push([ix,sg])}
 if(raw.length!==1)throw 'aut';if(perm.join()==='0,1,2' && raw[0][0]===I&&raw[0][1]===-1)negAxisId=true;
 Q.push(raw[0][0]);num++;
}
if(num!==12||!negAxisId||new Set(Q).size!==6)throw 'axes';let sym=[...new Set(Q)],M=1008;let vis=new Uint8Array(M*M),reps=[];
for(let i=0;i<M;i++)for(let j=i;j<M;j++){
 if(vis[i*M+j])continue;let n=0;
 for(let d of sym){const conj=x=>mult[d][mult[x][inv[d]]],a=conj(i),b=conj(j);
  for(let h of perms([a,b,I])){let x=mult[inv[h[2]]][h[0]],y=mult[inv[h[2]]][h[1]],code=x*M+y;
  if(!vis[code]){vis[code]=1;n++}}}
 reps.push([i,j,n])
}
if(!vis.every(v=>v)||reps.length!==28719||reps.reduce((s,x)=>s+x[2],0)!==1016064||T.length!==54||rhs.reduce((x,y)=>x+y,0)!==60)throw 'coverage';
let bucket=Array.from({length:9},()=>Array.from({length:49},()=>[])),nc=T.length;
for(let k=0;k<nc;k++)bucket[T[k][1]][T[k][2]].push(k);
let cfg=Array.from({length:nc},()=>new Int8Array(nc).fill(-1));let colLeft=[]
for(let i=0;i<nc;i++)for(let j=0;j<nc;j++){let c=[2,2,2];for(let z of [...T[i][0],...T[j][0]])c[theta(z)]--;
 if(c.some(z=>z<0))continue;let dst=c.flatMap((n,k)=>Array(n).fill(k));cfg[i][j]=colid(...dst);colLeft.push([i,j,cfg[i][j]])}
let target=[...rhs,...rhs,...rhs];for(let t=0;t<3;t++)for(let a=0;a<12;a++)for(let b=0;b<12;b++)target.push(2-Number(theta(a)===theta(b)));
let rowbase=3*nc;let req=target.reduce((a,v,i)=>v%2?(a|(1n<<BigInt(i))):a,0n);
let px=T.map(s=>T.map(t=>s[0].flatMap(v=>t[0].map(w=>12*v+w))));
let u75=A.map((u,ii)=>T.map(t=>maps[ii][t[2]])),minus=Array.from({length:49},(_,i)=>Int8Array.from({length:49},(_,j)=>{let a=Math.floor(i/7),b=i%7,c=Math.floor(j/7),d=j%7;return 7*F7(-a-c)+F7(-b-d)}));
return{G,T,nc,ida,A,reps,px,u75,minus,cfg,colLeft,bucket,target,req,rowbase}
}
function check(st,a,b,parity){let{T,nc,px,u75,minus,colLeft,bucket,target,req,rowbase}=st;
let cnt=new Uint16Array(target.length),cols=[],sz0=0;
let ma=u75[a],mb=u75[b];
for(let [i,j,t] of colLeft){
 let ks=bucket[t][minus[ma[i]][mb[j]]];if(!ks.length)continue;
 for(let k of ks){let rr=[i,nc+j,2*nc+k,...px[i][j].map(r=>rowbase+r),...px[i][k].map(r=>rowbase+144+r),...px[j][k].map(r=>rowbase+288+r)];for(let h of rr)cnt[h]++;cols.push(rr)}
}
for(let u=0;u<cnt.length;u++)if(cnt[u]<target[u])return [0,cols.length,u];
if(!parity)return [1,cols.length];
let par=parcheck(cols,target);if(par[0]<2||parity===1)return par;return intcheck(cols,target,T,nc,parity);}
function parcheck(cols,target){
 let nr=target.length,nw=Math.ceil(nr/32),Bs=Array(nr).fill(null),rank=0;let w=new Uint32Array(nw);
 for(let i=0;i<=cols.length;i++){
    w.fill(0);if(i<cols.length){for(let h of cols[i])w[h>>>5]|=1<<(h%32)}else{for(let h=0;h<nr;h++)if(target[h]%2)w[h>>>5]|=1<<(h%32)}
    let found=false;
    for(let j=0;j<nw;j++){
     while(w[j]){let k=j*32+31-Math.clz32(w[j]&-w[j]);if(!Bs[k]){if(i===cols.length)return [1,i,rank];Bs[k]=Uint32Array.from(w);rank++;found=true;break}
       let q=Bs[k];for(let h=j;h<nw;h++)w[h]^=q[h]
     }if(found)break
    }
 }
 return [2,cols.length,rank]
}
function run(args){let st=setup(),lo=Number(args[0]||0),hi=Math.min(st.reps.length,Number(args[1]||st.reps.length)),p=Number(args[2]||1),H=[0,0,0,0,0],raw=[0,0,0,0,0],sur=[],nnode=0,mn=0,ms=0;
console.log('reps',st.reps.length,'sq projective raw',st.reps.reduce((x,v)=>x+v[2],0));
for(let k=lo;k<hi;k++){
 let[a,b,n]=st.reps[k];let r=check(st,a,b,p);H[r[0]]++;raw[r[0]]+=n;if(r[0]>=2){nnode+=r[2];mn=Math.max(mn,r[2]);if(r[0]===4)ms++}if(r[0]>=3){sur.push(k);if(sur.length<=8)console.log('pass',k,a,b,r)}
 if(k%1000===999)console.log('step',k+1,H,raw);
}console.log('FINAL',lo,hi,H,raw,nnode,mn,ms,JSON.stringify(sur))
}


function intcheck(cols,tar,T,nc,mode){
let nr=tar.length,n=cols.length,inv=Array.from({length:nr},()=>[]),tri=new Map(),conf=Array.from({length:n},()=>new Set);for(let j=0;j<n;j++){for(let r of cols[j])inv[r].push(j);
 let a=cols[j][0],b=cols[j][1]-nc,c=cols[j][2]-2*nc,pts=[...T[a][0],...T[b][0].map(x=>x+12),...T[c][0].map(x=>x+24)];
 for(let u=0;u<4;u++)for(let v=u+1;v<5;v++)for(let w=v+1;w<6;w++){
 let sig=(pts[u]*36+pts[v])*36+pts[w],pr=tri.get(sig);if(!pr){tri.set(sig,[j]);continue}for(let i of pr){conf[i].add(j);conf[j].add(i)}pr.push(j)
 }}
conf=conf.map(z=>[...z]);let status=new Int8Array(n),rhs=Int16Array.from(tar),av=Int16Array.from(inv,r=>r.length),undo=[],nodes=0,front=0,sol=0;
const set=(j,val,todo)=>{if(status[j])return status[j]===val;status[j]=val;undo.push(j);
 for(let r of cols[j]){av[r]--;if(val>0)rhs[r]--;todo.push(r)}
 if(val>0){for(let p of conf[j]){if(status[p]>0)return false;if(status[p]<0)continue;status[p]=-1;undo.push(p);for(let r of cols[p]){av[r]--;todo.push(r)}}}
 return true
};
const back=t=>{while(undo.length>t){let j=undo.pop(),v=status[j];for(let r of cols[j]){av[r]++;if(v>0)rhs[r]++}status[j]=0}};
const prop=todo=>{while(todo.length){let r=todo.pop(),v=rhs[r],m=av[r];if(v<0||v>m)return false;if(m&&(!v||v===m)){let s=v?1:-1;for(let j of inv[r])if(!status[j]&&!set(j,s,todo))return false}}return true};
function walk(){
 nodes++;
 let h=-1,score=1e9;
 for(let r=0;r<nr;r++){let a=rhs[r],b=av[r];if(!a)continue;let s=a===1?b:a===2?b*(b-1)/2:1e6;if(s<score){score=s;h=r;if(s<=2)break}}
 if(h<0){sol++;let z=[];for(let j=0;j<n;j++)if(status[j]>0)z.push(cols[j].slice(0,3));if(sol===1)front=z;return 1}
 let row=inv[h].filter(j=>!status[j]),p0=undo.length;
 // Branch on the most constrained exact row; selected subsets must include exactly rhs[h] entries.
 let rq=rhs[h],first=0,buf=[];
 function take(pos,need){
  if(!need){let ok=true,td=[];for(let i=0;i<row.length;i++){let j=row[i],v=buf.includes(i)?1:-1;if(!set(j,v,td)){ok=false;break}}let out=(ok&&prop(td))?walk():0;back(p0);return out}
  for(let i=pos;i<=row.length-need;i++){buf.push(i);let w=take(i+1,need-1);buf.pop();if(w)return w}
  return 0}
 return take(0,rq)
}
let td=tar.map((v,i)=>i),passing=prop(td)?walk():0;
return[passing===0?2:(passing===1?3:4),n,nodes,passing===1?front:0]
}
if(typeof process==='object')run(process.argv.slice(2));
