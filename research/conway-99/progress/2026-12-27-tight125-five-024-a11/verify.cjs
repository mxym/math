#!/usr/bin/env node
'use strict';
// Regenerate the 371 tight boards and the complete signed 27-site interfaces.
// Pinned prior enumerators supply the old-board census, original Schur tests and canonicalization.
const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto'),assert=require('node:assert/strict');
const root=process.argv[2]||path.resolve(__dirname,'..');
const get=(f,w)=>{const b=fs.readFileSync(path.join(root,f));const h=crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');assert.equal(h,w);return b.toString('utf8')};
const s=get('2026-12-27-all-tight125-no-common-key-fano/verify.cjs','36d9fc1fe4f2713bf93c458bb91b203c7ccee127');
const bs=new Function('require','console','process',s.slice(0,s.indexOf('function Ds(board)'))+';return base')(require,{log:()=>{}},{argv:[]});assert.equal(bs.length,371);
function makeSchur(A){
 function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){let v=a%b;a=b;b=v}return a}
 return [0,1].map(h=>{let n=25-h,ix=Array.from({length:n},(_,i)=>i),C=ix.map((i)=>ix.map(j=>BigInt(h?(44*(i==j)+11*A[i][j]-2):(27*(i==j)-9*A[i][j]+1))).concat(ix.map(j=>BigInt(+(i==j)))));let prev=1n;
 for(let k=0;k<n;k++){let d=C[k][k];if(d<=0n)throw Error('basis not positive definite');for(let i=0;i<n;i++)if(i!=k){let b=C[i][k];for(let j=0;j<2*n;j++)if(j!=k){let q=d*C[i][j]-b*C[k][j];if(q%prev)throw Error('nonexact adjugate');C[i][j]=q/prev}C[i][k]=0n}prev=d}
 let num=C.map(v=>v.slice(n)),f=num.flat().reduce(gcd,prev),den=prev/f,Q=num.map(r=>r.map(t=>t/f));if(den>2n**51n||Q.flat().some(t=>t>2n**47n||t< -(2n**47n)))throw Error('unsafe Schur numerator');
 return [ix,String(den),Q.map(r=>r.map(String))]})
}
function zeroRows(A){let n=A.length, masks=A.map(r=>r.reduce((t,x,j)=>t+x*2**j,0)),pc=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24},rem=A.map((r,i)=>r.map((a,j)=>2-a-pc(masks[i]&masks[j]))),forbid=A.map((r,i)=>r.reduce((s,a,j)=>s+(((j!=i)&&!rem[i][j])?2**j:0),0)),N=[...Array(10)].map(()=>[]);for(let m=0;m<1<<18;m++){let k=pc(m);if(k<=9)N[k].push(m<<7)}let rows=[];for(let U=0;U<128;U++){let k=pc(U);for(let V of N[k+2]){let mask=U|V,ok=true;for(let i=0;i<n;i++){if(((mask>>i)&1)&&((mask&forbid[i])||pc(mask&masks[i])>1)||!((mask>>i)&1)&&pc(mask&masks[i])>2){ok=false;break}}if(ok)rows.push(mask)}}return {rows,rem}}
function fiveHead(board,opt={}){const [tt,q1,q2,MAT,A]=board,n18=(1<<18)-1,ps=Array.from({length:7},(_,i)=>i),neg=Array.from({length:18},(_,i)=>i),pairs=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)pairs.push([i,j]);const pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24};
 const countDom={cuts:0,slack:0,first:0,second:0,heads:0},dig={};const nMask=neg.map(i=>neg.reduce((s,j)=>s+(A[i+7][j+7]<<j),0)),pMask=neg.map(i=>ps.reduce((s,j)=>s+(A[i+7][j]<<j),0)),pn=ps.map(i=>neg.reduce((s,j)=>s+(A[i][7+j]<<j),0)),posNE=ps.map(i=>ps.reduce((s,j)=>s+(A[i][j]<<j),0)),a=posNE.reduce((s,v)=>s+pc(v),0)/2;
 function sub(m,k){let rr=[];function go(z,k,w){if(!k){rr.push(w);return;}while(z){let b=z&-z;z^=b;go(z,k-1,w|b)}}go(m,k,0);return rr;}
 for(const key of [q1,q2]){let[P,Q]=pairs[key],qpos=1<<P|1<<Q,gates=pn[P]&pn[Q];if(pc(gates)!=2)throw Error('non-square');let sm=sub(n18^gates,6).map(m=>m|gates);
 for(let am of sub(127^qpos,2)){let K=127^am,aa=ps.filter(i=>am>>i&1),KK=ps.filter(i=>K>>i&1),KT=KK.filter(i=>!(qpos>>i&1));if(KK.some(i=>posNE[i]&K))continue;if(posNE[aa[0]]&am)throw Error('tight edge on private pair');let c=neg.map(i=>pc(pMask[i]&K)),w0=0,w1=0,w3=0;for(let i of neg){if(!c[i])w0|=1<<i;if(c[i]===1)w1|=1<<i;if(c[i]===3)w3|=1<<i;}for(let M of sm){let D=n18^M;countDom.cuts++;
 let slack=pc(D&(w0|w3))+3*pc(M&w0)+pc(M&w1);if(slack>4-a)continue;if(opt.cut&&!opt.cut(am,D))continue;countDom.slack++;
 let lD=0,lM=0;for(let i of neg)if(nMask[i]>(1<<i)){if((D>>i&1)&&(nMask[i]&D))lD++;if((M>>i&1)&&(nMask[i]&M))lM++;}if(lD>1)continue;
 let mlist=neg.filter(i=>M>>i&1),dgM=mlist.map(i=>Number(!!(nMask[i]&M))),aD=aa.map(i=>pc(pn[i]&D)),kD=KK.map(i=>pc(pn[i]&D)),mA=mlist.map(i=>pc(pMask[i]&am)),mD=mlist.map(i=>pc(nMask[i]&D));
 const triH=h=>(h-1)*(h-2)/2;for(let e=lD;e<=1;e++){if(opt.e!==undefined&&opt.e!==e)continue;
 for(let eE=0;eE<=e;eE++)for(let pAt of e>eE?[0,1]:[-1]){let xA=aD.map((v,i)=>4+Number(i===pAt)-v);if(xA.some(v=>v<0||v>2))continue;
 for(let ar of [0,1<<P,1<<Q,qpos]){let anew=pc(ar);if(opt.aNew!==undefined&&anew!==opt.aNew)continue;if(slack>4-a-anew)continue;let hK=KK.map((v,i)=>kD[i]+(ar>>v&1)),charge=hK.reduce((s,v)=>s+triH(v),0);if(charge>15-5*e)continue;
 const nDirty=3+anew+lM-eE;if(nDirty<2*lM||nDirty>8)continue;let ngate=mlist.map(i=>(gates>>i)&1),ops=mlist.map((v,j)=>[0,1].filter(z=>z>=dgM[j]&&mA[j]+z-dgM[j]-mD[j]>=0&&mA[j]+z-dgM[j]-mD[j]<=2&&!(anew&&ngate[j]&&z)));if(ops.some(rr=>!rr.length))continue;countDom.first++;
 function go(j,cnt,mh,dc,dirty,zt){if(dc>15-5*e)return;if(j===8){if(cnt!==nDirty||pc(dirty&gates)===2)return;let T=hK.reduce((s,x)=>s+x,0)-mh;if(T!==8+lD+eE)throw Error('cross sum mismatch '+[T,8+lD+eE]);countDom.second++;let id=[e,lD,eE,a,anew].join(',');dig[id]=(dig[id]||0)+1;
 if(opt.fire)opt.fire({key,P,Q,gates,K,am,D,M,e,lD,lM,eE,pAt,ar,aa,KK,mlist,hK,dirty,aD,xA,zh:zt.slice(),charge:dc});return;}for(let z of ops[j]){if(cnt+z>nDirty||cnt+z+(7-j)<nDirty)continue;let h=mA[j]+z-dgM[j];zt.push(h);go(j+1,cnt+z,mh+h,dc+triH(h),dirty|(z<<mlist[j]),zt);zt.pop();}}go(0,0,0,charge,0,[]);}
 }} }}}
 return [countDom,dig];}function mkPairs24(A){const pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24},nb=A.map(r=>r.reduce((s,x,i)=>s+(x<<i),0)),R=nb.map((x,i)=>nb.map((y,j)=>i===j?14-pc(x):2-(x>>j&1)-pc(x&y))),Z=new Set(zeroRows(A).rows),cache=new Map;
 function pairs(q,n,fn){let {KK,ar,aa,xA,mlist,zh,D}=q,V=0,W=0;function ad(i,k){if(k===1)V|=1<<i;else if(k===2)W|=1<<i;else if(k!==0)throw Error('not bit sum '+k)}
 for(let i of KK)ad(i,ar>>i&1);for(let j=0;j<2;j++)ad(aa[j],xA[j]);for(let j=0;j<8;j++){let i=mlist[j]+7;ad(i,zh[j]-pc((nb[i]>>7)&D));}if(n>=0)ad(n,1);if(pc(W)>2)return;
 // If both fresh positives see the same two old sites, their entire common-neighbor quota is known. All named pair quotas include both fresh sites.
 let k=V+W*33554432,ans=cache.get(k);if(ans===undefined){ans=[];let st=W?Array.from({length:25},(_,i)=>i).filter(i=>(W>>i)&1):[];if(st.length===2&&R[st[0]][st[1]]<2){cache.set(k,ans);return;}
 for(let w=V;;w=(w-1)&V){let x=W|w,y=W|(V^w);if(x<=y&&Z.has(x)&&Z.has(y)){if(!pc(x&y)||pc(x&y)<=2)ans.push([x,y]);}if(!w)break;}cache.set(k,ans);}
 for(let [x,y] of ans)fn(q,n,x,y);}
 return pairs;}function reader24(board,e,aNew,call){const A=board[4],sch=makeSchur(A)[0],den=Number(sch[1]),T=sch[2].map(r=>r.map(Number)),cache=new Map,as=Array.from({length:7},(_,i)=>i),ns=Array.from({length:18},(_,i)=>i),mk=mkPairs24(A);if(Math.max(...T.flat().map(Math.abs))*144*63>=2**52||den*24>=2**52)throw Error('need bigint');
function cut(am,D){let code=am+128*D,r=cache.get(code);if(r!==undefined)return r;let F=as.filter(i=>(am>>i)&1).concat(ns.filter(i=>(D>>i)&1).map(i=>i+7)),q=0;for(let i=0;i<F.length;i++){q+=T[F[i]][F[i]];for(let j=0;j<i;j++)q+=2*T[F[i]][F[j]]*((i<2)===(j<2)?1:-1);}r=63*q<=24*den;cache.set(code,r);return r;}
let n=0,z=0;const out={};fiveHead(board,{e,cut,aNew,fire:q=>{if(q.hK.some(x=>x>4)||q.zh.some(x=>x>4))return;let opts=q.e>q.lD?ns.filter(i=>(q.D>>i)&1).map(i=>i+7):[-1];
 for(let ix of opts)mk(q,ix,(qq,k,x,y)=>{n++;call(q,ix,x,y);});}});return n;};
