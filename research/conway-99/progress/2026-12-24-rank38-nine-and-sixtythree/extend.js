
const pc=n=>{n-=n>>>1&0x55555555;n=(n&0x33333333)+(n>>>2&0x33333333);return ((n+(n>>>4)&0x0f0f0f0f)*0x01010101)>>>24}
const H=Array(7).fill(0);let sol=0;let first=[],names=new Set;
function solve(B){
 const [gi,ix,olds,F,diag,M]=B;
 const target=10-olds.length; const n=F.length,A=Array.from({length:n},()=>new Uint8Array(n));
 for(let i=0;i<n;i++)for(let j=0;j<i;j++){
  let [s,w,c,h]=F[i],[t,W,C,H]=F[j],k=pc(s&t);if(k>2)continue;
  let z=w.reduce((a,x,l)=>a+x*C[l],0)+h.reduce((a,x,l)=>a+x*H[l]*diag[l],0);
  if(z%7===1<<k)A[i][j]=A[j][i]=1;
 }

 if(n>=65536||diag.length>3)throw Error('index width');const kk=diag.length,V=new Map(),sym=[];function hcode(h){return h.reduce((a,b)=>a*7+b,0)}
 for(let i=0;i<n;i++)V.set(343*F[i][0]+hcode(F[i][3]),i);
 for(let q=1;q<7**kk;q++){
  let d=q,u=[];for(let i=0;i<kk;i++){u.unshift(d%7);d=d/7|0}
  if(u.find(t=>t)!==1)continue;let h=u.reduce((s,t,i)=>s+t*t*diag[i],0)%7;if(!h)continue;
  let inv=1;while(inv*h%7!==1)inv++;
  let pm=new Uint16Array(n),ok=true;
  for(let i=0;i<n;i++){let z=F[i][3],q2=2*inv*z.reduce((a,t,j)=>a+t*u[j]*diag[j],0)%7;
   let k=V.get(F[i][0]*343+hcode(z.map((t,j)=>(t+49-q2*u[j])%7)));
   if(k===undefined){ok=false;break}pm[i]=k
  }
  if(ok)sym.push(pm)
 }
 for(let im=0;im<M.length;im++){const G=M[im],ma=new Uint8Array(14),gr=new Uint8Array(14);
  for(let h=0;h<7;h++){let [i,j]=G[h];ma[i]=j;ma[j]=i;gr[i]=gr[j]=h}
  let ca=new Map;const bit=(a,b)=>1n<<BigInt(Math.min(a,b)*14+Math.max(a,b));
  function info(s){
   if(ca.has(s))return ca.get(s);let T=[],gm=0,mirror=0;for(let t=0;t<14;t++)if(s>>t&1){T.push(t);gm|=1<<gr[t];mirror|=1<<ma[t]}
   if(pc(gm)!=4){ca.set(s,null);return null}let P=0n;for(let i=0;i<4;i++)for(let j=0;j<i;j++)P|=bit(T[i],T[j]);
   const UG=G.filter((_,i)=>!(gm>>i&1));let O=[];for(let i=0;i<8;i++){let [x,y,z]=UG.map((a,k)=>i>>k&1?a.slice().reverse():a);
    O.push(bit(x[0],y[0])|bit(x[1],z[0])|bit(y[1],z[1]))
   }let a={s,T,gm,mirror,P,O};ca.set(s,a);return a
  }
  let O=olds.map(info),J=F.map(v=>info(v[0]));let pres=0n;for(let v of O)pres|=v.P;
  function joint(l){if(!l.length)return true;let k=0;for(let j=1;j<l.length;j++)if(l[j].length<l[k].length)k=j;
   let r=l.slice();r.splice(k,1);return l[k].some(x=>joint(r.map(a=>a.filter(y=>!(x&y)))))
  }
  function prospect(o,x){let c=0;for(let f of o){
   c+=f.gm===x.gm;if(pc(f.s&x.s)===1&&!(f.mirror&x.s))return false;
  }if(c>=2)return false;
  for(let i=0;i<o.length;i++){
   let a=o[i].s,m=a&x.s;
   if(pc(m)>2)return false;
   for(let j=0;j<i;j++){
    let b=o[j].s,w=m&b;if(pc(m)===1&&w===m&&(a&b)===w&&(b&x.s)===w)return false;
    if(pc(w)>=2)for(let l=0;l<j;l++)if(pc(w&o[l].s)>=2)return false;
   }
  }
  for(let t of x.T)if(o.reduce((s,y)=>s+(y.s>>t&1),0)>=3)return false;
  return true
  }
  if(Array.from({length:14},(_,t)=>O.reduce((c,x)=>c+(x.s>>t&1),0)).some(v=>v>3))continue;
  let L=O.map(x=>x.O.filter(y=>!(y&pres)));if(!joint(L))continue;
  let V=[];for(let i=0;i<n;i++){let x=J[i];if(x&&prospect(O,x)&&x.O.some(y=>!(y&pres))&&L.every(a=>a.some(z=>!(z&x.P))))V.push(i)}
  function walk(v,o,neg,poss,dep,gps){
   H[dep]++;
   if(dep>=2&&dep<target){
    let allowedMask=0;for(let k of v)allowedMask|=J[k].s;
    let unavailable=0;for(let t=0;t<14;t++)if(!(allowedMask>>t&1)){let d=3;for(let x of o)d-=x.s>>t&1;unavailable+=d}
    if(unavailable>2)return
   }if(dep===target){

    let key=[gi,ix,JSON.stringify(G),o.slice(olds.length).map(v=>v.s).join(':')].join('/');if(names.has(key))return;names.add(key);
    function choices(ds,marked){
     if(!ds.length){
      let W=Array(o.length);for(let [j,z]of marked){let e=[];for(let i=0;i<195;i++)if(z&(1n<<BigInt(i)))e.push([Math.floor(i/14),i%14]);if(e.length!==3)throw Error('private');W[j]=e}
      console.log(JSON.stringify([gi,ix,im,sol++,G,o.map(q=>q.s),W]));return
     }
     let k=0;for(let j=1;j<ds.length;j++)if(ds[j][1].length<ds[k][1].length)k=j;
     let [row,opts]=ds[k],a=ds.slice();a.splice(k,1);for(let z of opts)choices(a.map(([j,l])=>[j,l.filter(y=>!(y&z))]),marked.concat([[row,z]]))
    }
    choices(neg.map((l,i)=>[i,l]),[]);return
   }
   for(let j=0;j+target-dep<=v.length;j++){
    let i=v[j],x=J[i];if(gps.some(pm=>pm[i]<i))continue;if(!prospect(o,x))continue;
    let Q=poss|x.P,nn=neg.map(l=>l.filter(z=>!(z&x.P)));nn.push(x.O.filter(z=>!(z&Q)));if(nn.some(q=>!q.length))continue;
    let vv=v.slice(j+1).filter(k=>A[i][k]&&(pc(J[k].s&x.s)!==1||J[k].mirror&x.s));
    if(vv.length<target-1-dep)continue;if(dep>=3&&!joint(nn))continue;walk(vv,o.concat(x),nn,Q,dep+1,gps.filter(pm=>pm[i]===i));
   }
  }
  walk(V,O,L,pres,0,sym);
 }
}
require('readline').createInterface({input:process.stdin}).on('line',r=>{let b=JSON.parse(r);solve(b);console.error('CHART',b[0],b[1],b[5].length,H,sol)}).on('close',()=>(console.error('FINAL',sol,names.size,H),require('assert').equal(H[6],0),process.env.COMPLETE&&require('assert').deepStrictEqual(H,[2059,358929,5516503,1302388,498,0,0])))
