function pc(x){let c=0;while(x){x&=x-1;c++}return c}
const V=Array.from({length:16},(_,i)=>i),I=V.slice(0,8),T=Array.from({length:256},(_,i)=>i);
const N0=(()=>{let col=[53,77,83,106,154,166,169,212];return [...I.map(i=>col.reduce((s,m,j)=>s+((m>>i&1)<<(j+8)),0)),...col]})();
function auts(){let ans=[];function each(a,us){if(a.length===8){let r=T.map(m=>a.reduce((s,x,i)=>s+((m>>i&1)<<x),0)),cc=N0.slice(8).map(m=>N0.slice(8).indexOf(r[m]));if(cc.some(x=>x<0))return;ans.push([r,T.map(m=>cc.reduce((s,x,i)=>s+((m>>i&1)<<x),0))]);return}for(let i of I)if(!(us>>i&1))each([...a,i],us|1<<i)}each([],0);return ans}
function parts(){
const N=N0,aut=auts();let all=[],stats=[0,0,0,0];
for(let a of T)for(let b of T){let aa=pc(a),bb=pc(b);if(aa+bb!==8||aa<3||aa>5)continue;stats[0]++;let A=a,Ap=a^255,B=b<<8,Bp=(b^255)<<8, s=9-aa,d=9-bb;
if(aut.some(([g,h])=>256*g[a]+h[b]<256*a+b))continue;stats[1]++;
let deg=(i,m)=>pc(N[i]&m),ec=I.reduce((j,i)=>j+(A>>i&1)*deg(i,B),0),w=V.map(i=>4-deg(i, (A>>i&1)?B:(Ap>>i&1)?Bp:(B>>i&1)?A:Ap));
if(aa>bb)continue;stats[2]++;
// Height at most two; no blind root imposed.
if(4*bb-ec>2*s||4*aa-ec>2*d)continue;
all.push({a,b,s,d,ec,w});stats[3]++}
return {all,stats,aut:aut.length}}function masklists(o,want=0,collect=true){let {a,b,s,d,ec,w}=o;const A=a,Ap=a^255,B=b<<8,Bp=(b^255)<<8;
function masks(V1,V2,remC,needed,marked){let Vx=V.filter(i=>((V1|V2)>>i)&1),R=[...needed];
let M=[];for(let v=V1|V2;;v=(v-1)&(V1|V2)){let t=pc(v&V1);if(t===pc(v&V2)&&t<=2&&V.every(i=>pc(v&N0[i])+(v>>i&1)<=2))M.push(v);if(v===0)break}M.sort((x,y)=>x-y);
let prior=[],ls=[],count=0;function go(k,lo){if(k===0){if(Vx.every(i=>!R[i])){count++;if(collect)ls.push([...prior])}return}for(let u=lo,l=M.length;u<l;u++){let z=M[u];if(Vx.some(i=>R[i]-(z>>i&1)<0||R[i]-(z>>i&1)>=k))continue;
if(prior.some(m=>pc(m&z)>2))continue;let Z=Vx.filter(i=>z>>i&1);if(Z.some((i,j)=>Z.slice(j+1).some(k=>pc(N0[i]&N0[k])+(N0[i]>>k&1)+1+prior.filter(m=>(m>>i&1)&&(m>>k&1)).length>2)))continue;
for(let i of Z)R[i]--;prior.push(z);go(k-1,u);prior.pop();for(let i of Z)R[i]++}}
if(marked){prior.push(0);go(remC-1,0)}else go(remC,0);
return collect?ls:count}
return [masks(Ap,B,s,w,false),masks(A,Bp,d,w,false)]}function complete(o,cb){const [CL,DL]=masklists(o),{s,d}=o;let v=[0,0,0],max=0;let Z=Array.from({length:(1<<d)},(_,i)=>i),Dind=Array.from({length:d},(_,i)=>i);
const check=X=>X.every((n,i)=>X.slice(i+1).every((m,j)=>pc(n&m)+(n>>(i+j+1)&1)<=2));
for(let C of CL)for(let D of DL){v[0]++;const R=[...N0,...C,...D];for(let [j,m]of [...C,...D].entries())for(let i of V)if(m>>i&1)R[i]|=1<<(16+j);if(!check(R))continue;v[1]++;
 const r=C.map(m=>4-pc(m)/2),c=D.map(m=>4-pc(m)/2);
 function add(j){if(j===s){cb(o,C,D,R,v[2]++);return}for(let t of Z)if(pc(t)===r[j]&&c.every((y,k)=>y-(t>>k&1)>=0&&y-(t>>k&1)<s-j)){
 let h=Dind.filter(k=>t>>k&1);R[16+j]|=t<<(16+s);for(let k of h){R[16+s+k]|=1<<(16+j);c[k]--}if(check(R))add(j+1);R[16+j]^=t<<(16+s);for(let k of h){R[16+s+k]^=1<<(16+j);c[k]++}}}add(0);
}return v}


