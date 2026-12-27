'use strict';const assert=require('node:assert/strict');
const n=x=>{let y=0;while(x)y++,x&=x-1;return y},I=[0,1,2,3],J=I.flatMap(j=>I.filter(i=>i<j).map(i=>[i,j])),parts=I.map(i=>Array.from({length:64},(_,m)=>m).filter(m=>n(m)===2&&!(m>>i&1)).map(m=>[m,63^m^(1<<i)]));
const raw=[];for(let a of parts[0])for(let b of parts[1])for(let c of parts[2])for(let d of parts[3])raw.push([a,b,c,d]);
function orbit(P){let best=65535**2;for(let a of I)for(let b of I)for(let c of I)for(let d of I){let p=[a,b,c,d];if(new Set(p).size!==4)continue;for(let sw of [0,1]){let t=p.concat([4+sw,5-sw]),W=Array(4);for(let i of I){let m=P[i][0];W[t[i]]=t.reduce((v,k,j)=>v+((m>>j&1)<<k),0)}best=Math.min(best,W.reduce((z,u)=>z*64+u));}}return best;}
const reps=[...new Map(raw.map(P=>[orbit(P),P])).values()];console.log('P',reps.length);
function masks(P){return J.map(([i,j])=>I.map(z=>n(P[i][z>>1]&P[j][z&1])))}
const pm=reps.map(masks),mm=raw.map(masks);let count=Array(7).fill(0),all=0,ex=[],cntHist={};
for(let i=0;i<reps.length;i++)for(let j=0;j<raw.length;j++){let A=pm[i],B=mm[j],options=[];let next=true;for(let t=0;t<6;t++){let x=A[t],y=Array.from(B[t]).reverse(),d=[0,1,2,3].map(k=>x[k]+y[k]),mask=0;
if(x.every(v=>v===1)&&y.every(v=>v===1))mask|=1;
for(let f of [0,1]){let vs=[f,3-f],other=[f^1,2^f];if(vs.every(z=>x[z]<=2&&y[z]<=2)&&other.every(z=>d[z]<=1))mask|=2<<f;}if(!mask){next=false;break;}options.push(mask);}if(!next)continue;all++;let nX=options.filter(x=>!(x&1)).length;count[nX]++;(cntHist[options.join(',')]??=0);cntHist[options.join(',')]++;ex.push([i,j,options]);}
console.log('ALL',all,count);console.log('optcodes',Object.keys(cntHist).length);console.log('EX',ex.slice(0,8));
const sg=[-1,1],states=[[0,0],[-1,0],[1,0],[0,-1],[0,1]],localCache=new Map;
function local(x,y,val){let code=x.join('')+' '+y.join('')+' '+val;if(localCache.has(code))return localCache.get(code);let rows=[];
for(let eq of [false,true])for(let m=0;m<(eq?1:5);m++)for(let n=0;n<(eq?1:5);n++)for(let a=0;a<4;a++)for(let b=0;b<4;b++){
let shared=(eq?[[sg,sg]]:[[sg,states[m]],[states[n],sg]]).concat([[I.slice(0,2).map(i=>i===(a>>1)?-1:0),I.slice(0,2).map(i=>i===(a&1)?1:0)],[I.slice(0,2).map(i=>i===(b>>1)?1:0),I.slice(0,2).map(i=>i===(b&1)?-1:0)]]);
let pp=[];for(let k=0;k<4;k++){let i=k>>1,j=k&1,dd=[x[k],y[k],0,0];for(let [l,r]of shared){let u=l[i],v=r[j];if(!u||!v)continue;if(u===v)dd[u<0?0:1]++;else dd[u<0?2:3]++;}pp.push(dd);}
let good=false;for(let sign of [0,1]){let ok=pp.every(([m,p,r,s],k)=>{let diag=((k>>1)^(k&1))===sign,t=val===1?(diag?2:1):((((k>>1)^(k&1))===(val===2?0:1))?4:-1);if(t===2)return m===1&&p===1&&!r&&!s;if(t===4)return m===2&&p===2&&!r&&!s;if(t===1)return m+p-r-s===1&&m<=1&&p<=1&&r+s<=1;return r+s-p-m===1&&p+m<=1;});if(ok)good=true;}if(good)rows.push([eq?1:0,m,n,a,b]);}
localCache.set(code,rows);return rows;}
let ok=[],hist=Array(7).fill(0);for(let [i,j,z]of ex){let A=pm[i],B=mm[j],qt=J.map((_,k)=>local(A[k],B[k].slice().reverse(),z[k]));if(qt.every(q=>q.length)){ok.push([i,j,z,qt]);hist[z.filter(x=>x!==1).length]++;}}console.log('LOCAL',ok.length,hist,Object.keys(localCache).length,[...localCache.values()].map(x=>x.length).sort((a,b)=>a-b).slice(-8));