function interface24(A,q,ix,x,y){const pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24;},nodes=q.KK.concat(q.mlist.map(i=>i+7),q.aa,[25,26]),r=q.KK.map(i=>[q.P,q.Q].includes(i)?0:1).concat(q.mlist.map(i=>q.gates>>i&1?2:3),[4,4,5,5]),nbs=A.map(row=>row.reduce((s,v,j)=>s+(v<<j),0)).concat([x,y]),K=q.KK.length,M=q.mlist.length,A0=q.aa[0],A1=q.aa[1],DD=q.D<<7;let a=[],b=[],adj=[];
for(let j=0;j<17;j++){let i=nodes[j],dD=pc(nbs[i]&DD),dA=pc(nbs[i]&q.am),h=j<K?q.hK[j]:j<K+M?q.zh[j-K]:j<15?+(q.pAt===q.aa.indexOf(i)):+(dD>0),dE=j<13?h-dA:j<15?h:4+dD-dA;
 if(dD<0||dE<0||dD>=8||dE>=8||h<0||h>5)throw Error([j,h,dD,dE]);let k=r[j],kk=k===4?5:k===5?4:k;a.push(((k*6+h)*8+dD)*8+dE);b.push(((kk*6+h)*8+dE)*8+dD);
 let m=0;for(let l=0;l<17;l++){let v=nodes[l];let edge=i<25?v<25?A[i][v]:nbs[v]>>i&1:v<25?nbs[i]>>v&1:0;if(edge)m|=1<<l;}adj.push(m);}