function perms(seq){if(!seq.length)return [[]];return seq.flatMap(i=>perms(seq.filter(j=>i!==j)).map(y=>[i,...y]))}
function autom(){let out=[];for(let rev of [0,1])for(let a of perms(I)){let jmap=I.map(j=>{let m=0;for(let i of I)if((N0[j+8]>>i)&1)m|=1<<a[i];return I.findIndex(k=> ((N0[k+(rev?0:8)]>>(rev?8:0))&255)===m)});if(jmap.includes(-1))continue;let pp=[...a.map(k=>k+(rev?8:0)),...jmap.map(k=>k+(rev?0:8))],pcoord=Array(65536);pcoord[0]=0;for(let k=1;k<65536;k++)pcoord[k]=pcoord[k&(k-1)]|(1<<pp[31-Math.clz32(k&-k)]);out.push({pcoord,rev,pp})}return out}
let Aut=autom();
function acts(o){let ret=[],best=Infinity;for(let {pcoord,rev} of Aut)for(let flip of [0,1]){let ab=pcoord[o.a | (o.b<<8)]^(flip?65535:0);if(ab<best){best=ab;ret=[]}if(ab===best)ret.push([ab,pcoord,rev^flip])}return ret}
function codekey(o,R,act){let min=null;for(let [ab,tr,flip]of act){let c=V.slice(0,5).map((_,i)=>i+(flip?21:16)),d=V.slice(0,5).map((_,i)=>i+(flip?16:21)), masks=Array(26);for(let z of c.concat(d))masks[z]=tr[R[z]&65535];c.sort((i,j)=>masks[i]-masks[j]);let groups=[];for(let i of c){if(!groups.length||masks[i]!==masks[groups.at(-1)[0]])groups.push([]);groups.at(-1).push(i)}let pref=[ab,...c.map(i=>masks[i])];let oo=[[]];for(let G of groups){let opt=perms(G);oo=oo.flatMap(z=>opt.map(g=>z.concat(g)))}for(let seq of oo){let rows=d.map(j=>[masks[j],seq.reduce((x,i,t)=>x|((R[j]>>i&1)<<t),0)]).sort((u,v)=>u[0]-v[0]||u[1]-v[1]);let s=String.fromCharCode(...pref,...rows.flat());if(min===null||min>s)min=s}}return min}
function catalog(){let all=parts().all,keys=new Set(),boards=[],raw={};for(let i=0;i<all.length;i++){let o=all[i],ac=acts(o);complete(o,(_,c,d,R,k)=>{if(o.s!==5||o.d!==5)throw Error('imbal');raw[o.ec]=(raw[o.ec]||0)+1;let key=codekey(o,R,ac);if(keys.has(key))return;keys.add(key);boards.push([i,k,o.a,o.b,o.ec,R.slice()])})}return {raw,boards}}
function pre(B){let [ii,jj,am,bm,ec,X]=B;const vs=Array.from({length:X.length},(_,i)=>i),C=31<<16,D=31<<21,Bm=bm<<8,P=255,N=255<<8,A=am,Ap=P^A,Bp=N^Bm,F=[[P,N,2],[A|C,Bm|D,3],[Ap|D,Bp|C,3]],h=(i,m)=>pc(X[i]&m);
let H=F.map(([p,q,M])=>vs.filter(i=>!((p|q)>>i&1)&&h(i,p)===M));
for(let id=0;id<3;id++){let[p,q,M]=F[id];for(let i of vs)if(h(i,p)-h(i,q)!==-4*((p>>i&1)-(q>>i&1)))throw Error('eigen');if(id===0){if(H[0].some(i=>H[0].some(j=>X[i]>>j&1)))return ['016-height-2']}else{if(H[id].length>1)return ['018-height-3-count'];for(let i of H[id]){let S=X[i]&(p|q);if(vs.some(j=>(S>>j&1)&&pc(X[j]&S)!==1))return ['018-height-3-triangle'];if(vs.some(j=>(X[i]>>j&1)&&!((p|q)>>j&1)&&h(j,p)>=2))return ['018-height-3-neighbor']}}}
return [null,F,H]}
function instance(B){let z=pre(B);if(z[0])return {instant:z[0]};let [_,F,H]=z,[ii,jj,a,b,ec,X]=B,nx=X.length;const vs=Array.from({length:nx},(_,i)=>i),prs=vs.flatMap(i=>vs.slice(i+1).map(j=>[i,j])),rid=vs.map(()=>[]);prs.forEach(([i,j],k)=>rid[i][j]=nx+1+k); const rows=[99-nx,...X.map(m=>14-pc(m)),...prs.map(([i,j])=>2-(X[i]>>j&1)-pc(X[i]&X[j])),8-H[0].length];let L=rows.length;if(rows.some(k=>k<0))throw Error('negative demand');let upper=[1-H[1].length,1-H[2].length],comp=vs.map(()=>0);
 for(const [i,j]of prs)if(rows[rid[i][j]]){comp[i]|=1<<j;comp[j]|=1<<i}
 let cols=[],masks=[];
 function walk(m,can,p0=0,n0=0,p1=0,n1=0,p2=0,n2=0){
 if(p0===n0&&p1===n1&&p2===n2){
 let ks=[p0,p1,p2],ok=true;for(let id=0;id<3;id++){let[p,q,hm]=F[id],h=ks[id];if(h>=2&&H[id].some(i=>m>>i&1))ok=false;if(id===0&&h===2&&rows[L-1]===0)ok=false;if(id>0&&h===3){let sm=m&(p|q);if(H[id].length||vs.some(k=>(sm>>k&1)&&pc(X[k]&sm)!==1)||vs.some(k=>(m>>k&1)&&!((p|q)>>k&1)&&pc(X[k]&p)>=2))ok=false}}
 if(ok){let rr=[0],st=vs.filter(k=>m>>k&1);for(let j=0;j<st.length;j++){rr.push(1+st[j]);for(let k=j+1;k<st.length;k++)rr.push(rid[st[j]][st[k]])}if(p0===2)rr.push(L-1);if(p1===3)rr.push(L);if(p2===3)rr.push(L+1);cols.push(rr);masks.push(m)}}
 while(can){let b=can&-can;can-=b;let i=31-Math.clz32(b),m2=m|b,p=[p0,p1,p2],n=[n0,n1,n2];let ok=true;for(let s=0;s<3;s++){p[s]+=!!(b&F[s][0]);n[s]+=!!(b&F[s][1]);if(p[s]>F[s][2]||n[s]>F[s][2])ok=false}if(!ok||X.some((r,j)=>pc(m2&r)+(m2>>j&1)>2))continue;
 walk(m2,can&comp[i],p[0],n[0],p[1],n[1],p[2],n[2])}}
 walk(0,(2**nx-1)|0);return {d:[...rows,...upper],l:L,cols,masks}}