let end=[],hist2=Array(7).fill(0),boards=[];for(let [i,j,z,q]of ok){let st=I.map(k=>I.map(l=>k===l?5:-1));let nv=[];function walk(k,lst){if(k===6){for(let a of I){let p=I.filter(t=>[1,3].includes(st[a][t])),n=I.filter(t=>[2,4].includes(st[a][t]));if(p.length>1||n.length>1)return;
for(let b of I)if(st[a][b]===5&&st[a].join()!=st[b].join())return;
if(p.length&&n.length){for(let b of I)if([1,3].includes(st[b][p[0]])&&[2,4].includes(st[b][n[0]])&&st[a][b]!==5)return;let o=Math.min(p[0],n[0]),v=Math.max(p[0],n[0]),id=J.findIndex(x=>x[0]===o&&x[1]===v),cap=lst[id][p[0]===o?3:4];if((st[a][o]>2?1:0)!==(cap>>1)||(st[a][v]>2?1:0)!==(cap&1))return;}}
nv.push([st.map(x=>x.slice()),lst.map(a=>a.slice())]);return;}let [a,b]=J[k];for(let row of q[k]){st[a][b]=row[0]?5:row[1];st[b][a]=row[0]?5:row[2];walk(k+1,lst.concat([row]));}st[a][b]=st[b][a]=-1;}walk(0,[]);if(nv.length){end.push([i,j,z,nv.length]);hist2[z.filter(x=>x!==1).length]++;boards.push([i,j,z,nv]);}}
console.log('GLOBAL',end.length,hist2,end.reduce((s,x)=>s+x[3],0));console.log(JSON.stringify(end.slice(0,10)));
const bit=(m,i)=>m>>i&1,ix6=m=>[0,1,2,3,4,5].filter(i=>bit(m,i)),pc=n,R6=[0,1,2,3,4,5],allow3=Array.from({length:512},(_,m)=>m).filter(m=>[0,1,2].every(i=>pc(7&(m>>(3*i)))>=2&&[0,1,2].reduce((s,j)=>s+bit(m,3*j+i),0)>=2)&&pc(m)<=7),projs=new Map;for(let a of [2,3])for(let b of [2,3])projs.set(a+':'+b,new Set(allow3.map(m=>Array.from({length:a*b},(_,i)=>bit(m,(i/b|0)*3+i%b)<<i).reduce((a,b)=>a+b,0))));
function wmat(P,M,opts){let forced=Array(6).fill(0);for(let [k,[i,j]]of J.entries()){let op=opts[k],flip=op===2?0:1;if(op===1)continue;for(let h=0;h<2;h++){let A=P[i][h]&P[j][h^flip],B=M[i][1-h]&M[j][1-(h^flip)];for(let v of ix6(A))forced[v]|=B;}}
let starts=P.flatMap((c,i)=>c.map((m,t)=>[ix6(m),ix6(M[i][1-t])]));let sols=[],mat=Array(6),cols=Array(6).fill(0),deg=u=>3+(u>=4);
let cand=R6.map(v=>Array.from({length:64},(_,i)=>i).filter(m=>pc(m)===deg(v)&&(forced[v]&~m)===0));function rec(i){if(i===6){if(cols.some((x,v)=>pc(x)!==deg(v)))return;for(let [A,B]of starts){let m=0;for(let k=0;k<A.length;k++)for(let l=0;l<B.length;l++)m|=bit(mat[A[k]],B[l])<<(k*B.length+l);if(!projs.get(A.length+':'+B.length).has(m))return;}sols.push(mat.slice());return;}for(let q of cand[i]){if(ix6(q).some(j=>pc(cols[j])>=deg(j))||R6.some(j=>j<i&&pc(mat[j]&q)>2))continue;for(let j of ix6(q))cols[j]|=1<<i;mat[i]=q;if(!R6.some(j=>R6.some(k=>k<j&&pc(cols[j]&cols[k])>2)))rec(i+1);for(let j of ix6(q))cols[j]^=1<<i;}}rec(0);return sols;}
let projH=Array(7).fill(0),projSets=[];for(let [i,j,z,nv]of boards){let P=reps[i],M=raw[j],r=wmat(P,M,z);if(!r.length)continue;projSets.push([i,j,z,nv,r]);projH[z.filter(v=>v!==1).length]+=r.length;}console.log('WC',projSets.length,projH,projSets.reduce((a,v)=>a+v[3].length*v[4].length,0));
function named(P,M,op,rec,mat){let [st,lst]=rec,sg=Array.from({length:36},()=>new Int8Array(8)),cap=Array.from({length:4},()=>Array(4).fill(-1)),t=20;
for(let i of I)for(let j of I)if(i!==j)cap[i][j]=t++;
let spec=Array(4),seen=new Map;for(let i of I){let key=st[i].join(','),plus=I.find(j=>[1,3].includes(st[i][j])),minus=I.find(j=>[2,4].includes(st[i][j]));if(!seen.has(key))seen.set(key,plus!==undefined&&minus!==undefined?cap[plus][minus]:t++);spec[i]=seen.get(key);}
let B=Array.from({length:t},()=>new Int8Array(t).fill(-1));for(let x=0;x<t;x++)B[x][x]=0;
function force(x,y,u){if(x<0||y<0)throw Error('idx');if(B[x][y]!==-1&&B[x][y]!==u)return false;B[x][y]=B[y][x]=u;return true;}
for(let i of I){for(let h of [0,1]){sg[i][2*i+h]=1;sg[10+i][2*i+h]=-1;for(let r of ix6(P[i][h]))sg[4+r][2*i+h]=-1;for(let r of ix6(M[i][1-h]))sg[14+r][2*i+h]=1;}}
for(let i of I)for(let j of I)if(i!==j){let l=J.findIndex(([u,v])=>u===Math.min(i,j)&&v===Math.max(i,j)),b=lst[l][i<j?3:4];sg[cap[i][j]][2*i+(i<j?b>>1:b&1)]=-1;sg[cap[i][j]][2*j+(i<j?b&1:b>>1)]=1;}
for(let i of I)for(let j of I){let v=st[i][j];for(let h of [0,1]){let sign=v===5?(h?1:-1):states[v][h];if(sg[spec[i]][2*j+h]&&sign!==sg[spec[i]][2*j+h])throw Error('conflicting alias');sg[spec[i]][2*j+h]=sign;}}
for(let x=0;x<20;x++)for(let y=0;y<20;y++)B[x][y]=0;for(let i of I){for(let j of I)if(i!==j)B[i][10+j]=B[10+j][i]=1;B[i][14+i]=B[14+i][i]=1;B[10+i][4+i]=B[4+i][10+i]=1;}
for(let r of R6)for(let j of ix6(mat[r]))B[4+r][14+j]=B[14+j][4+r]=1;
for(let i of I)for(let j of I)if(i!==j)for(let k of I){if(!force(cap[i][j],k,+(i===k))||!force(cap[i][j],10+k,+(j===k)))return false;}
for(let i of I){let a=I.find(j=>[1,3].includes(st[i][j])),b=I.find(j=>[2,4].includes(st[i][j]));for(let j of I){if(st[i][j]===5||st[i][j]!==0||a!==undefined||b!==undefined){if(!force(spec[i],j,+(a===j))||!force(spec[i],10+j,+(b===j)))return false;}}}
let A=Array.from({length:t},(_,i)=>i);for(let x of A)for(let y of A)if(x<y&&sg[x].some((s,k)=>s!==0&&s===sg[y][k])&&!force(x,y,0))return false;
for(let [l,[i,j]]of J.entries()){if(op[l]===1)continue;let f=op[l]===4?1:0;for(let h of [0,1]){let a=2*i+h,b=2*j+(h^f),v=A.filter(x=>sg[x][a]===1&&sg[x][b]===1),w=A.filter(x=>sg[x][a]===-1&&sg[x][b]===-1);if(v.length!==2||w.length!==2)throw Error('square');for(let x of v)for(let y of w)if(!force(x,y,1))return false;}}
function physical(){for(let x of A)for(let y=0;y<x;y++){let n=A.reduce((a,z)=>a+ +(B[x][z]===1&&B[y][z]===1),0);if(n>2||n===2&&B[x][y]===1)return false;if(n===2)if(!force(x,y,0))return false;}return true;}
if(!physical())return false;
for(let i of I)for(let h of [0,1]){let w=2*i+h,n=spec[i],pos=ix6(M[i][1-h]).map(x=>x+14),neg=ix6(P[i][h]).map(x=>x+4);if(h===1)pos.push(n);else neg.push(n);if(pos.length!==3||neg.length!==3)throw Error('remote');let good=allow3.some(q=>pos.every((x,l)=>neg.every((y,k)=>B[x][y]===-1||B[x][y]===bit(q,l*3+k))));if(!good)return false;}

// On every K1s, both accepted with unique native common opposite and unique opposite-blind on each side; the named opposition is the blind of its negative field.
for(let a=0;a<8;a++)for(let b=a+1;b<8;b++){
let dot=A.reduce((v,x)=>v+sg[x][a]*sg[x][b],0);if(Math.abs(dot)!==1)continue;let h=Math.sign(dot),ag=A.filter(v=>sg[v][a]&&sg[v][a]===h*sg[v][b]),op=A.filter(v=>sg[v][a]&&sg[v][a]===-h*sg[v][b]);if(ag.length!==2||sg[ag[0]][a]!==sg[ag[1]][a]||op.length!==1)continue;
let [x,y]=ag,z=op[0];if(!force(x,y,0))return false;for(let u of [x,y])if(!force(u,z,0))return false;
for(let c of [a,b]){
let sf=sg[x][c],opp=A.filter(v=>sg[v][c]===-sf),clf=(v)=>B[v][x]+','+B[v][y];
for(let it=0;it<3;it++){
let both=opp.filter(v=>B[v][x]===1&&B[v][y]===1),zero=opp.filter(v=>B[v][x]===0&&B[v][y]===0);
if(both.length>1||zero.length>1)return false;
for(let v of opp){let ax=B[v][x],ay=B[v][y];if(ax<0&&ay>=0){if(ay===1&&both.length&&!force(v,x,0))return false;if(ay===0&&zero.length&&!force(v,x,1))return false;}
if(ay<0&&ax>=0){if(ax===1&&both.length&&!force(v,y,0))return false;if(ax===0&&zero.length&&!force(v,y,1))return false;}}
}
}
}
if(!physical())return false;

return {B,sg:sg.slice(0,t),spec,cap,force,physical};}
let surv=[],thist=Array(7).fill(0);for(let [i,j,z,nv,ws]of projSets){let sub=0;for(let [l,r]of nv.entries())for(let [k,mat]of ws.entries()){let ret=named(reps[i],raw[j],z,r,mat);if(ret){surv.push([i,j,z,l,k]);thist[z.filter(a=>a!==1).length]++;sub++;}}console.log('TYPE',i,j,nv.length,ws.length,sub);}console.log('W20RES',surv.length,thist);
const pr=[];for(let u of I)for(let v of I)for(let w of I)for(let z of I){let p=[u,v,w,z];if(new Set(p).size===4)pr.push(p);}
const acts=[];for(let flip of [0,1])for(let p of pr)for(let cp of [0,1])for(let cm of [0,1]){let S=[],F=[];for(let l of [0,1]){let o=(l^flip)*10,r=l?cm:cp;S.push(...p.map(k=>k+o),...p.map(k=>k+4+o),o+8+r,o+9-r);}for(let i of p)F.push(2*i+flip,2*i+1-flip);acts.push({flip,p,S,F});}
const cfix=new Map;
function canon(ret){let {B,sg,spec,cap}=ret,base=sg.slice(0,20).map(a=>Array.from(a).join('')).join('/')+'|'+B.slice(0,20).map(a=>Array.from(a.slice(0,20)).join('')).join('/'),sel=cfix.get(base);if(!sel){let best=null;sel=[];for(let ac of acts){let {flip,S,F}=ac,key='';for(let x of S){for(let k of F)key+=String.fromCharCode(65+(flip?-1:1)*sg[x][k]);for(let y of S)key+=String.fromCharCode(65+B[x][y]);}if(best===null||key<best){best=key;sel=[ac];}else if(key===best)sel.push(ac);}sel={best,arr:sel};cfix.set(base,sel);}
let min=null;for(let {flip,p,S:S0,F} of sel.arr){let S=S0.slice();for(let i of p)for(let j of p)if(i!==j)S.push(flip?cap[j][i]:cap[i][j]);for(let i of p)if(!S.includes(spec[i]))S.push(spec[i]);if(S.length!==B.length)throw Error('alias');let key=p.map(i=>S.indexOf(spec[i])).join(',')+'#';for(let h=20;h<S.length;h++){let u=S[h];for(let k of F)key+=String.fromCharCode(65+(flip?-1:1)*sg[u][k]);for(let j=0;j<h;j++)key+=String.fromCharCode(65+B[u][S[j]]);}if(min===null||key<min)min=key;}return sel.best+'!'+min;}


