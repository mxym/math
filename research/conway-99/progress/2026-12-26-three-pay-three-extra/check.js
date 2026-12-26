
const pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return ((x+(x>>>4)&0x0f0f0f0f)*0x01010101)>>>24}
const vs=x=>{let t=[];for(;x;x&=x-1)t.push(31-Math.clz32(x&-x));return t}, b=x=>1<<x, pair=(a,b)=>[a,b], sum=arr=>arr.reduce((x,y)=>x+y,0);
function fill(row,M,Z,collect=false){
 const [A,B,Q,bp,bm,c]=row, a=pc(A),e=c-3+a, aa=vs(A),bs=vs(B),freeP=vs(63&~(A|bp)), S=(1<<23)-1,Mmask=S^63;
 const on=vs(((1<<17)-1)&~(B|bm)),active=on.filter(j=>!(M[j]&A));
 const base=new Int32Array(30);function ed(g,i,j){g[i]|=b(j);g[j]|=b(i)} function del(g,i,j){g[i]^=b(j);g[j]^=b(i)}
 function put(g,i,j){if(g[i]&b(j))throw 0;if(pc(g[i]&g[j])>1)return false;
 for(let x=g[i];x;x&=x-1){let k=31-Math.clz32(x&-x);if(pc(g[k]&g[j])>=2-((g[j]>>>k)&1))return false}
 for(let x=g[j];x;x&=x-1){let k=31-Math.clz32(x&-x);if(pc(g[k]&g[i])>=2-((g[i]>>>k)&1))return false}ed(g,i,j);return true}
 function ok(g){for(let i=1;i<30;i++)for(let j=0;j<i;j++)if(pc(g[i]&g[j])>2-((g[i]>>>j)&1))return false;return true}
 for(let j=0;j<17;j++)for(let i of vs(M[j]))ed(base,i,6+j); ed(base,6,7);
 const output=new Set();let count=0,activePos;
 for(let ls of (a===3?[[1,2,3],[1,2,4]]:[[1,2]])){
 let pl=[],fv=new Int8Array(8),gv=new Int8Array(8),anc=new Int8Array(8);
 for(let x=1;x<=7;x++){
  if(ls.includes(x))fv[x]=aa[ls.indexOf(x)];else{fv[x]=23+pl.length;pl.push(x)}
  for(let i=0;i<a;i++)if(pc(x&ls[i])&1)anc[x]|=b(aa[i]);
 }
 function mapB(t,used){
  if(t<bs.length){let j=bs[t];for(let x=1;x<=7;x++)if(!(used&b(x))&&anc[x]===(M[j]&A)){gv[x]=6+j;if(mapB(t+1,used|b(x)))return true}return false}
  let fr=[];for(let x=1;x<=7;x++)if(!(used&b(x))){gv[x]=23+pl.length+fr.length;fr.push(x)}
  const target=vs(Q).map(j=>Z[j]);let extra=0;for(let j of freeP)if(!bs.some(n=>M[n]&b(j))&&!target.some(r=>r&b(j)))extra|=b(j);
  if(extra){if(pc(extra)!==1||e!==1||target.some(r=>r&~A))return false;target.push(extra)}
  let g=base.slice();for(let x=1;x<=7;x++)for(let y=1;y<=7;y++)if(pc(x&y)&1)ed(g,fv[x],gv[y]);
  if(!ok(g))return false;
  function am(i){
   if(i<active.length){let n=6+active[i];for(let x of pl){let p=fv[x];if(put(g,p,n)){if(am(i+1))return true;del(g,p,n)}}return false}
   let hp=new Int8Array(8);
   for(let x of pl){hp[x]=pc(g[fv[x]]&Mmask)-2;if(hp[x]<0||hp[x]>2)return false}
   if(sum(pl.map(x=>hp[x]))!==freeP.length)return false;
   function pm(u){
    if(u<freeP.length){let p=freeP[u];for(let x of pl)if(hp[x]&&put(g,p,fv[x])){hp[x]--;if(pm(u+1))return true;hp[x]++;del(g,p,fv[x])}return false}
    function mq(i,usedQ){
     if(i<target.length){let v=target[i],ext=v&~A,p=ext?vs(ext)[0]:0;
      for(let y of fr)if(!(usedQ&b(y))&&anc[y]===(v&A)&&(!ext||put(g,p,gv[y]))){if(mq(i+1,usedQ|b(y)))return true;if(ext)del(g,p,gv[y])}
      return false
     }
     for(let y of fr)if(pc(anc[y])>=2&&!(usedQ&b(y)))return false;
     let dd=fr.map(y=>2+pc(g[gv[y]]&63)),elig=on.filter(j=>!(j===0&&(B&2))&&!(j===1&&(B&1))).map(j=>6+j);
     if(sum(dd)!==elig.length)return false;
     function fin(v){
      if(v===elig.length){
       count++;
       if(!collect)return true;
       let pos=Array.from(g.slice(23,23+pl.length),t=>t&S).sort((a,b)=>a-b);
       let neg=Array.from(g.slice(23+pl.length),t=>t&S).sort((a,b)=>a-b);
       let vv=Array.from({length:7},(_,j)=>j+23).sort((j,k)=>(+(j>=23+pl.length))-(+(k>=23+pl.length)) || (g[j]&S)-(g[k]&S) || j-k);let em=0;
       for(let j=0;j<7;j++)for(let i=0;i<j;i++)if(g[vv[i]] & b(vv[j]))em+=b(j*(j-1)/2+i);
       output.add(pos.join('.')+'|'+neg.join('.')+';'+em);return false
      }
      let j=elig[v];
      for(let i=0;i<fr.length;i++)if(dd[i]&&put(g,j,gv[fr[i]])){dd[i]--;if(fin(v+1))return true;dd[i]++;del(g,j,gv[fr[i]])}return false
     }
     return fin(0)
    }
    return mq(0,0)
   }
   return pm(0)
  }
  return am(0)
 }
 if(mapB(0,0)&&!collect)return true
 }
 return collect?[...output]:false
}

