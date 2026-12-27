'use strict';
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const dir=__dirname, manifest=JSON.parse(fs.readFileSync(path.join(dir,'SHA256.json'),'utf8'));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function check(b,len,digest){assert.equal(b.length,len);assert.equal(sha(b),digest)}
for(const {n,len,sha:digest,parts} of manifest.slice(0,3)){
  const chunks=parts.map(([size,hash],i)=>{const b=fs.readFileSync(path.join(dir,n+'-'+i+'.part'));check(b,size,hash);return b});
  const out=Buffer.concat(chunks);check(out,len,digest);
  fs.writeFileSync(path.join(dir,n+(n==='representatives'?'.json':'.b64')),out);
}
const trees=fs.readFileSync(path.join(dir,'trees.b64'));check(trees,...manifest[3]);
console.log('PASS: all parts and reconstructed SHA-256 digests match');