function psd(M){const n=M.length;let Q=M.map(x=>x.map(BigInt)),prev=1n;for(let i=0;i<n;i++){let d=Q[i][i];if(d<0n)return false;if(d===0n){if(Q[i].slice(i+1).some(x=>x!==0n))return false;continue}for(let j=i+1;j<n;j++)for(let k=j;k<n;k++){let z=d*Q[j][k]-Q[i][j]*Q[i][k];if(z%prev!==0n)throw Error('division');Q[j][k]=z/prev;}prev=d;}return true;}
function testW(ret){let {B,sg}=ret,ix=Array.from({length:20},(_,i)=>i),k=Array.from({length:8},(_,i)=>i),H=k.map(a=>k.map(b=>a===b?16:sg.reduce((s,v)=>s+v[a]*v[b],0)));let D=[...k.map(i=>H[i].map(v=>9*v).concat(ix.map(u=>63*sg[u][i]))),...ix.map(u=>k.map(i=>63*sg[u][i]).concat(ix.map(v=>7*(27*(u===v)-9*B[u][v]+1))))];return psd(D)&&psd(ix.map(u=>ix.map(v=>11*(4*(u===v)+B[u][v])-2)));};let orbitTally=new Map, WS=new Map;let WPSD=[];for(let [i,j,z,l,k]of surv){let U=projSets.find(a=>a[0]===i&&a[1]===j),ret=named(reps[i],raw[j],z,U[3][l],U[4][k]);let h=canon(ret);if(!WS.has(h)){WS.set(h,[i,j,l,k]);if(testW(ret))WPSD.push([i,j,l,k]);}orbitTally.set(h,(orbitTally.get(h)||0)+1);}console.log('W20PSD',WPSD.length,WPSD.slice(0,4));
console.log("ORBITS",WS.size);
function outerMasks20(B){let ix=Array.from({length:20},(_,i)=>i),mask=ix.map(i=>ix.reduce((m,j)=>m|(B[i][j]<<j),0)),bad=ix.map(i=>ix.reduce((v,j)=>v|((i!==j&&n(mask[i]&mask[j])>=2-B[i][j])<<j),0)),arr=[],cnt=0;
function f(i,z,ban,na,nb){if(na>5||nb>5||i>=10&&nb>na)return;if(i===20){if(na===nb)arr.push(z);return}f(i+1,z,ban,na,nb);if(bit(ban,i))return;let m=z|1<<i;if(ix.some(j=>n(mask[j]&m)>2-bit(m,j)))return;f(i+1,m,ban|bad[i],na+(i<10),nb+(i>=10));}f(0,0,0,0,0);return arr;}
const wcache=new Map,pcache=new Map;
function ext20(ret){
let {B,sg}=ret,I=[...Array(20).keys()],K=[...Array(8).keys()],T=[...B.keys()].filter(x=>x>=20),key=I.map(i=>I.reduce((v,j)=>v|(B[i][j]<<j),0)).join(',');if(!wcache.has(key))wcache.set(key,outerMasks20(B));let rows=wcache.get(key),H=K.map(a=>K.map(b=>a===b?16:sg.reduce((s,v)=>s+v[a]*v[b],0))),F=I.map(i=>Array.from(sg[i])),tk=key+'|'+H.join(';')+'|'+F.join(';'),cache=pcache.get(tk)??new Map;pcache.set(tk,cache);
function energy(s,x,v=null,y=0,h=0){let prior=Array.from(s).join('')+':'+x+(v?'|'+Array.from(v).join('')+':'+y+':'+h:'');if(cache.has(prior))return cache.get(prior);let extra=[...F,s];if(v)extra.push(v);let rr=I.map(i=>I.map(j=>B[i][j]).concat(v?[bit(x,i),bit(y,i)]:[bit(x,i)]));rr.push(I.map(i=>bit(x,i)).concat(v?[0,h]:[0]));if(v)rr.push(I.map(i=>bit(y,i)).concat(h,0));let U=[...rr.keys()],D=[...K.map(i=>H[i].map(v=>9*v).concat(U.map(u=>63*extra[u][i]))),...U.map(u=>K.map(i=>63*extra[u][i]).concat(U.map(v=>7*(27*(u===v)-9*rr[u][v]+1))))],z=psd(D)&&psd(rr.map((a,u)=>a.map((b,v)=>11*(4*(u===v)+b)-2)));cache.set(prior,z);return z;}
let dom=T.map(v=>rows.filter(x=>I.every(i=>B[v][i]===-1||B[v][i]===bit(x,i))&&energy(sg[v],x)));
if(dom.some(a=>!a.length))return [false,dom.map(a=>a.length),0];let order=[...dom.keys()].sort((i,j)=>dom[i].length-dom[j].length),pts=I.map(i=>I.reduce((z,j)=>z|B[i][j]<<j,0)),remain=I.map(i=>I.map(j=>i===j?14-n(pts[i]):2-B[i][j]-n(pts[i]&pts[j]))),used=[],nodes=0;
function rec(k,r){nodes++;if(k===order.length)return true;let t=order[k],v=T[t];for(let x of dom[t]){let ok=true;for(let [u,y]of used){let nw=n(x&y),adj=B[u][v];if(nw>2||nw===2&&adj===1){ok=false;break;}if(!(adj!==1&&energy(sg[u],y,sg[v],x,0))&&!(adj!==0&&nw<=1&&energy(sg[u],y,sg[v],x,1))){ok=false;break;}}if(!ok)continue;let rr=r.map(z=>z.slice());for(let i of I)if(bit(x,i))for(let j=0;j<=i;j++)if(bit(x,j)&&--rr[i][j]<0)ok=false;if(!ok)continue;used.push([v,x]);if(rec(k+1,rr))return true;used.pop();}return false;}return [rec(0,remain),dom.map(a=>a.length),nodes];}
let ePass=[];for(let [i,j,l,k]of WPSD){let U=projSets.find(a=>a[0]===i&&a[1]===j),ret=named(reps[i],raw[j],U[2],U[3][l],U[4][k]),ans=ext20(ret);if(ans[0])ePass.push([i,j,l,k]);void 0;}console.log('EPT',ePass.length,ePass.slice(0,5));
function signedCaps(known,U,dom,B,base,sg,gramOK){
const n=known.length,J=[...U.keys()],I=[...known.keys()],order=J.slice().sort((a,b)=>dom[a].length-dom[b].length),kk=(m)=>I.filter(x=>bit(m,x)),rr=I.map(i=>I.map(j=>i===j?14-known.reduce((s,a)=>s+ +(B[known[i]][a]===1),0):2-B[known[i]][known[j]]-known.reduce((s,a)=>s+ +(B[known[i]][a]===1&&B[known[j]][a]===1),0))),pCache=new Map,used=[],saved=[];let nodes=0;
function row(i,m){let v=U[i];for(let h of I)B[v][known[h]]=B[known[h]][v]=bit(m,h);}
function okp(i,m,j,z){let ci=i+':'+m+'-'+j+':'+z;if(pCache.has(ci))return pCache.get(ci);let u=U[i],v=U[j],adj=base[u][v],common=n32(m&z),ret=0;if(common<=2){row(i,m);row(j,z);for(let h=0;h<=1;h++){if(adj!==-1&&adj!==h||common+h>2)continue;B[u][v]=B[v][u]=h;if(gramOK(known.concat([u,v])))ret|=1<<h;}}pCache.set(ci,ret);return ret;}
function n32(v){let z=0;while(v){v&=v-1;z++;}return z;}
function rec(k,r){nodes++;if(k===order.length){saved.push(used.map(a=>a.slice()));return true;}let i=order[k];for(let m of dom[i]){let hits=kk(m);if(hits.some(a=>hits.some(b=>a>=b&&r[a][b]===0)))continue;if(used.some(([j,z])=>!okp(i,m,j,z)))continue;let q=r.map(a=>a.slice());for(let a of hits)for(let b of hits)if(a>=b)q[a][b]--;used.push([i,m]);if(rec(k+1,q))return true;used.pop();}return false;}return [rec(0,rr),nodes];}
function testStarCaps(ret,T){let {sg,B,spec}=ret,W=[...Array(20).keys()],X=outerMasks20(B);if(T.length!==2)throw Error('distinct');
let roots=Array.from({length:8},(_,i)=>i),known=W.concat(T),all=S=>{let L=S.map(i=>sg[i]),H=roots.map(a=>roots.map(b=>a===b?16:sg.reduce((k,v)=>k+v[a]*v[b],0)));let D=roots.map(i=>H[i].map(x=>9*x).concat(L.map(x=>63*x[i]))).concat(S.map((x,i)=>roots.map(k=>63*L[i][k]).concat(S.map((y,j)=>7*(27*(x===y)-9*B[x][y]+1)))));return psd(D)&&psd(S.map(x=>S.map(y=>11*(4*(x===y)+B[x][y])-2)));};
let cand=u=>X.filter(x=>W.every(j=>B[u][j]===-1||B[u][j]===bit(x,j))),cd=T.map(cand),tested=0;let have=0;const U=[...B.keys()].filter(i=>i>=20&&!T.includes(i));for(let a of cd[0])for(let b of cd[1])for(let e of [0,1]){
let [p,q]=T;let D=ret.B.map(a=>a.slice());if(D[p][q]>=0&&D[p][q]!==e)continue;B=D.map(x=>x.slice());
for(let j of W){B[p][j]=B[j][p]=bit(a,j);B[q][j]=B[j][q]=bit(b,j);}B[p][q]=B[q][p]=e;if(!all(known))continue;
let d=U.map(u=>{let d=[];for(let x of X)if(W.every(j=>D[u][j]===-1||D[u][j]===bit(x,j)))for(let f=0;f<4;f++){if(T.some((t,h)=>D[u][t]>=0&&D[u][t]!==bit(f,h)))continue;for(let j of W)B[u][j]=B[j][u]=bit(x,j);for(let [h,t]of T.entries())B[u][t]=B[t][u]=bit(f,h);
let S=known.concat(u);if(S.some(v=>v!==u&&S.reduce((z,y)=>z+ +(B[y][v]===1&&B[y][u]===1),0)>2-B[u][v]))continue;if(all(S))d.push(x+(f<<20));}return d;});tested++;if(d.every(o=>o.length)){
let choices=signedCaps(known,U,d,B,D,sg,Hdummy=>all(Hdummy));
if(choices[0])return [1,tested];}}
return [have,tested];}
let cx=[];for(let [i,j,l,k]of ePass){let U=projSets.find(a=>a[0]===i&&a[1]===j),rawret=()=>named(reps[i],raw[j],U[2],U[3][l],U[4][k]),t=[...new Set(rawret().spec)],ok=true,cnt=0;for(let a=0;a<t.length&&ok;a++)for(let b=0;b<a&&ok;b++){let f=testStarCaps(rawret(),[t[a],t[b]]);cnt+=f[1];if(!f[0])ok=false;}console.log('STARS',i,j,l,k,t.join(','),+ok,cnt);if(ok)cx.push([i,j,l,k]);}console.log('TTDONE',JSON.stringify(cx));
assert.equal(all,2318);assert.equal(ok.length,261);assert.equal(boards.length,96);assert.equal(projSets.length,8);assert.equal(surv.length,4352);assert.equal(WS.size,680);assert.equal(WPSD.length,640);assert.equal(ePass.length,66);assert.equal(cx.length,0);console.log('PASS all independent 020 four-invoice axes without a K2 among the eight parents: exact zero');