function code(C){// Two small equitable-colour refinements; never exclude based on a hash collision.
 let old=[...C],sig=[];for(let step=0;step<2;step++){sig=old.map((v,i)=>{let t=[];for(let j=0;j<17;j++)if(adj[i]>>j&1)t.push(old[j]);t.sort((a,b)=>a-b);let u=2166136261;for(let z of [v,7,t.length,...t])u=Math.imul(u^z,16777619)>>>0;return u;});old=sig;}
 let u=2166136261,v=2136438901;for(const w of [C.slice().sort((a,b)=>a-b),sig.sort((a,b)=>a-b)].flat()){u=Math.imul(u^w,16777619)>>>0;v=Math.imul(v+(w^u),1597334677)>>>0;}return u.toString(36)+'.'+v.toString(36);}
return [code(a),code(b)];}
function slate24(A,q,ix,x,y){const pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24;},nodes=q.KK.concat(q.mlist.map(i=>i+7),q.aa,[25,26]),r=q.KK.map(i=>[q.P,q.Q].includes(i)?0:1).concat(q.mlist.map(i=>q.gates>>i&1?2:3),[4,4,5,5]),nbs=A.map(row=>row.reduce((s,v,j)=>s+(v<<j),0)).concat([x,y]),K=q.KK.length,M=q.mlist.length,A0=q.aa[0],A1=q.aa[1],DD=q.D<<7;let a=[],b=[],adj=[];
for(let j=0;j<17;j++){let i=nodes[j],dD=pc(nbs[i]&DD),dA=pc(nbs[i]&q.am),h=j<K?q.hK[j]:j<K+M?q.zh[j-K]:j<15?+(q.pAt===q.aa.indexOf(i)):+(dD>0),dE=j<13?h-dA:j<15?h:4+dD-dA;
 if(dD<0||dE<0||dD>=8||dE>=8||h<0||h>5)throw Error([j,h,dD,dE]);let k=r[j],kk=k===4?5:k===5?4:k;a.push(((k*6+h)*8+dD)*8+dE);b.push(((kk*6+h)*8+dE)*8+dD);
 let m=0;for(let l=0;l<17;l++){let v=nodes[l];let edge=i<25?v<25?A[i][v]:nbs[v]>>i&1:v<25?nbs[i]>>v&1:0;if(edge)m|=1<<l;}adj.push(m);}