function budget(M){let s=Array(23).fill(0);for(let n=0;n<17;n++)for(let p of vs(M[n])){s[p]|=b(n+6);s[n+6]|=b(p)}s[6]|=b(7);s[7]|=b(6);
 let cap=new Int8Array(23*23);for(let i=0;i<23;i++)for(let j=i+1;j<23;j++)cap[i*23+j]=2-((s[i]>>>j)&1)-pc(s[i]&s[j]);return cap}
function fingerprint(t){return t.split('|').map(s=>s.split('.').map(Number))}
let pairid=(i,j)=>b(j*(j-1)/2+i);

function overlapOK(M,base,rows,items){
 let k=items.length,hi=new Map(),low=new Map(),hiItems=[],nLo=[],cum=0;
 let idx=(i,j)=>j*(j-1)/2+i; // two bits per unsigned common count, six lanes per sign
 let hdr=[],pairs=[],target=[];
 for(let j=0;j<k;j++)for(let i=0;i<j;i++){
 let r=rows[i],s=rows[j],p=pc(r[0]&s[0]),n=pc(r[1]&s[1]);
 let blind=Math.max(pc(r[3]&s[0]),pc(s[3]&r[0]),pc(r[4]&s[1]),pc(s[4]&r[1]));
 let bw=pc(r[3]&s[3])+pc(r[4]&s[4]),un=n+pc(r[2]&s[2]);
 let valid=[];if(n===1&&p<=1&&un<=1&&blind<=1&&bw<=2)valid.push([1-p,1-n]);if(blind===0&&bw===0&&Math.max(p,un)<=2)valid.push([2-p,2-n]);
 if(!valid.length)return false;target.push(valid);pairs.push([i,j])
 }
 for(let i=0;i<k;i++)for(let n=0;n<2;n++)for(let w of items[i][n]){
  if(pc(w)>2){let T=hi.get(w);if(!T){T=[n,0];hi.set(w,T);for(let v of hiItems)if(pc(v&w)>=3)return false;hiItems.push(w)} if(n!==T[0]||(T[1]&b(i)))return false;T[1]|=b(i)}
  else{let L=low.get(w);if(!L){L=[new Int8Array(k),new Int8Array(k)];low.set(w,L);nLo.push(w)}L[n][i]++}
 }
 let maxP=target.map(c=>Math.max(...c.map(t=>t[0]))), maxN=target.map(c=>Math.max(...c.map(t=>t[1])));
 let partial=(p,n)=>{for(let t=0;t<target.length;t++)if(!target[t].some(([u,v])=>u>=p[t]&&v>=n[t]))return false;return true};
 let ys=base.slice(),p0=Array(target.length).fill(0),n0=[...p0];
 for(let w of hiItems){let [n,u]=hi.get(w);for(let t=0;t<pairs.length;t++){let[i,j]=pairs[t];if((u&b(i))&&(u&b(j)))(n?n0:p0)[t]++}
 let xx=vs(w);for(let i of xx)for(let j of xx)if(i<j&&--ys[i*23+j]<0)return false }
 if(!partial(p0,n0))return false;
 let poss=[];for(let w of nLo){let[i,j]=vs(w),a=low.get(w),cap=ys[i*23+j];
 let sites=vs(((1<<k)-1)).filter(z=>a[0][z]+a[1][z]);if(sites.some(i=>a[0][i]+a[1][i]>cap))return false;
 if(sites.length<=1)continue; let configs=new Set();
 for(let s0=0;s0<=cap;s0++){
  let L0=s0==2?[1,2]:s0==1?[1]:[],L1=cap-s0==2?[1,2]:cap-s0==1?[b(s0)]:[];
  let pr=Array(k).fill(0),nr=Array(k).fill(0);
  function ff(t){
   if(t===sites.length){let state=0;for(let m=0;m<pairs.length;m++){let[i,j]=pairs[m];state+=pc(pr[i]&pr[j])<<2*m;state+=pc(nr[i]&nr[j])<<(12+2*m)}configs.add(state);return}
   let i=sites[t];let op=(c,ns)=>c===0?[0]:(c===2&&ns.length===2?[3]:(c===1?ns:[]));
   for(let p of op(a[0][i],L0))for(let n of op(a[1][i],L1)){pr[i]=p;nr[i]=n;ff(t+1)}
  }ff(0)
 }
 if(!configs.size)return false;poss.push([...configs])
 }
 // Values of 2-bits per lane never exceed two until testing next addition: do not add with carries.
 let state0=0;for(let t=0;t<pairs.length;t++){state0|=p0[t]<<(2*t);state0|=n0[t]<<(12+2*t)}
 let states=new Set([state0]);
 for(let cfgs of poss){let ns=new Set();for(let st of states)for(let add of cfgs){
  let v=0,good=true;for(let t=0;t<target.length;t++){let p=((st>>>2*t)&3)+((add>>>2*t)&3),n=((st>>>(12+2*t))&3)+((add>>>(12+2*t))&3);if(!target[t].some(([u,w])=>u>=p&&w>=n)){good=false;break}v|=p<<(2*t);v|=n<<(12+2*t)}if(good)ns.add(v)
 }if(!ns.size)return false;states=ns}
 for(let st of states){let ok=true;for(let t=0;t<target.length;t++){let p=st>>>(2*t)&3,n=st>>>(12+2*t)&3;if(!target[t].some(([u,v])=>u===p&&v===n)){ok=false;break}}if(ok)return true}return false
}

