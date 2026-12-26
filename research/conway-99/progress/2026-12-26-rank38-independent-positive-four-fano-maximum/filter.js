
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
       output.add(pos.join('.')+'|'+neg.join('.'));return false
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

const data=JSON.parse(require('node:fs').readFileSync(0,'utf8'));
const [M,Z,rows]=data;const ans=[];
for(let i=0;i<rows.length;i++)if(fill(rows[i],M,Z))ans.push(i);
process.stdout.write(JSON.stringify(ans));
