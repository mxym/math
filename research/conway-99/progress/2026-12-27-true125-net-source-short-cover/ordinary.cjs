function near(sumOdd){let pair=[],tt=[],mp=new Map;for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)pair.push([i,j]);let pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return (((x+x>>>0) && ((x+(x>>>4))&0xf0f0f0f)*0x1010101)>>>24)};for(let i=0;i<128;i++)if(pc(i)==3){mp.set(i,tt.length);tt.push(i)}let ed=tt.map(b=>pair.reduce((s,[i,j],k)=>s+((b>>i&b>>j&1)?2**k:0),0));let subs=[],N=0;function go(z,one,two,arr,id){if(arr.length==6){if(pc(one)==sumOdd){subs.push([arr.slice(),id,one]);N++}return}for(let j=z;j<=35-(6-arr.length);j++){if(two&ed[j])continue;arr.push(j);go(j+1,one^ed[j],two|(one&ed[j]),arr,id+2**j);arr.pop()}}go(0,0,0,[],0);let PP=[];function perm(ch,t){if(!ch.length){PP.push(tt.map(b=>mp.get(t.reduce((s,j,i)=>s+((b>>i&1)<<j),0))));return}for(let i=0;i<ch.length;i++)perm(ch.filter((_,j)=>j!=i),t.concat(ch[i]))}perm([0,1,2,3,4,5,6],[]);let seen=new Set,or=[];for(let [g,id,one] of subs){if(seen.has(id))continue;let n0=seen.size;for(let P of PP)seen.add(g.reduce((s,j)=>s+2**P[j],0));or.push([g.map(i=>tt[i]),one,seen.size-n0])}let matches=[];function mm(a,t){if(!a.length){matches.push(t);return}for(let j=1;j<a.length;j++)mm(a.filter((_,j0)=>j0&&j0!=j),t.concat([[a[0],a[j]]]))}mm([0,1,2,3,4,5],[]);return {N,or,pair,matches}}

const r=near(6),assert=require('node:assert/strict');
let stats={},out=[],tot=0,cc=[0,0,0,0,0,0],hist={},countsPaid={};
for(let [J,odd,sz]of r.or){let pairs=r.pair,pm=pairs.map(([i,j])=>(1<<i)|(1<<j));let ds=pm.map(b=>J.filter(m=>(m&b)==b).length),O=ds.map((d,i)=>d==1?i:-1).filter(i=>i>=0),Z=ds.map((d,i)=>!d?i:-1).filter(i=>i>=0);let od=Array(7).fill(0);for(let i of O)for(let v of pairs[i])od[v]++;
 let typ=od.slice().sort().join('');
 for(let i of O)for(let j of O)for(let k of O){if(!(i<j&&j<k))continue;let B=[i,j,k],d=Array(7).fill(0);for(let p of B)for(let q of pairs[p])d[q]++;
 if(!d.every((v,j)=>2*v==od[j]))continue;
 for(let mat of r.matches){
 let payer=0,elig=new Set;let ok=true;for(let [j,k]of mat){let cap=J[j]&J[k];if(cap&&cap&(cap-1)){ok=false;break}if(!cap)continue;
 for(let l of [j,k])for(let b of O)if((pm[b]&cap)&&(J[l]&pm[b])==pm[b])elig.add(b)}
 if(!ok)continue;let paid=B.filter(b=>elig.has(b)).length;
 cc[paid]++; if(paid!=3)continue;
 let ns=J.concat(Z.concat(B).map(q=>pm[q])),A=Array(25).fill(0);function eg(i,j){A[i]|=1<<j;A[j]|=1<<i}
 for(let i=0;i<18;i++)for(let v=0;v<7;v++)if(ns[i]>>v&1)eg(i+7,v);
 for(let [i,j]of mat)eg(7+i,7+j);
 const pc=x=>{let t=0;while(x){x&=x-1;t++}return t};for(let i=0;i<25;i++)for(let j=0;j<i;j++)if(pc(A[i]&A[j])>2-(A[i]>>j&1))ok=false;
 if(!ok){cc[4]++;continue}cc[5]++;hist[typ]=(hist[typ]||0)+1;out.push([J,mat,B,A]);
 }}}
console.log('base',r.N,r.or.length,'valid candidate payments and cap3',cc,'types',hist,'counts',out.length);

assert.equal(r.N,79240);assert.equal(r.or.length,31);assert.deepEqual(cc,[36,53,65,20,0,20]);assert.deepEqual(Object.values(hist).sort((x,y)=>x-y),[6,14]);
let PP=[];function perms(p,rem){if(!rem.length){PP.push(p);return}for(let i of rem)perms(p.concat(i),rem.filter(x=>x!=i))}
perms([],[0,1,2,3,4,5,6]);
let groups=new Map;
for(let [j,[T,mat,B,board]]of out.entries()){
 let best=null;for(let p of PP){
  const tr=m=>p.reduce((s,x,i)=>s+((m>>i&1)<<x),0);
  let key=mat.map(([k,l])=>[tr(T[k]),tr(T[l])].sort((a,b)=>a-b).join(',')).sort().join(';')+'|'+board.slice(13).map(m=>tr(m&127)).sort((a,b)=>a-b).join(',');
  if(best==null||key<best)best=key;
 }
 if(!groups.has(best))groups.set(best,[]);groups.get(best).push(j);
}
let bank=[0,0,0,0];for(let ord of groups.values()){
 let [T,M,B,A]=out[ord[0]],caps=M.map(([i,j])=>T[i]&T[j]);assert(caps.every(c=>c&&!(c&(c-1))));
 const pm=r.pair.map(([i,j])=>(1<<i)|(1<<j));
 const origins=B.map(b=>{let js=caps.map((c,j)=>((pm[b]&c)&&M[j].some(l=>(T[l]&pm[b])==pm[b]))?j:-1).filter(j=>j>=0);assert.equal(js.length,1);return js[0]});
 bank[new Set(origins).size]++;
}
assert.equal(groups.size,15);assert.deepEqual(bank,[0,0,4,11]);console.log('PASS: 15 classes; all three negative edges positively capped, separately 4/11 classes with two/three paying edges.');
for(let e=0;e<3;e++){
 const r=[[0,0,0,0,0,0,1,2,4],[0,0,0,0,0,0,2,3,5],[0,0,0,0,0,1,3,4,6]][e];
 for(let k=0;k<=8;k++)assert(2*k<=12+r[k]-e)
}
assert.equal(4*15029-12*4158,10220);
