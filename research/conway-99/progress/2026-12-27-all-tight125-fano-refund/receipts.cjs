'use strict';
const fs=require('node:fs'),p=require('node:path'),zz=require('node:zlib'),assert=require('node:assert/strict');
const book=n=>JSON.parse(zz.gunzipSync(Buffer.from(fs.readFileSync(p.join(__dirname,n+'.b64'),'utf8').replace(/\s+/g,''),'base64')));
const nine=book('nine'),dark=book('dark'),trees=book('trees'),cache=new WeakMap;
const bits=(m,n)=>Array.from({length:n},(_,i)=>i).filter(i=>((m>>>i)&1)),pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24;};
const count=b=>{let r=0;while(b){r++;b&=b-1n;}return r;},bit=(x,i)=>Number(x>>BigInt(i)&1n),sum=(a)=>a.reduce((s,x)=>s+x,0);
const dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];assert(Number.isSafeInteger(s));return s;};
function dens(pr,target){const A=Array(target.length).fill(0),used=new Set;for(const [i,c]of pr){assert(Number.isSafeInteger(i)&&i>=0&&i<target.length&&!used.has(i));used.add(i);assert(Number.isSafeInteger(c)&&Math.abs(c)<=1e10);A[i]=c;}
 assert(sum(A.map(Math.abs))*99<Number.MAX_SAFE_INTEGER);return A;}
function indices(r,z,h){let ix=[0],ii=bits(z,32);for(const a of ii)ix.push(1+a);
 for(let i=0;i<ii.length;i++)for(let j=0;j<i;j++)ix.push(r.pi[ii[j]][ii[i]]);if(!h)for(let i of ii)if(r.bl[i]>=0)ix.push(r.bl[i]);return ix;}
function rooted(entry,old){let [id,t,d,a,w,v,b,nb]=entry;d<<=7;const F=(a|d|((((1<<(7-t))-1)<<25))|(((1<<t)-1)<<(32-t)))>>>0,G=(~(F|w))>>>0;
 let R=nb.map((x,i)=>nb.map((y,j)=>i==j?14-pc(x):2-(x>>>j&1)-pc(x&y))),f0=R.map((rr,i)=>rr.reduce((s,k,j)=>s|((j!=i&&k==0?1:0)<<j),0));assert(R.every(r=>r.every(x=>x>=0)));
 let tar=[67,...R.map((rr,i)=>rr[i])],pi=Array.from({length:32},()=>Array(32).fill(-1));for(let i=0;i<32;i++)for(let j=i+1;j<32;j++){pi[i][j]=tar.length;tar.push(R[i][j]);}
 let bl=Array(32).fill(-1);for(let i of bits(G,32)){bl[i]=tar.length;tar.push(3-pc(nb[i]&w));}
 let Z=[];for(let low of old){let P=pc(low&a),M=pc(low&d);for(let h of [0,1]){if(P>h||M>h||!h&&!!(low&w)||h&&(pc(low&w)>3||pc(low&G)>9))continue;
 let I=P==h?[0]:Array.from({length:7-t},(_,j)=>1<<(25+j)),J=M==h?[0]:Array.from({length:t},(_,j)=>1<<(32-t+j));for(let i of I)for(let j of J){let z=(low|i|j)>>>0;if(nb.some((ne,k)=>pc(ne&z)>2-(z>>>k&1)||(z>>>k&1)&&!!(z&f0[k])))continue;Z.push(z);}}}
 return {tar,pi,bl,F,G,w,Z,nb};}
function strict32(r,p){let [s,n,expected,pr]=p;assert.equal(s,'strict');let C=dens(pr,r.tar);assert.equal(dot(C,r.tar),expected);assert(expected<0&&n===r.Z.length);let md=Infinity;
 for(const z of r.Z){let v=0;for(const i of indices(r,z,!!(r.F&z)))v+=C[i];md=Math.min(md,v);}assert(md>=0);}
function big(g){return {nb:g.nb.map(BigInt),F:BigInt(g.F),W:BigInt(g.w),tar:g.tar,rows:g.Z.map(z=>[BigInt(z),indices(g,z,!!(z&g.F))])};}
function pin(g,masked){const {nb,F,W,tar,rows}=g,n=nb.length,u=BigInt(masked),nb2=nb.map((v,i)=>v|(BigInt(bit(u,i))<<BigInt(n))).concat(u),uH=!!(u&F),W2=W|(uH?0n:1n<<BigInt(n)),G=((1n<<BigInt(n))-1n)^(F|W),G2=((1n<<BigInt(n+1))-1n)^(F|W2);
 const ent=rows.find(r=>r[0]===u);assert(ent);let tar2=tar.slice();for(const i of ent[1])tar2[i]--;
 let start=tar2.length;tar2.push(14-count(u));for(let i=0;i<n;i++)tar2.push(2-bit(u,i)-count(u&nb[i]));if(uH)tar2.push(3-count(u&W));assert(tar2.every(x=>x>=0));
 let f0=nb2.map((v,i)=>nb2.reduce((s,k,j)=>s|(i!=j&&count(v&k)==2-bit(v,j)?1n<<BigInt(j):0n),0n));let out=[];
 for(const [x,idx]of rows)for(let e of [0,1]){const z=x|(BigInt(e)<<BigInt(n)),see=!!(z&F);if((!see&&!!(z&W2))||(see&&(count(z&W2)>3||count(z&G2)>9)))continue;
 if(nb2.some((v,i)=>count(v&z)>2-bit(z,i)||bit(z,i)&&!!(z&f0[i])))continue;
 let y=idx.slice();if(e){y.push(start);for(let i=0;i<n;i++)if(bit(x,i))y.push(start+1+i);if(uH&&!see)y.push(start+n+1);}
 out.push([z,y]);}
 return {nb:nb2,F,W:W2,tar:tar2,rows:out};}
function verifyTree(g,tree){let[k,branches]=tree;assert(Number.isSafeInteger(k)&&g.tar[k]===1);let cand=g.rows.filter(x=>x[1].includes(k)).map(x=>x[0].toString()).sort(),listed=branches.map(r=>String(r[0])).sort();assert.deepEqual(cand,listed);
 for(const[z,mode,data]of branches){let h=pin(g,z);if(mode==='R'){verifyTree(h,data);continue;}assert.equal(mode,'L');const C=dens(data,h.tar);assert(dot(C,h.tar)<0);for(const row of h.rows)assert(sum(row[1].map(i=>C[i]))>=0);}}
exports.nineIDs=()=>Object.keys(nine).map(Number);exports.check=(kind,i,row,A,zeroRows)=>{let old=cache.get(A);if(!old){old=zeroRows(A).rows;cache.set(A,old);}let r=rooted(row,old);if(kind==='nine')return strict32(r,nine[i]);assert(kind==='dark');if(trees[i])return verifyTree(big(r),trees[i]);const [n,beta,v]=dark[i];return strict32(r,['strict',n,beta,v.flatMap((c,j)=>c?[[j,c]]:[])]);};
