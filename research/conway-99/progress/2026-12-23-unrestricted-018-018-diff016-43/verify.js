function pc(x){let c=0;while(x){x&=x-1;c++}return c}
const V=Array.from({length:16},(_,i)=>i),I=V.slice(0,8),T=Array.from({length:256},(_,i)=>i);
const N0=(()=>{let col=[53,77,83,106,154,166,169,212];return [...I.map(i=>col.reduce((s,m,j)=>s+((m>>i&1)<<(j+8)),0)),...col]})();
function auts(){let ans=[];function each(a,us){if(a.length===8){let r=T.map(m=>a.reduce((s,x,i)=>s+((m>>i&1)<<x),0)),cc=N0.slice(8).map(m=>N0.slice(8).indexOf(r[m]));if(cc.some(x=>x<0))return;ans.push([r,T.map(m=>cc.reduce((s,x,i)=>s+((m>>i&1)<<x),0))]);return}for(let i of I)if(!(us>>i&1))each([...a,i],us|1<<i)}each([],0);return ans}
function parts(){
const N=N0,aut=auts();let all=[],stats=[0,0,0,0];
for(let a of T)for(let b of T){let aa=pc(a),bb=pc(b);if(aa+bb!==8||aa<3||aa>5)continue;stats[0]++;let A=a,Ap=a^255,B=b<<8,Bp=(b^255)<<8, s=9-aa,d=9-bb;
if(aut.some(([g,h])=>256*g[a]+h[b]<256*a+b))continue;stats[1]++;
let deg=(i,m)=>pc(N[i]&m),ec=I.reduce((j,i)=>j+(A>>i&1)*deg(i,B),0),w=V.map(i=>4-deg(i, (A>>i&1)?B:(Ap>>i&1)?Bp:(B>>i&1)?A:Ap));
if(w.some(k=>!k)||ec<7||ec>12)continue;stats[2]++;
// Need one C zero; at most two height on the others
if(4*bb-ec>2*(s-1)||4*aa-ec>2*d)continue;
all.push({a,b,s,d,ec,w});stats[3]++}
return {all,stats,aut:aut.length}}function masklists(o,want=0,collect=true){let {a,b,s,d,ec,w}=o;const A=a,Ap=a^255,B=b<<8,Bp=(b^255)<<8;
function masks(V1,V2,remC,needed,marked){let Vx=V.filter(i=>((V1|V2)>>i)&1),R=[...needed];
let M=[];for(let v=V1|V2;;v=(v-1)&(V1|V2)){let t=pc(v&V1);if(t===pc(v&V2)&&t<=2&&V.every(i=>pc(v&N0[i])+(v>>i&1)<=2))M.push(v);if(v===0)break}M.sort((x,y)=>x-y);
let prior=[],ls=[],count=0;function go(k,lo){if(k===0){if(Vx.every(i=>!R[i])){count++;if(collect)ls.push([...prior])}return}for(let u=lo,l=M.length;u<l;u++){let z=M[u];if(Vx.some(i=>R[i]-(z>>i&1)<0||R[i]-(z>>i&1)>=k))continue;
if(prior.some(m=>pc(m&z)>2))continue;let Z=Vx.filter(i=>z>>i&1);if(Z.some((i,j)=>Z.slice(j+1).some(k=>pc(N0[i]&N0[k])+(N0[i]>>k&1)+1+prior.filter(m=>(m>>i&1)&&(m>>k&1)).length>2)))continue;
for(let i of Z)R[i]--;prior.push(z);go(k-1,u);prior.pop();for(let i of Z)R[i]++}}
if(marked){prior.push(0);go(remC-1,0)}else go(remC,0);
return collect?ls:count}
return [masks(Ap,B,s,w,true),masks(A,Bp,d,w,false)]}function complete(o,cb){const [CL,DL]=masklists(o),{s,d}=o;let v=[0,0,0],max=0;let Z=Array.from({length:(1<<d)},(_,i)=>i),Dind=Array.from({length:d},(_,i)=>i);
const check=X=>X.every((n,i)=>X.slice(i+1).every((m,j)=>pc(n&m)+(n>>(i+j+1)&1)<=2));
for(let C of CL)for(let D of DL){v[0]++;const R=[...N0,...C,...D];for(let [j,m]of [...C,...D].entries())for(let i of V)if(m>>i&1)R[i]|=1<<(16+j);if(!check(R))continue;v[1]++;
 const r=C.map(m=>4-pc(m)/2),c=D.map(m=>4-pc(m)/2);
 function add(j){if(j===s){cb(o,C,D,R,v[2]++);return}for(let t of Z)if(pc(t)===r[j]&&c.every((y,k)=>y-(t>>k&1)>=0&&y-(t>>k&1)<s-j)){
 let h=Dind.filter(k=>t>>k&1);R[16+j]|=t<<(16+s);for(let k of h){R[16+s+k]|=1<<(16+j);c[k]--}if(check(R))add(j+1);R[16+j]^=t<<(16+s);for(let k of h){R[16+s+k]^=1<<(16+j);c[k]++}}}add(0);
}return v}
const assert=require('node:assert/strict');const {all}=parts(),aut=auts(),G={};
for(let id of [234,241]){const o=all[id],w=new Set,wn=new Set;complete(o,(_,c,d,R)=>{const C=c.filter(m=>pc(m)===4),D=d.filter(m=>pc(m)===4);assert.equal(C.length,1);assert(D.length<=1);w.add(C[0]);if(D.length)wn.add(D[0])});assert(w.size===1&&wn.size===1);let x=[...w][0],y=[...wn][0];let cap=V.map(i=>2-(x>>i&1)-pc(N0[i]&x));assert(I.reduce((t,i)=>t+(o.a>>i&1)*cap[i],0)===3);for(let [g,h]of aut){let a=g[o.a],b=h[o.b],k=256*a+b,u=Math.min(k,65535-k),t=m=>g[m&255]+256*h[m>>8];(G[u]||=new Map).set(k,[t(x),t(y)])}}
assert.equal(Object.keys(G).length,8);let sets=[];for(let v of Object.values(G)){assert(v.size===2);const [[x,y],[x1,y1]]=[...v.values()];assert(x===y1&&y===x1);sets.push([x,y])}
const pos=I.flatMap(i=>I.slice(i+1).filter(j=>pc(N0[i]&N0[j])===1).map(j=>(1<<i)+(1<<j))),neg=I.flatMap(i=>I.slice(i+1).filter(j=>pc(N0[8+i]&N0[8+j])===1).map(j=>(1<<i)+(1<<j)));assert(pos.length===8&&neg.length===8);
let nt=0,n=0,nf=0,maxAll=0,best=0,h={};
function walk(i,used,W){if(i<8){for(let j of I)if(!(used>>j&1))walk(i+1,used|1<<j,[...W,pos[i]+256*neg[j]]);return}nt++;
 if(W.some(m=>V.some(i=>pc(N0[i]&m)+(m>>i&1)>2))||W.some((m,i)=>W.slice(i+1).some(z=>pc(m&z)>2)))return;
 for(let i of V)for(let j of V.slice(i+1))if(W.filter(m=>(m>>i&1)&&(m>>j&1)).length+pc(N0[i]&N0[j])+(N0[i]>>j&1)>2)return;n++;
 let cap=sets.reduce((s,ls)=>s+[0,3,11][ls.filter(m=>W.includes(m)).length],0);maxAll=Math.max(maxAll,cap);
 let par=I.slice();function root(j){while(par[j]!==j)j=par[j];return j}for(let i of I)for(let j of I.slice(i+1))if(pc(W[i]&W[j])===2){let k=root(i),l=root(j);if(k===l)return; par[k]=l}
 nf++;best=Math.max(best,cap);h[cap]=(h[cap]||0)+1}
walk(0,0,[]);assert.deepEqual([nt,n,nf,maxAll,best],[40320,1820,1816,44,33]);console.log('PASS: 8 actual e11 splits; 40320 H2 bijections; 1820 codegree boards; 1816 forests; e11<=33, e12<=10, total<=43 per line.',h)