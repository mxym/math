
const pc=n=>{n-=n>>>1&0x55555555;n=(n&0x33333333)+(n>>>2&0x33333333);return ((n+(n>>>4)&0x0f0f0f0f)*0x01010101)>>>24}
const H=Array(7).fill(0);let sol=0;let first=[];
function solve(B){
 const [gi,ix,olds,F,diag,M]=B;
 const n=F.length,A=Array.from({length:n},()=>new Uint8Array(n));
 for(let i=0;i<n;i++)for(let j=0;j<i;j++){
  let [s,w,c,h]=F[i],[t,W,C,H]=F[j],k=pc(s&t);if(k>2)continue;
  let z=w.reduce((a,x,l)=>a+x*C[l],0)+h.reduce((a,x,l)=>a+x*H[l]*diag[l],0);
  if(z%7===1<<k)A[i][j]=A[j][i]=1;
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
  for(let t of x.T)if(o.reduce((s,y)=>s+(y.s>>t&1),0)>=5)return false;
  return true
  }
  let L=O.map(x=>x.O.filter(y=>!(y&pres)));if(!joint(L))continue;
  let V=[];for(let i=0;i<n;i++){let x=J[i];if(x&&prospect(O,x)&&x.O.some(y=>!(y&pres))&&L.every(a=>a.some(z=>!(z&x.P))))V.push(i)}
  function walk(v,o,neg,poss,dep){
   H[dep]++;if(dep===5){
    if(joint(neg)){sol++;if(first.length<4){let rec=[gi,ix,im,o.map(q=>q.s),G];first.push(rec);console.log('WITNESS',JSON.stringify(rec))}}return
   }
   for(let j=0;j+5-dep<=v.length;j++){
    let i=v[j],x=J[i];if(!prospect(o,x))continue;
    let Q=poss|x.P,nn=neg.map(l=>l.filter(z=>!(z&x.P)));nn.push(x.O.filter(z=>!(z&Q)));if(nn.some(q=>!q.length))continue;
    let vv=v.slice(j+1).filter(k=>A[i][k]&&(pc(J[k].s&x.s)!==1||J[k].mirror&x.s));
    if(vv.length<4-dep)continue;if(dep>=3&&!joint(nn))continue;walk(vv,o.concat(x),nn,Q,dep+1);
    if(false)return
   }
  }
  walk(V,O,L,pres,0);
  if(sol&&process.env.FIRST)return
 }
}
require('readline').createInterface({input:process.stdin}).on('line',r=>{if(sol&&process.env.FIRST)return;let b=JSON.parse(r);solve(b);console.log('CHART',b[0],b[1],b[5].length,H,sol)}).on('close',()=>(console.log('FINAL',sol,H),require('assert').deepStrictEqual(H,[3907,629068,910207,99578,40,0,0]),require('assert').strictEqual(sol,0)))