function branch(B,z){let by=z.d.map(()=>[]);z.cols.forEach((r,j)=>r.forEach(i=>by[i].push(j)));let cand=by.map((ar,i)=>({ar,i,d:z.d[i]})).filter(t=>t.i<z.l&&t.d>0);cand.sort((x,y)=>x.ar.length-y.ar.length||y.d-x.d||x.i-y.i);let {ar,i,d}=cand[0];return ar.map(j=>z.masks[j])}
function extend(B,m){let xx=B[5],X=xx.map((a,i)=>a|((m>>i&1)<<xx.length));X.push(m);return [...B.slice(0,5),X]}function bigins(B,paths){
 let X=B[5].map(BigInt);for(let u of paths){let m=BigInt(u),k=X.length;X=X.map((r,i)=>r|(((m>>BigInt(i))&1n)<<BigInt(k)));X.push(m)}
 const pc2=x=>pc(Number(x&4294967295n))+pc(Number(x>>32n)),nx=X.length,vs=Array.from({length:nx},(_,i)=>i),bit=vs.map(i=>1n<<BigInt(i)),prs=vs.flatMap(i=>vs.slice(i+1).map(j=>[i,j])),rid=vs.map(()=>[]);
 prs.forEach(([i,j],k)=>rid[i][j]=nx+1+k);
 let a=BigInt(B[2]),b=BigInt(B[3])<<8n,P=255n,N=65280n,C=31n<<16n,D=31n<<21n,F=[[P,N,2],[a|C,b|D,3],[(P^a)|D,(N^b)|C,3]],
 H=F.map(([p,q,t])=>vs.filter(i=>!(bit[i]&(p|q))&&pc2(X[i]&p)===t));
 for(let r=0;r<3;r++){let [p,q,t]=F[r];if(H[r].length>(r?1:8))return{instant:'high'};for(let i of H[r]){if(r===0){if(H[r].some(j=>X[i]&bit[j]))return{instant:'016-height-2'}}else{let s=X[i]&(p|q);if(vs.some(j=>(s&bit[j])&&pc2(X[j]&s)!==1))return{instant:'018-height-3-triangle'};if(vs.some(j=>(X[i]&bit[j])&&!((p|q)&bit[j])&&pc2(X[j]&p)>=2))return{instant:'018-height-3-neighbor'}}}}
 let d=[99-nx,...X.map(m=>14-pc2(m)),...prs.map(([i,j])=>2-Number(!!(X[i]&bit[j]))-pc2(X[i]&X[j])),8-H[0].length],L=d.length;
 if(d.some(t=>t<0))return{instant:'capacity'}
 d.push(1-H[1].length,1-H[2].length);let comp=vs.map(()=>0n);for(let[i,j]of prs)if(d[rid[i][j]]){comp[i]|=bit[j];comp[j]|=bit[i]}
 let cols=[],masks=[];
 function rec(m,can,p0,n0,p1,n1,p2,n2){
  if(p0===n0&&p1===n1&&p2===n2){let hs=[p0,p1,p2],ok=true;
   for(let j=0;j<3;j++){let [p,q,t]=F[j];if(hs[j]>=2&&H[j].some(i=>m&bit[i]))ok=false;if(!j&&hs[0]===2&&!d[L-1])ok=false;if(j&&hs[j]===3){let sm=m&(p|q);if(H[j].length||vs.some(i=>(sm&bit[i])&&pc2(X[i]&sm)!==1)||vs.some(i=>(m&bit[i])&&!((p|q)&bit[i])&&pc2(X[i]&p)>=2))ok=false}}
   if(ok){let rr=[0],vs1=vs.filter(i=>m&bit[i]);for(let [k,i]of vs1.entries()){rr.push(1+i);for(let j of vs1.slice(k+1))rr.push(rid[i][j])}if(p0===2)rr.push(L-1);if(p1===3)rr.push(L);if(p2===3)rr.push(L+1);cols.push(rr);masks.push(Number(m))}}
  while(can){let b=can&-can;can^=b;let i=31-Math.clz32(Number(b&4294967295n));if(i<0)i=63-Math.clz32(Number(b>>32n));let m2=m|b;
   let p=[p0,p1,p2],n=[n0,n1,n2],ok=true;for(let r=0;r<3;r++){p[r]+=!!(F[r][0]&b);n[r]+=!!(F[r][1]&b);if(p[r]>F[r][2]||n[r]>F[r][2])ok=false}
   if(ok&&!vs.some(j=>pc2(X[j]&m2)+Number(!!(m2&bit[j]))>2))rec(m2,can&comp[i],p[0],n[0],p[1],n[1],p[2],n[2])}}
 rec(0n,(1n<<BigInt(nx))-1n,0,0,0,0,0,0);return{d,l:L,cols,masks}
}

const {raw,boards}=catalog();
const hist={};for(let b of boards)hist[b[4]]=(hist[b[4]]||0)+1;
console.log(JSON.stringify({raw,hist,auts:Aut.length,total:boards.length,low:boards.map((b,i)=>[i,b[4]]).filter(z=>z[1]<=10)}));
const rl=require("node:readline").createInterface({input:process.stdin,terminal:false});
rl.on("line",line=>{const [i,pt]=JSON.parse(line),B=boards[i];
 if(pt==="X"){console.log(JSON.stringify(B[5]));return}
 let z;if(pt.length>5)z=bigins(B,pt);else{let C=B;for(let m of pt)C=extend(C,m);z=instance(C)};console.log(JSON.stringify(z))
});