function all_edges(M,base,rs,items,edgeOptions){
 const k=rs.length, nSlots=7*k,I=Array.from({length:k},(_,i)=>i),tm=[];
 const masks=items.map(x=>x.flat()),v=Array(nSlots).fill(-1),groups=new Map(),lane=(i,j)=>j*(j-1)/2+i;
 let known=Array.from({length:k},()=>Array.from({length:k},()=>null));
 for(let j=0;j<k;j++)for(let i=0;i<j;i++){
   let r=rs[i],s=rs[j],p=pc(r[0]&s[0]),n=pc(r[1]&s[1]),bb=pc(r[2]&s[2])+n;
   let bl=Math.max(pc(r[3]&s[0]),pc(s[3]&r[0]),pc(r[4]&s[1]),pc(s[4]&r[1])),bw=pc(r[3]&s[3])+pc(r[4]&s[4]);
   let allowed=[];if(n==1&&p<=1&&bb<=1&&bl<=1&&bw<=2)allowed.push(1);if(!bl&&!bw&&Math.max(p,bb)<=2)allowed.push(2);
   known[i][j]=[p,n,allowed]
 }
 for(let i=0;i<k;i++)for(let j=0;j<7;j++){let m=masks[i][j];if(!groups.has(m))groups.set(m,[]);groups.get(m).push([i,j,j>=items[i][0].length?1:0])}
 let num=23,low=[],uniqMasks=new Map();
 for(let [m,vv] of groups)if(pc(m)>2){for(let[i,j,sign]of vv)v[7*i+j]=num;uniqMasks.set(num,m);num++}else low.push([m,vv]);
 let caps=base.slice();for(let m of uniqMasks.values()){let a=vs(m);for(let i of a)for(let j of a)if(i<j)caps[i*23+j]--}
 function assign(h){
  if(h<low.length){
   let [m,vv]=low[h],ab=vs(m),capacity=caps[23*ab[0]+ab[1]];
   if(capacity<1)return false;let start=num,used=[],signs=[],slots=[];
   function step(t){
    if(t==vv.length){num=start+slots.length;for(let u=0;u<slots.length;u++)uniqMasks.set(start+u,m);let ans=assign(h+1);for(let u=0;u<slots.length;u++)uniqMasks.delete(start+u);num=start;return ans}
    let [i,j,s]=vv[t];
    for(let u=0;u<slots.length;u++)if(signs[u]===s&&!(used[u]&b(i))){
     used[u]|=b(i);v[7*i+j]=slots[u];if(step(t+1))return true;used[u]^=b(i)}
    if(slots.length<capacity){let id=start+slots.length;slots.push(id);signs.push(s);used.push(b(i));v[7*i+j]=id;
     if(step(t+1))return true;slots.pop();signs.pop();used.pop()}
    return false
   }return step(0)
  }
  for(let j=0;j<k;j++)for(let i=0;i<j;i++){let [p,n,allow]=known[i][j];for(let a=0;a<7;a++)for(let d=0;d<7;d++)if(v[7*i+a]===v[7*j+d]){if(a<items[i][0].length)p++;else n++}if(p!==n||!allow.includes(p))return false}
  // Start with the 23 known marked vertices and all mandatory incidences to the new points.
  let g=Array.from({length:num},()=>new Uint8Array(num)),literal=new Map();
  let edge=(i,j)=>{g[i][j]=g[j][i]=1};for(let j=0;j<17;j++)for(let i of vs(M[j]))edge(i,6+j);edge(6,7);
  for(let [u,m] of uniqMasks)for(let i of vs(m))edge(i,u);
  const valid=()=>{for(let i=0;i<num;i++)for(let j=0;j<i;j++){let c=0;for(let x=0;x<num;x++)if(g[i][x]&&g[j][x]&&++c>2-g[i][j])return false}return true};
  if(!valid())return false;

 function stationTest(){
  let sets=Array.from({length:k},()=>[[],[]]),owner=Array.from({length:num},()=>[]),mul=Array.from({length:k},()=>Array(k).fill(0));
  for(let i=0;i<k;i++){
   sets[i][0]=vs(rs[i][0]);sets[i][1]=vs(rs[i][1]).map(j=>j+6);
   for(let j=0;j<7;j++)sets[i][+(j>=items[i][0].length)].push(v[7*i+j]);
   for(let t=0;t<2;t++)for(let p of sets[i][t])owner[p].push([i,t])
  }
  for(let i=0;i<k;i++)for(let j=0;j<i;j++){let a=new Set(sets[i][0]);mul[j][i]=mul[i][j]=sets[j][0].reduce((s,p)=>s+Number(a.has(p)),0)}
  const possible=(x,y)=>{if(x<23||y<23||x==y||g[x][y]||literal.has(Math.max(x,y)*num+Math.min(x,y)))return false;
   const Sx=g[x],Sy=g[y];let z=0;for(let j=0;j<num;j++)if(Sx[j]&&Sy[j]&&++z>1)return false;
   for(let j=0;j<num;j++)if(Sx[j]||Sy[j]){let common=0;
    if(Sx[j]){for(let p=0;p<num;p++)if(g[j][p]&&Sy[p]&&++common>=2-g[j][y])return false}
    if(Sy[j]){common=0;for(let p=0;p<num;p++)if(g[j][p]&&Sx[p]&&++common>=2-g[j][x])return false}
   }return true
  };

  let blocks=[];
  for(let i=0;i<k;i++)for(let j=0;j<k;j++)if(i!==j){
   let co=sets[i].map((shore,t)=>shore.filter(v=>sets[j][t].includes(v)));
   if(!co[0].every(p=>co[1].every(n=>g[p][n])))return false;
   let priv=sets[i].map((shore,t)=>shore.filter(v=>!co[t].includes(v))),opts=[];
   if(mul[i][j]===2){opts=[[-1,-1]]}else{
    let choices=priv.map((shore,t)=>shore.filter(x=>{
     if(x<23){let blind=x<6?rs[j][3]&b(x):rs[j][4]&b(x-6);if(!blind)return false}
     return sets[j].every(s=>s.every(y=>!g[x][y]))
    }));
    for(let p of choices[0])for(let n of choices[1])if(!g[p][n])opts.push([p,n]);
   }
   if(!opts.length)return false;blocks.push([i,j,priv,opts]);
  }
  blocks.sort((a,b)=>a[3].length-b[3].length);
  let forces=Array.from({length:num},()=>Array(k).fill(0));
  for(let m=0;m<23;m++)for(let j=0;j<k;j++)if(!owner[m].some(([i,t])=>i===j))
    forces[m][j]=(m<6?rs[j][3]&b(m):rs[j][4]&b(m-6))?-1:1;
  function fix(t){
   if(t===blocks.length)return evaluate();
   let[i,j,priv,opts]=blocks[t];for(let[p,n]of opts){let changed=[],ok=true;
    for(let x of priv.flat()){let f=x===p||x===n?-1:1;if(forces[x][j]&&forces[x][j]!==f){ok=false;break}if(!forces[x][j]){forces[x][j]=f;changed.push(x)}}
    if(ok&&fix(t+1))return true;for(let x of changed)forces[x][j]=0
   }return false
  }
  function evaluate(){
  function choices(x){
   let cnt=sets.map(row=>row.map(sh=>sh.reduce((s,p)=>s+g[x][p],0))), held=Array(k).fill(0);
   for(let [i,t]of owner[x])held[i]=1;
   let ch=null;
   for(let j=0;j<k;j++)if(!held[j]){
    let d=cnt[j];if(d[0]>1||d[1]>1)return [];if(forces[x][j]===-1){if(d[0]||d[1])return [];continue}
    if(forces[x][j]||d[0]||d[1])for(let s=0;s<2;s++)if(!d[s]){
     let li=sets[j][s].filter(y=>possible(x,y) && owner[y].every(([a,t])=>held[a]||(forces[x][a]!==-1&&!cnt[a][t])) && owner[x].every(([a,t])=>forces[y][a]!==-1));
     if(!li.length)return [];if(ch===null||li.length<ch.length)ch=li
    }
   }return ch
  }
  function isolated(x){let ch=choices(x);if(ch===null)return true;for(let y of ch){g[x][y]=g[y][x]=1;let ok=isolated(x);g[x][y]=g[y][x]=0;if(ok)return true}return false}
  for(let x=23;x<num;x++)if(!isolated(x))return false;
  function global(){
    let best=null,bx=-1;for(let x=23;x<num;x++){let ch=choices(x);if(ch!==null){if(!ch.length)return false;if(best===null||ch.length<best.length){best=ch;bx=x}}}
    if(best===null)return true;
    for(let y of best){g[bx][y]=g[y][bx]=1;let ok=global();g[bx][y]=g[y][bx]=0;if(ok)return true}
    return false
  }
  return global()
  }
  return fix(0)
 }
  function solve(i){
   if(i==k)return stationTest();
   for(let E of edgeOptions[i]){
    let ok=true,touch=[];for(let j=1;ok&&j<7;j++)for(let l=0;ok&&l<j;l++){let a=v[7*i+l],d=v[7*i+j],val=(E>>lane(l,j))&1,key=Math.max(a,d)*num+Math.min(a,d);
      if(literal.has(key)){if(literal.get(key)!=val)ok=false}else{literal.set(key,val);touch.push([a,d,key]);if(val)edge(a,d)}
    }
    if(ok&&valid()&&solve(i+1))return true;
    for(let[a,d,key]of touch){literal.delete(key);g[a][d]=g[d][a]=0}
   }
   return false
  }return solve(0)
 }
 return assign(0)
}
function wholeFull(M,Z,rows,tuple,cache,cap){
 let get=i=>{if(!cache.has(i)){let ob=new Map();for(let w of fill(rows[i],M,Z,true)){let [m,e]=w.split(';');if(!ob.has(m))ob.set(m,new Set());ob.get(m).add(Number(e))}
    cache.set(i,[...ob.entries()].map(([m,e])=>[fingerprint(m),e]))}return cache.get(i)};
 let ids=tuple.map(i=>[i,get(i)]).sort((a,b)=>a[1].length-b[1].length);
 const rr=ids.map(t=>rows[t[0]]),u=[],ee=[];
 function rec(i){
  if(i===ids.length)return all_edges(M,cap,rr,u,ee);
  for(let [f,e] of ids[i][1]){u.push(f);ee.push(e);if((i===0||overlapOK(M,cap,rr,u))&&rec(i+1))return true;u.pop();ee.pop()}return false
 }return rec(0)
}

