"use strict";
// Unquotiented exact codegree search on nine named paid indices and the single unaided pair 9.
function wt(v){let n=0;for(;v;v&=v-1)n++;return n;}
function cases(r,s,X,Y){
 const W=new Uint32Array(20), core=new Int8Array(9), deg=Array.from({length:9},(_,i)=>4+(i===r)-((X>>i)&1));
 function edge(u,v){W[u]|=1<<v;W[v]|=1<<u}
 function del(u,v){W[u]^=1<<v;W[v]^=1<<u}
 edge(r,9);edge(10+s,19);
 for(let i=0;i<9;i++){if(X>>i&1)edge(i,19);if(Y>>i&1)edge(9,10+i);}
 let alive=Array(10).fill(0);
 function clean(u,v){
    if(wt(W[u]&W[v])>1)return false;
    for(let z=W[u];z;z&=z-1){let j=31-Math.clz32(z&-z);if(j!==v && wt(W[v]&W[j])>2-((W[v]>>j)&1))return false;}
    for(let z=W[v];z;z&=z-1){let j=31-Math.clz32(z&-z);if(j!==u && wt(W[u]&W[j])>2-((W[u]>>j)&1))return false;}
    return true
 }
 function rec(i){
    alive[i]++;
    if(i===9)return;
    const need=deg[i]-core[i];
    function choose(j,h){
       if(h===0){for(let k=i+1;k<9;k++)if(core[k]>deg[k]||core[k]+7-i<deg[k])return;rec(i+1);return;}
       if(9-j<h)return;
       for(let k=j;k<=9-h;k++)if(core[k]<deg[k]){
           edge(i,10+k);edge(k,10+i);core[i]++;core[k]++;
           if(clean(i,10+k) && clean(k,10+i))choose(k+1,h-1);
           core[i]--;core[k]--;del(i,10+k);del(k,10+i);
       }
    }
    choose(i+1,need)
 }
 rec(0);return alive
}
for(const args of [[4,5,31,47],[4,4,31,31],[0,0,496,496]]){
 let c=cases(...args);console.log(args,c);if(c[9]!==0)throw Error("survivor")
}