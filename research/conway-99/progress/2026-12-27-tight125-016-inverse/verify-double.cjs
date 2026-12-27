#!/usr/bin/env node
'use strict';
// Uses one pinned earlier physical support census. No optimizer or external packages.
const fs=require('node:fs'), crypto=require('node:crypto'), Path=require('node:path'), assert=require('node:assert/strict');
const prior=process.argv[2]||Path.join(__dirname,'../2026-12-27-all-tight125-no-common-key-fano/verify.cjs');
const bytes=fs.readFileSync(prior), sha=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');assert.equal(sha,'36d9fc1fe4f2713bf93c458bb91b203c7ccee127');
const code=bytes.toString('utf8'),k=code.indexOf('function Ds(board)');assert(k>0);
const bs=new Function('require','console','process',code.slice(0,k)+';return base')(require,{log:()=>{}},{argv:[]});assert.equal(bs.length,371);
const pc=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return(((x+(x>>>4))&0xf0f0f0f)*0x1010101)>>>24},I=Array.from({length:25},(_,i)=>i),nm=(1<<25)-128,ls=m=>I.filter(i=>m>>i&1),nmasks=(A)=>A.map(r=>r.reduce((s,v,i)=>s+(v<<i),0));
function combos(m,k){if(k<0)return [];let out=[];function s(m,k,t){if(!k){out.push(t);return;}for(;m;m&=m-1)s(m&(m-1),k-1,t|(m&-m));}s(m,k,0);return out;}
const perms=xs=>xs.length?xs.flatMap((x,i)=>perms(xs.filter((_,j)=>j!=i)).map(p=>[x,...p])):[[]];
const C=[53,77,83,106,154,166,169,212],pr=perms([0,1,2,3]),R=new Set;
for(let a of [C,Array.from({length:8},(_,j)=>C.reduce((s,m,i)=>s+(m>>j&1)*(1<<i),0))])for(let w=0;w<8;w++){let s=Array.from({length:8},(_,i)=>i).filter(i=>!(a[w]>>i&1));for(let pp of pr)R.add(a.map(x=>pp.reduce((v,t,i)=>v+((x>>s[t]&1)<<i),0)).sort((a,b)=>a-b).join(','));}
function scan2(A){let E=nmasks(A),ban=I.map(i=>I.reduce((m,j)=>m+((j!==i&&pc(E[i]&E[j])>=2-(E[i]>>j&1))<<j),0));const feasible=m=>I.every(i=>!((m>>i&1)&&(ban[i]&m))&&pc(E[i]&m)<=2-(m>>i&1));let on=m=>ls(m).every(i=>!(m&E[i]));let re=[];for(let w=0;w<7;w++)for(let t of ls(E[w]&127)){let N=E[w]&nm,T=(E[t]&nm)&~N,H=nm^N^T,P=127^(1<<w|1<<t);if(pc(N)!==7)throw Error('bad n');if(pc(N&E[t])!==1)continue;if(pc(T)!==6||pc(H)!==5)throw Error('bad sizes');let tc=[0,0,0,0,0],left=[],PP=new Set;for(let z=0;z<4;z++)for(let p of combos(P,z))for(let nh=2;nh<=4;nh++)for(let h of combos(H|T,nh))for(let n of combos(N,z+2-nh)){let m=p|h|n;if(feasible(m)&&pc(E[t]&m)<=2&&pc(N&m)<=2)PP.add(m);}
const rel=(D,Pj,degree,fixed=-1)=>{let ret=[];for(let pm of (fixed===-1?Array.from({length:pc(Pj)+1},(_,i)=>combos(Pj,i)).flat():[fixed])){let nn=pc(pm)+2-degree;if(nn<0||nn>2)continue;for(let y of combos(D,degree))for(let n of combos(N,nn)){let m=pm|y|n;if(PP.has(m))ret.push(m);}}return ret;};const pcheck=(p,q,edge)=>pc(p&q)<=2-edge&&(!edge||!(p&q)||ls(p&q).every(i=>!(E[i]&(p|q))));
let WW=I.map(i=>2-(E[w]>>i&1)-pc(E[i]&N)-(E[t]>>i&1));
for(let ts of combos(T,3))for(let hs of combos(H,2)){let hf=ts|hs,hg=(T|H)^hf,fp=hf|1<<w,gp=hg|1<<w;if(!on(fp)||!on(gp))continue;
for(let pf of combos(P,3)){let pg=P^pf,fm=pf|1<<t,gm=pg|1<<t;if(!on(fm)||!on(gm))continue;tc[0]++;let lp=ls(pf),mp=ls(pg),ff=I.map(i=>pc(E[i]&fp)),gg=I.map(i=>pc(E[i]&gp)),hA=lp.map(i=>4-ff[i]),hB=mp.map(i=>4-gg[i]);
if(hA.some(q=>q<0||q>2)||hB.some(q=>q<0||q>1))continue;
let src=mp.reduce((v,j,k)=>v+(hB[k]<<j),0);
let ef=I.filter(i=>!((fp|fm)>>i&1)),eg=I.filter(i=>!((gp|gm)>>i&1));if(ef.some(i=>ff[i]>2)||eg.some(i=>gg[i]>2)||!on(ef.reduce((v,i)=>v+((ff[i]===2)<<i),0))||!on(eg.reduce((v,i)=>v+((gg[i]===2)<<i),0)))continue;tc[1]++;
let dx=rel(hg,pf,4),dy=rel(hg,pf,3),base=I.map(i=>ff[i]-pc(E[i]&fm)+4*((fp>>i&1)-(fm>>i&1)));
for(let ed of [1,2]){let zls=rel(hf,pg,4-ed,src).filter(z=>!eg.some(i=>gg[i]+(z>>i&1)>2)&&on(eg.reduce((s,i)=>s+((gg[i]+(z>>i&1)===2)<<i),0)));if(!zls.length)continue;let X=dy,Y=ed===2?dy:dx;if(!X.length||!Y.length)continue;
for(let x of X)for(let y of Y){if(ed===2&&x>=y)continue;if(!pcheck(x,y,0)||lp.some((i,k)=>(x>>i&1)+(y>>i&1)!==hA[k]))continue;if(ef.some(i=>ff[i]+(x>>i&1)+(y>>i&1)>2)||!on(ef.reduce((a,i)=>a+((ff[i]+(x>>i&1)+(y>>i&1)===2)<<i),0)))continue;
for(let z of zls){if(!pcheck(x,z,1)||!pcheck(y,z,ed===2?1:0))continue;let cou={};let ok=true;for(let m of [x,y,z])for(let i of ls(m))for(let j of ls(m))if(i<j){let h=i*25+j;cou[h]=(cou[h]||0)+1;if(cou[h]+pc(E[i]&E[j])>2-(E[i]>>j&1))ok=false;}if(!ok)continue;tc[2]++;
let f4=ls(fp).map(i=>lp.reduce((v,j,k)=>v+((E[i]>>j&1)<<k),0)+8*(z>>i&1));for(let [hh,Ez] of [[x,1],[y,ed===2?1:0]])f4.push(lp.reduce((v,j,k)=>v+((hh>>j&1)<<k),0)+8*Ez);
let g4=ls(gp).map(i=>mp.reduce((v,j,k)=>v+((E[i]>>j&1)<<k),0)+4*(x>>i&1)+8*(y>>i&1));g4.push(mp.reduce((v,j,k)=>v+((z>>j&1)<<k),0)+4+8*Number(ed===2));if(!R.has(f4.sort((a,b)=>a-b).join(','))||!R.has(g4.sort((a,b)=>a-b).join(',')))continue;tc[3]++;
let db=I.map((i)=>base[i]+(x>>i&1)+(y>>i&1)-(z>>i&1));if(I.some(i=>i!==w&&(db[i]<0||db[i]>WW[i])))continue;tc[4]++;left.push([w,t,hf,pf,x,y,z,ed]);}
}}}}re.push([w,t,tc,left]);}return re;}
function zeroRows(A){const E=nmasks(A),ban=I.map(i=>I.reduce((s,j)=>s+((i!==j&&pc(E[i]&E[j])>=2-(E[i]>>j&1))<<j),0)),rows=[];for(let p=0;p<128;p++)for(let v of combos(nm,pc(p)+2)){let m=p|v;if(I.every(i=>!((m>>i&1)&&(m&ban[i]))&&pc(m&E[i])<=2-(m>>i&1)))rows.push(m);}return {rows};}
function K2wing(A,rs){const[id,w,t,hf,pf,p,q,z,ed]=rs,E=nmasks(A),adj=(m,i)=>m>>i&1,G=E.map((m,i)=>m+((p>>i&1)<<25)+((q>>i&1)<<26)+((z>>i&1)<<27)).concat([p+(1<<27),q+(Number(ed===2)<<27),z+(1<<25)+(Number(ed===2)<<26)]),V=Array.from({length:28},(_,i)=>i),n6=G[w]&nm,Nw=G[w],hp=(nm^n6)^hf,pg=(127^(1<<w|1<<t))^pf, Fplus=(1<<w)|hf|(1<<25)|(1<<26),Fminus=(1<<t)|pf|(1<<27),Gplus=(1<<w)|hp|(1<<27),Gminus=(1<<t)|pg|(1<<25)|(1<<26);
let rem=V.map(i=>V.map(j=>i===j?14-pc(G[i]):2-(G[i]>>j&1)-pc(G[i]&G[j])));if(rem.some(a=>a.some(x=>x<0)))return ['old27',0];
let zeros=zeroRows(A).rows.filter(z=>z>>w&1),nb=V.map(i=>i===w?6:2-(G[w]>>i&1)-pc(Nw&G[i])), req=V.map(i=>i===w?3:pc(G[i]&Fplus)-pc(G[i]&Fminus)+4*((Fplus>>i&1)-(Fminus>>i&1))),reqB=V.map(i=>nb[i]-req[i]);if(req.concat(reqB).some(x=>x<0||x>3))return['target',0];
let non=V.map(i=>V.reduce((s,j)=>s+((i!==j&&rem[i][j]===0)<<j),0));function pos0(m){for(let i of V){if((m>>i&1)&&(non[i]&m)||pc(G[i]&m)>2-(m>>i&1))return false}return true}let all=[];
for(let z of zeros)for(let code=0;code<8;code++){let m=z+2**25*code;if(pos0(m))all.push(m);}
function lists(px,mx,py,my,r){const ez=V.filter(i=>!(1<<i&(py|my))&&pc(G[i]&py)===2),zero=r.reduce((s,k,i)=>s+((!k)<<i),0),always=r.reduce((s,k,i)=>s+((k===3)<<i),0);return all.filter(z=>!(z&zero)&&(z&always)===always&&pc(z&px)===4&&!pc(z&mx)&&pc(z&py)===pc(z&my)+1-pc(z&n6)&&pc(z&py)<=2&&!(pc(z&py)===2&&ez.some(i=>z>>i&1)));}
let L=lists(Fplus,Fminus,Gplus,Gminus,req),R=lists(Gplus,Gminus,Fplus,Fminus,reqB);if(!L.length||!R.length)return ['single',0,L.length,R.length];
function masks(ds,r,fp,fm){let bs=[],pp=ls(fp&((1<<25)-1)),ee=V.filter(i=>fp>>i&1),mm=V.filter(i=>fm>>i&1),core=ee.map(i=>mm.reduce((s,j,k)=>s+((G[i]>>j&1)<<k),0));
 function filter(m){for(let s of bs)if(pc(m&s)>2)return false;for(let i of V)if((m>>i&1)&&r[i]<=0)return false;return true;}
 let out=[],idx=ds.length;function go(i){if(bs.length===3){if(r.some(x=>x!==0))return;let real=ee.map((j,t)=>core[t]+32*bs.reduce((s,m,k)=>s+((m>>j&1)<<k),0)); if(!iso016(real))return;out.push(bs.slice());return;} let all=(ds.length-i);if(all<3-bs.length)return;
 for(let j=i;j<idx;j++){let m=ds[j];if(!filter(m))continue;
 // For every old pair spent by m, also count all earlier wing neighbors witnessing that pair.
 let fails=false;for(let v of V)if(m>>v&1)for(let u of V)if(u<v&&(m>>u&1)&&bs.reduce((s,b)=>s+((b>>u)&(b>>v)&1),0)>=rem[u][v])fails=true;if(fails)continue;
 for(let v of V)r[v]-=m>>v&1;bs.push(m);go(j+1);bs.pop();for(let v of V)r[v]+=m>>v&1;}}go(0);return out;}
let a=masks(L,req.slice(),Fplus,Fminus),b=masks(R,reqB.slice(),Gplus,Gminus);if(!a.length||!b.length)return ['side',0,L.length,R.length,a.length,b.length];
return ['residual',1,L.length,R.length,a.length,b.length];}
const FULL=new Set;for(let pp of perms([0,1,2,3,4,5,6,7])){let x=C.map(r=>pp.reduce((s,j,i)=>s+((r>>j&1)<<i),0)).sort((a,b)=>a-b).join(',');FULL.add(x);let t=C.map((_,j)=>C.reduce((s,r,i)=>s+((r>>j&1)<<i),0));FULL.add(t.map(r=>pp.reduce((s,j,i)=>s+((r>>j&1)<<i),0)).sort((a,b)=>a-b).join(','));}function iso016(m){return FULL.has(m.sort((a,b)=>a-b).join(','));}
let total=[0,0,0,0,0],roots=0,last=[],sums=[0,0,0,0];
for(let i=0;i<371;i++)for(let[w,t,stage,rows]of scan2(bs[i][4])){roots++;stage.forEach((v,j)=>total[j]+=v);for(let xs of rows)last.push([i,...xs]);}
assert.equal(roots,1322);assert.deepEqual(total,[636884,4405,106250,11252,184]);assert(last.every(r=>r[8]===2));for(let rs of last){let out=K2wing(bs[rs[0]][4],rs);assert.equal(out[0],'side');assert.equal(out[1],0);for(let i=0;i<4;i++)sums[i]+=out[2+i];}assert.deepEqual(sums,[1896,2456,0,496]);console.log('PASS: 371 real 125 supports; 1322 cap-present directed positive edges; stages',total.join(' -> '),'; wing counts',sums.join(' / '),'; no tightly paid double-opposition 016 pair.');