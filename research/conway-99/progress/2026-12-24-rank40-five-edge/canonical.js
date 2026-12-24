
const assert=require('assert');const cache=new Map, auto=new Map,seen=new Map;let tot=0;
function perms(a){if(a.length<2)return [a];let ans=[];for(let i=0;i<a.length;i++){let p=a.slice();let c=p.splice(i,1)[0];for(let h of perms(p))ans.push([c,...h])}return ans}
const pr7=perms([0,1,2,3,4,5]);
function canonical(B){
 let [gi,ix,ji,qi,M,S,L]=B,n=S.length;assert(n===6);let k=[gi,ix,JSON.stringify(M)].join('/');let cand=cache.get(k);
 if(!cand){let g=S.map((s,i)=>S.reduce((a,t,j)=>a|(i!==j&&(s&t)===8192?1<<j:0),0));let aps=auto.get(gi);if(!aps){aps=pr7.filter(p=>g.every((t,i)=>p.every((k,j)=>((t>>j&1)===(g[p[i]]>>k&1)))));auto.set(gi,aps)}
  const U=Array.from({length:14},(_,v)=>S.reduce((a,t,i)=>a|(t>>v&1)<<i,0));cand=[];let best=null;
  for(let pm of aps){const mask=U.map(t=>pm.reduce((s,p,i)=>s|((t>>i&1)<<p),0));
   const E=M.slice(0,6).map(([a,b])=>mask[a]<mask[b]?[a,b]:[b,a]); E.sort((x,y)=>mask[x[0]]-mask[y[0]]||mask[x[1]]-mask[y[1]]);
   const key=String.fromCharCode(mask[12],...E.flat().map(i=>mask[i]));if(best!==null&&key>best)continue;
   if(best===null||key<best){best=key;cand=[]}
   let groups=[];for(let e of E){let gg=groups[groups.length-1];if(!gg||mask[e[0]]!==mask[gg[0][0]]||mask[e[1]]!==mask[gg[0][1]])groups.push(gg=[]);gg.push(e)}
   const lut=new Int8Array(14);lut[12]=12;lut[13]=13;
   function pack(i,j){if(i===groups.length){cand.push([pm,Array.from(lut),key]);return}
    for(let ord of perms(groups[i])){function orient(l){if(l===ord.length){pack(i+1,j+2*l);return}
      let [a,b]=ord[l];for(let sw=0;sw<1+(mask[a]===mask[b]);sw++){lut[a]=j+2*l+sw;lut[b]=j+2*l+1-sw;orient(l+1)}
     }orient(0)}
   }pack(0,0)
  }cache.set(k,cand)
 }
 let best=null;for(let [pm,lut,pref]of cand){let X=[];for(let i=0;i<n;i++){
  let q=L[i].map(([a,b])=>Math.min(lut[a],lut[b])*14+Math.max(lut[a],lut[b])).sort((x,y)=>x-y);X[pm[i]]=String.fromCharCode(...q)
 }let key=pref+X.join('');if(best===null||key<best)best=key}return gi+'/'+best
}
require('readline').createInterface({input:process.stdin}).on('line',r=>{const b=JSON.parse(r),k=canonical(b);tot++;if(!seen.has(k)){seen.set(k,b.slice(0,4));console.log(r)}if(tot%10000===0)console.error('CANON',tot,seen.size)}).on('close',()=>{console.error('ORBIT',tot,seen.size,cache.size);assert.equal(tot,219872);assert.equal(seen.size,7018)})