'use strict';
// Re-run ALL rooted orbits without any modular rank restriction; permits the same optional residue 0, 1 or 2.
const fs=require('node:fs'),path=require('node:path'),name=path.join(__dirname,'verify.cjs');
let s=fs.readFileSync(name,'utf8'),cut='const mod=glift(G,newbits,V16,F);if(mod.no)return false;';
if(s.split(cut).length!==2||s.split('glift(').length!==3)throw Error('unexpected modular cut');
s=s.replace(cut,'const mod={check:()=>true,fit:()=>true};');new Function('require','process','console',s)(require,process,console);