const pairCache=new Map();
function wholeArc(M,Z,rows,tuple,cache,cap){
 let get=i=>{if(!cache.has(i)){let ob=new Map();for(let w of fill(rows[i],M,Z,true)){let [m,e]=w.split(';');if(!ob.has(m))ob.set(m,new Set());ob.get(m).add(Number(e))}
    cache.set(i,[...ob.entries()].map(([m,e])=>{let x=fingerprint(m);return[x,e,x.flat(),x[0].length]}))}return cache.get(i)};
 let ids=tuple.slice().sort((a,b)=>a-b),pool=ids.map(get),rr=ids.map(i=>rows[i]),K=ids.length;
 function fast(x,y,r,s){
  let p=pc(r[0]&s[0]),n=pc(r[1]&s[1]),pm=0,nm=0,px=0,nx=0;
  for(let i=0;i<7;i++){let a=x[2][i];for(let j=0;j<7;j++){let b0=y[2][j],o=pc(a&b0);
   if(o>=3&&(a!==b0||((i<x[3])!==(j<y[3]))))return false;
   if(a===b0&&((i<x[3])===(j<y[3]))){if(i<x[3]){if(o>=3)pm++;px++}else{if(o>=3)nm++;nx++}}
  }}
  return [1,2].some(k=>p+pm<=k&&p+px>=k&&n+nm<=k&&n+nx>=k)
 }
 let pairlist=[];for(let i=0;i<K;i++)for(let j=i+1;j<K;j++)pairlist.push([i,j]);
 let cans=pool.map(a=>a.map((x,i)=>i)),ad=Array.from({length:4},()=>Array(4).fill(null));
 function getadj(i,j){
  let key=ids[i]+','+ids[j], adj=pairCache.get(key);
  if(!adj){let li=pool[i].map(()=>new Set()),lj=pool[j].map(()=>new Set()),a=rr[i],b=rr[j];
   for(let u=0;u<li.length;u++)for(let v=0;v<lj.length;v++){
    let x=pool[i][u],y=pool[j][v];if(fast(x,y,a,b)&&overlapOK(M,cap,[a,b],[x[0],y[0]])){li[u].add(v);lj[v].add(u)}
   }adj=[li,lj];pairCache.set(key,adj)
  }ad[i][j]=adj[0];ad[j][i]=adj[1]
 }
 pairlist.sort((a,b)=>pool[a[0]].length*pool[a[1]].length-pool[b[0]].length*pool[b[1]].length);
 for(let [i,j]of pairlist){getadj(i,j);let q=new Set(cans[j]);cans[i]=cans[i].filter(u=>{for(let v of ad[i][j][u])if(q.has(v))return true;return false});
  if(!cans[i].length)return false;let p=new Set(cans[i]);cans[j]=cans[j].filter(v=>{for(let u of ad[j][i][v])if(p.has(u))return true;return false});if(!cans[j].length)return false}
 let leaves=0;function dfs(rem,inds,who,ff,ed){if(!rem.length){leaves++;return all_edges(M,cap,who.map(j=>rr[j]),ff,ed)}
  rem=rem.slice().sort((a,b)=>a[1].length-b[1].length);let [j,li]=rem[0];
  for(let u of li){let ns=[];for(let[h,r]of rem.slice(1)){let q=r.filter(v=>ad[j][h][u].has(v));if(!q.length)break;ns.push([h,q])}
   if(ns.length!==rem.length-1)continue;let a=pool[j][u];who.push(j);ff.push(a[0]);ed.push(a[1]);inds.push(u);
   if((who.length<=2||overlapOK(M,cap,who.map(j=>rr[j]),ff))&&dfs(ns,inds,who,ff,ed))return true;
   who.pop();ff.pop();ed.pop();inds.pop()
  }return false
 }return dfs(cans.map((r,i)=>[i,r]),[],[],[],[])
}

function looseJoin(M,Z,rows,tuple,cache,cap){
 function get(i){if(!cache.has(i)){let uni=new Set(fill(rows[i],M,Z,true).map(w=>w.split(';')[0]));cache.set(i,[...uni].map(fingerprint))}return cache.get(i)}
 let dom=tuple.map(i=>[i,get(i)]).sort((a,b)=>a[1].length-b[1].length),rr=dom.map(t=>rows[t[0]]),selected=[];
 function rec(i){if(i===dom.length)return true;for(let opt of dom[i][1]){selected.push(opt);
  if((i===0||overlapOK(M,cap,rr,selected))&&rec(i+1))return true;selected.pop()}return false}return rec(0)
}


let [mode,ix,M,Z,rs,ts]=JSON.parse(require('node:fs').readFileSync(0,'utf-8'));
if(mode==='keep'){console.log(JSON.stringify(rs.flatMap((r,i)=>fill(r,M,Z,false)?[i]:[])))}
else{if(mode!=='join')throw Error('mode');let cap=budget(M),cache=new Map();
for(let t of ts)if(wholeArc(M,Z,rs,t,cache,cap))throw Error('low cost survivor '+JSON.stringify(t));console.log(JSON.stringify(ts.length))}
