#!/usr/bin/env node
'use strict';
// Uses one pinned earlier physical support census. No optimizer or external packages.
const fs=require('node:fs'), crypto=require('node:crypto'), Path=require('node:path'), assert=require('node:assert/strict');
const prior=process.argv[2]||Path.join(__dirname,'../2026-12-27-all-tight125-no-common-key-fano/verify.cjs');
const bytes=fs.readFileSync(prior), sha=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');assert.equal(sha,'36d9fc1fe4f2713bf93c458bb91b203c7ccee127');
const code=bytes.toString('utf8'),k=code.indexOf('function Ds(board)');assert(k>0);
const bs=new Function('require','console','process',code.slice(0,k)+';return base')(require,{log:()=>{}},{argv:[]});assert.equal(bs.length,371);
const pc=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return(((x+(x>>>4))&0xf0f0f0f)*0x1010101)>>>24},I=Array.from({length:25},(_,i)=>i),nm=(1<<25)-128,ls=m=>I.filter(i=>m>>i&1),nmasks=(A)=>A.map(r=>r.reduce((s,v,i)=>s+(v<<i),0));
function combos(m,k){let out=[];function s(m,k,t){if(!k){out.push(t);return;}for(;m;m&=m-1)s(m&(m-1),k-1,t|(m&-m));}s(m,k,0);return out;}
const perms=xs=>xs.length?xs.flatMap((x,i)=>perms(xs.filter((_,j)=>j!=i)).map(p=>[x,...p])):[[]];
const C=[53,77,83,106,154,166,169,212],pr=perms([0,1,2,3]),R=new Set;
for(let a of [C,Array.from({length:8},(_,j)=>C.reduce((s,m,i)=>s+(m>>j&1)*(1<<i),0))])for(let w=0;w<8;w++){let s=Array.from({length:8},(_,i)=>i).filter(i=>!(a[w]>>i&1));for(let pp of pr)R.add(a.map(x=>pp.reduce((v,t,i)=>v+((x>>s[t]&1)<<i),0)).sort((a,b)=>a-b).join(','));}
function scan(A){let edges=nmasks(A),forb=edges.map((e,i)=>I.reduce((s,j)=>s+((j!=i&&pc(e&edges[j])>=2-(e>>j&1))<<j),0));
function ok(m){for(let i of I)if(((m>>i&1)&&((forb[i]&m)||pc(edges[i]&m)>1))||(!(m>>i&1)&&pc(edges[i]&m)>2))return false;return true}
function cb(n,o){if(pc(n&o)>1)return false;let q=n&o;for(let a of ls(q))for(let b of ls(q))if(a<b&&pc(edges[a]&edges[b])+2>2-(edges[a]>>b&1))return false;return true}
let re=[];
for(let w=0;w<7;w++){if(edges[w]&127)continue;let N6=edges[w],H=nm^N6,ots=127^(1<<w),ys=[];if(pc(H)!==12)throw new Error('bad wing');let cuts=[0,0,0,0,0],pay=0;
let outP=[];for(let h of combos(H,3))for(let n of [0,1,2])for(let sn of combos(N6,n))for(let po of combos(ots,1+n)){let m=h|sn|po;if(ok(m))outP.push(m);}
const tc=(ha,pf,pg,ps)=>{let ans=[],fl=ls(pf),hp=(1<<w)|ha,hl=ls(hp),other=I.filter(i=>!((hp|pf)>>i&1)),fixed=0;let means=fl.map(i=>pc(edges[i]&hp));if(means.some(x=>x<3||x>4))return ans;for(let j=0;j<3;j++)if(means[j]===3)fixed|=1<<fl[j];let h0=other.map(i=>pc(edges[i]&hp)),hi=other.filter((i,j)=>h0[j]===2);if(h0.some(x=>x>2)||hi.some(i=>hi.some(j=>A[i][j])))return ans;
for(let p of ps){if((p&ha)||(p&127)!==fixed)continue;let high=other.filter((i,j)=>h0[j]+(p>>i&1)>=2);if(hi.some(i=>p>>i&1)||high.some(i=>high.some(j=>A[i][j])))continue;let rows=hl.map(i=>fl.reduce((s,j,k)=>s+((edges[i]>>j&1)<<k),0)),extra=fl.reduce((s,j,k)=>s+((p>>j&1)<<k),0);ans.push([p,rows,extra]);}return ans;};
let bi=s=>ls(s).every(i=>!(edges[i]&s));let NN=I.map(i=>2-(edges[w]>>i&1)-pc(edges[i]&N6));for(let ha of combos(H,6)){let hb=H^ha;if(ha>hb||!bi(ha)||!bi(hb))continue;for(let pf of combos(ots,3)){let pg=ots^pf;if(!bi(pf)||!bi(pg))continue;cuts[0]++;let fp=1<<w|ha,ff=tc(ha,pf,pg,outP),gg=tc(hb,pg,pf,outP);if(!ff.length||!gg.length)continue;cuts[1]++;
let base=I.map(i=>pc(edges[i]&fp)-pc(edges[i]&pf)+4*((fp>>i&1)-(pf>>i&1)));
for(let [p,rr,a] of ff)for(let [q,ss,b] of gg){if(p===q||!cb(p,q))continue;let fa=ls((1<<w)|ha).map((i,k)=>rr[k]+8*(q>>i&1)).concat(a+8),ga=ls((1<<w)|hb).map((i,k)=>ss[k]+8*(p>>i&1)).concat(b+8);if(!R.has(fa.sort((a,b)=>a-b).join(','))||!R.has(ga.sort((a,b)=>a-b).join(',')))continue;cuts[2]++;let u=I.map((i)=>base[i]+(p>>i&1)-(q>>i&1));if(I.some(i=>i!==w&&(u[i]<0||u[i]>NN[i])))continue;cuts[3]++;let bad=[];
for(let [hf,nf,positive] of [[ha,pf,p],[hb,pg,q]]){let pos=(1<<w)|hf,ext=I.filter(i=>!((pos|nf)>>i&1)),height=i=>pc(edges[i]&pos)+(positive>>i&1);if(ext.some(i=>height(i)>2))bad.push('height>2');let hi=ext.filter(i=>height(i)===2);for(let i of hi)for(let j of hi)if(i<j&&A[i][j])bad.push([i,j]);}
ys.push([w,ha,pf,p,q,bad]);if(bad.length)continue;cuts[4]++;pay++;}
}}
re.push([w,pay,cuts,ys]);}return re;}
function zeroRows(A){const E=nmasks(A),ban=I.map(i=>I.reduce((s,j)=>s+((i!==j&&pc(E[i]&E[j])>=2-(E[i]>>j&1))<<j),0)),rows=[];for(let p=0;p<128;p++)for(let v of combos(nm,pc(p)+2)){let m=p|v;if(I.every(i=>!((m>>i&1)&&(m&ban[i]))&&pc(m&E[i])<=2-(m>>i&1)))rows.push(m);}return {rows};}
function payWing(A,rs,motion=1){
const [id,w,ha,pf,p,q]=rs,E=nmasks(A),G=E.map((m,i)=>m+((p>>i&1)<<25)+((q>>i&1)<<26)).concat([p+(motion<<26),q+(motion<<25)]),V=Array.from({length:27},(_,i)=>i),Z=(1<<27)-1,n6=G[w],hb=(nm^n6)^ha,pg=(127^1<<w)^pf,Fplus= (1<<w)|ha|1<<25,Fminus=pf|1<<26, Gplus=(1<<w)|hb|1<<26,Gminus=pg|1<<25;
let rem=V.map(i=>V.map(j=>i===j?14-pc(G[i]):2-(G[i]>>j&1)-pc(G[i]&G[j])));if(rem.some(a=>a.some(x=>x<0)))return ['old27',0];
let zeros=zeroRows(A).rows.filter(z=>z>>w&1),nb=V.map(i=>i===w?8:2-(G[w]>>i&1)-pc(n6&G[i])), req=V.map(i=>i===w?4:pc(G[i]&Fplus)-pc(G[i]&Fminus)+4*((Fplus>>i&1)-(Fminus>>i&1))),reqB=V.map(i=>nb[i]-req[i]);if(req.concat(reqB).some(x=>x<0||x>4))return['target',0];
let non=V.map(i=>V.reduce((s,j)=>s+((i!==j&&rem[i][j]===0)<<j),0));function pos0(m){for(let i of V){if((m>>i&1)&&(non[i]&m)||pc(G[i]&m)>2-(m>>i&1))return false}return true}let all=[];
for(let z of zeros)for(let code=0;code<4;code++){let m=z+2**25*code;if(pos0(m))all.push(m);}
function lists(px,mx,py,my,r){const ez=V.filter(i=>!(1<<i&(py|my))&&pc(G[i]&py)===2),zero=r.reduce((s,k,i)=>s+((!k)<<i),0),always=r.reduce((s,k,i)=>s+((k===4)<<i),0);return all.filter(z=>!(z&zero)&&(z&always)===always&&pc(z&px)===4&&!pc(z&mx)&&pc(z&py)===pc(z&my)+1-pc(z&n6)&&pc(z&py)<=2&&!(pc(z&py)===2&&ez.some(i=>z>>i&1)));}
let L=lists(Fplus,Fminus,Gplus,Gminus,req),R=lists(Gplus,Gminus,Fplus,Fminus,reqB);if(!L.length||!R.length)return ['single',0,L.length,R.length];
function masks(ds,r,fp,fm){let bs=[],pp=ls(fp&((1<<25)-1)),ee=V.filter(i=>fp>>i&1),mm=V.filter(i=>fm>>i&1),core=ee.map(i=>mm.reduce((s,j,k)=>s+((G[i]>>j&1)<<k),0));
 function filter(m){for(let s of bs)if(pc(m&s)>2)return false;for(let i of V)if((m>>i&1)&&r[i]<=0)return false;return true;}
 let out=[],idx=ds.length;function go(i){if(bs.length===4){if(r.some(x=>x!==0))return;let real=ee.map((j,t)=>core[t]+16*bs.reduce((s,m,k)=>s+((m>>j&1)<<k),0)); if(!iso016(real))return;out.push(bs.slice());return;} let all=(ds.length-i);if(all<4-bs.length)return;
 for(let j=i;j<idx;j++){let m=ds[j];if(!filter(m))continue;
 // For every old pair spent by m, also count all earlier wing neighbors witnessing that pair.
 let fails=false;for(let v of V)if(m>>v&1)for(let u of V)if(u<v&&(m>>u&1)&&bs.reduce((s,b)=>s+((b>>u)&(b>>v)&1),0)>=rem[u][v])fails=true;if(fails)continue;
 for(let v of V)r[v]-=m>>v&1;bs.push(m);go(j+1);bs.pop();for(let v of V)r[v]+=m>>v&1;}}go(0);return out;}
let a=masks(L,req.slice(),Fplus,Fminus),b=masks(R,reqB.slice(),Gplus,Gminus);if(!a.length||!b.length)return ['side',0,L.length,R.length,a.length,b.length];
return ['residual',1,L.length,R.length,a.length,b.length];}
const FULL=new Set;for(let pp of perms([0,1,2,3,4,5,6,7])){let x=C.map(r=>pp.reduce((s,j,i)=>s+((r>>j&1)<<i),0)).sort((a,b)=>a-b).join(',');FULL.add(x);let t=C.map((_,j)=>C.reduce((s,r,i)=>s+((r>>j&1)<<i),0));FULL.add(t.map(r=>pp.reduce((s,j,i)=>s+((r>>j&1)<<i),0)).sort((a,b)=>a-b).join(','));}function iso016(m){return FULL.has(m.sort((a,b)=>a-b).join(','));}
let tot=[0,0,0,0,0],rr=[],nr=0;for(let id=0;id<371;id++)for(let [w,pay,c,bs0] of scan(bs[id][4])){nr++;for(let i=0;i<5;i++)tot[i]+=c[i];for(let row of bs0)if(!row[5].length)rr.push([id,...row.slice(0,5)]);}assert.equal(nr,1275);assert.deepEqual(tot,[4011840,347,923,51,51]);assert.equal(rr.length,51);let sums=[0,0,0,0];for(let rs of rr){let st=payWing(bs[rs[0]][4],rs);assert.equal(st[0],'side');assert.equal(st[1],0);for(let i=0;i<4;i++)sums[i]+=st[i+2];}assert.deepEqual(sums,[2495,2470,0,7]);console.log('PASS: 371 boards, 1275 roots;',tot.join(' / '),'; wing word counts f/g',sums.slice(0,2).join('/'),'; side completions f/g',sums.slice(2).join('/'),'; no joint adjacent invoice.');
