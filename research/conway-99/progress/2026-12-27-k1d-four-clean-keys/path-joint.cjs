'use strict';
// Strengthen the local floor by the already existing pointwise path surplus.
// Orbits with h=0 are handled by verify.cjs. Here every terminal union has all 18 negative positive-neighbor masks.
const fs=require('node:fs'),path=require('node:path'),nm=path.join(__dirname,'verify.cjs');let s=fs.readFileSync(nm,'utf8');
function sub(a,b){if(s.split(a).length!==2)throw Error('unexpected source '+a);s=s.replace(a,b)}
sub('val=Math.min(val,bb);return','let h=h0+hm-hh,d=2*h+(h===1&&anum<=1?1:h===2&&anum===1?2:0);if(h)val=Math.min(val,bb-d);return');
sub("a++}return a}\nif(minKeys()", "a++}let h=ns.filter(n=>pc(n)===4).length,anum=PS.reduce((v,i)=>v+pc(G[i]&P),0)/2,d=2*h+(h===1&&anum<=1?1:h===2&&anum===1?2:0);return h?a-d:999}\nif(minKeys()");
new Function('require','process','console',s)(require,process,console);