const width=q.e,lD=q.lD,lE=q.eE,dNodes=Array.from({length:18},(_,i)=>i).filter(i=>(q.D>>i)&1).map(i=>i+7),dMasks=nodes.map(i=>dNodes.reduce((s,j,k)=>s+((nbs[i]>>j&1)<<k),0)),dw=dNodes.map(i=>dNodes.reduce((s,j,k)=>s+((nbs[i]>>j&1)<<k),0));
return {a,b,adj,nodes,dNodes,dMasks,dw,lD,lE,e:width};}
function match24(s,t,cb){
 if(s.e!==t.e||s.lD!==t.lE||s.lE!==t.lD)return 0;
 const ps=s.a.map((v,j)=>t.b.map((w,k)=>v===w?k:-1).filter(v=>v>=0));if(ps.some(v=>!v.length))return 0;
 const seq=Array.from({length:17},(_,i)=>i).sort((i,j)=>ps[i].length-ps[j].length),map=Array(17).fill(-1),pc=x=>{x-=x>>>1&0x55555555;x=(x&0x33333333)+(x>>>2&0x33333333);return((x+(x>>>4)&0xf0f0f0f)*0x1010101)>>>24};
 let n=0;function dfs(pos,used){if(pos===17){n++;cb(map);return;}let i=seq[pos];for(let k of ps[i]){if(used>>k&1)continue;let yes=true;for(let h=0;h<pos;h++){let j=seq[h],l=map[j],z=s.adj[i]>>j&1;if((t.adj[k]>>l&1)!==z||pc(s.adj[i]&s.adj[j])+pc(s.dMasks[i]&s.dMasks[j])+pc(t.dMasks[k]&t.dMasks[l])>2-z){yes=false;break;}}if(yes){map[i]=k;dfs(pos+1,used|(1<<k));}}}
 dfs(0,0);return n;}

const ids=[];let pp=[];for(let i=0;i<7;i++)for(let j=i+1;j<7;j++)pp.push([i,j]);
for(let id=0;id<bs.length;id++){let A=bs[id][4],pe=pp.filter(([u,v])=>A[u][v]);if(pe.length!==1)continue;for(const h of [bs[id][1],bs[id][2]]){assert(pe.every(e=>e.some(v=>pp[h].includes(v))));const [u,v]=pp[h],g=A.slice(7).filter(row=>row[u]&&row[v]);assert.equal(g.length,2);assert(g.every(row=>!row.slice(7).some(x=>x)));}ids.push(id);}
assert.equal(ids.length,45);
let totals=[0,0],fset=new Set,rset=new Set,inter,look=new Map,kept=0,pairs=0,perfect=0;
for(let pass=0;pass<2;pass++){if(pass)inter=new Set([...fset].filter(x=>rset.has(x)));
for(let id of ids)for(let e of [0,1])reader24(bs[id],e,1,(q,ix,x,y)=>{const A=bs[id][4];let [f,r]=interface24(A,q,ix,x,y).map(z=>e+':'+z);if(!pass){totals[e]++;fset.add(f);rset.add(r);return;}
 if(!inter.has(f)||!inter.has(r))return;let g=slate24(A,q,ix,x,y);g.i=kept++;g.f=f;g.r=r;let z=f+'/'+r;if(!look.has(z))look.set(z,[]);look.get(z).push(g);});}
for(const gr of look.values())for(const a of gr)for(const b of look.get(a.r+'/'+a.f)||[]){if(a.i>b.i)continue;pairs++;match24(a,b,()=>{perfect++;});}
assert.equal(totals[0]+totals[1],608952);assert.equal(fset.size,29996);assert.equal(rset.size,29996);assert.equal(inter.size,388);assert.equal(kept,7834);assert.equal(pairs,169211);assert.equal(perfect,0);
console.log('PASS kernel 45 old mother graphs, 608952 signed halves by e=',totals,'; 388 bidirectional labels, 7834 candidate halves, 169211 model pairs, zero admissible identifications of their 17 physical common sites.');
