const check=(emit)=>{
const M=new Int32Array(16*16), F=new Int32Array(15), log=new Int32Array(16)
for(let x=1,j=0;j<15;j++){F[j]=x;log[x]=j;x=2*x ^ (x&8?19:0)}
for(let a=1;a<16;a++)for(let b=1;b<16;b++)M[a*16+b]=F[(log[a]+log[b])%15]
let P=[1,16,256,273],codes=[0,0,0,0]
for(let x=2;x<16;x++)for(let y=2;y<16;y++)if(x!=y){P.push(1+x*16+y*256);codes.push(x*16+y)}
const m=P.length,L=m*m,T=new Int8Array(m*L)
T.fill(-1)
for(let i=0;i<m;i++)for(let j=0;j<m;j++){
 let A=P[i],B=P[j],a=A&15,b=(A>>4)&15,c=A>>8,d=B&15,e=(B>>4)&15,f=B>>8
 let p=(M[b*16+f]^M[c*16+e])*16,q=(M[a*16+f]^M[c*16+d])*16,r=(M[b*16+d]^M[a*16+e])*16
 for(let k=0;k<m;k++){let C=P[k],t=M[p+(C&15)]^M[q+((C>>4)&15)]^M[r+(C>>8)];if(t)T[i*L+j*m+k]=log[t]}
}
const U=new Int32Array(14), count=new Int32Array(14), tested=new Int32Array(14),lifted=new Int32Array(14)
for(let i=0;i<4;i++)U[i]=i
let entries=new Int32Array(13), X=new Int32Array(13), Y=new Int32Array(13)
let exp=Array.from({length:64},(_,j)=>F[j%15])
function canonical(n){
 let cut=codes[U[4]]
 for(let i=0;i<n;i++) for(let j=0;j<n;j++) if(i!=j)for(let k=0;k<n;k++)if(j!=k&&i!=k){
  let a=U[j]*L+U[k]*m,b=U[i]*L+U[k]*m,c=U[i]*L+U[j]*m,g=0
  for(let l=0;l<n;l++)if(l!=i&&l!=j&&l!=k){
   let t=U[l];X[g]=T[b+t]-T[a+t];Y[g]=T[c+t]-T[a+t];g++
  }
  for(let h=0;h<g;h++){
   let u=30-X[h],v=30-Y[h],s=0,tie=false
   for(let w=0;w<g;w++)if(w!=h){
    let z=16*exp[X[w]+u]+exp[Y[w]+v]
    if(z<cut)return false
    if(z==cut)tie=true
    entries[s++]=z
   }
   if(tie){
    for(let l=1;l<s;l++){let r=l,t=entries[l];while(r>0&&entries[r-1]>t){entries[r]=entries[r-1];r--}entries[r]=t}
    for(let l=0;l<s;l++){
     if(entries[l]<codes[U[4+l]])return false
     if(entries[l]>codes[U[4+l]])break
    }
   }
  }
 }
 return true
}
let orbit=Array.from(P,v=>Array.from({length:3},(_,j)=>Array.from({length:5},(_,k)=>{
 let h=16*F[3*k+j];return M[h+(v&15)]+16*M[h+((v>>4)&15)]+256*M[h+(v>>8)]
})))
let seen=new Uint8Array(4096),chosen=[],buf=Array.from({length:13},()=>new Int32Array(325)),sol=[],complete=0
function lift(d){
 lifted[d]++
 if(d==13){sol.push(chosen.slice());return}
 for(let j=0;j<(d?3:1);j++){
  let base=chosen.length,n=0,ok=true
  for(let z of orbit[U[d]][j]){
   for(let h of chosen){
    let g=z^h
    if(!g||seen[g]){ok=false;break}
    seen[g]=1;buf[d][n++]=g
   }
   if(!ok)break
   chosen.push(z)
  }
  if(ok)lift(d+1)
  chosen.length=base
  while(n)seen[buf[d][--n]]=0
 }
}
function add(n,h){
 for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(T[U[i]*L+U[j]*m+h]<0)return false
 return true
}
function dfs(n){
 tested[n]++
 if(n>=5&&!canonical(n))return
 count[n]++
 if(n===13){
  let a=4
  for(;a<m;a++)if(add(n,a))break
  if(a===m){complete++;emit(["complete",Array.from(U.slice(4,13),j=>codes[j])])}
  lift(0);return
 }
 for(let h=U[n-1]+1;h<m;h++)if(add(n,h)){U[n]=h;dfs(n+1)}
}
dfs(4)
emit([Array.from(tested),Array.from(count),Array.from(lifted),complete,sol.length])
function mul(a,b){let z=0;while(b){if(b&1)z^=a;a=a*2^(a&2048?4179:0);b>>=1}return z}
function iota(a){let z=0;for(let i=3;i>=0;i--)z=mul(z,1970)^((a>>i)&1);return z}
function map(z){return iota(z&15)^mul(iota((z>>4)&15),323)^mul(iota(z>>8),3722)}
let im=new Set(),norm=new Set()
for(let i=0;i<4096;i++){im.add(map(i));let z=i;for(let j=0;j<6;j++)z=mul(z,z);if(mul(i,z)==1)norm.add(i)}
for(let a of sol){
 let ext=new Set(Array.from({length:4096},(_,i)=>i))
 for(let x of a)for(let y of a)for(let z of a)ext.delete(x^y^z)
 emit([a.filter((v,i)=>i%5==0),im.size,norm.size,new Set(a.map(map)).size,a.every(x=>norm.has(map(x))),[...ext]])
}
}
check(x=>console.log(JSON.stringify(x)))
