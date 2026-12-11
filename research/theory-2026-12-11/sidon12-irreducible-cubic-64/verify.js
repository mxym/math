/* #086: exact maximum 64 on geometrically irreducible plane cubics over F_64.
   Usage: node irreducible-cubic-sidon64-verify.js
   No dependencies, input, network, or nondeterministic operation.
   A fixed PRNG only chooses the order in which candidate disjoint zero-sum
   quadruples are found. Before any covered chart is counted as proved,
   the required certificate size, member points, four-distinct property,
   zero XOR, and cross-witness disjointness are all checked exactly.
   Geometric reduction of the family is in the accompanying proof. */

const ff=new Uint8Array(64*64);
function rawmul(x,y){ let z=0; while(y){if(y&1) z^=x;x<<=1;if(x&64) x^=67;y>>=1;}return z;}
for(let a=0;a<64;a++)for(let b=0;b<64;b++)ff[a*64+b]=rawmul(a,b);
const mul=(a,b)=>ff[(a<<6)|b];
const inv=new Uint8Array(64),S=Array.from({length:64},(_,i)=>mul(i,i));
for(let i=1;i<64;i++){for(let j=1;j<64;j++)if(mul(i,j)===1)inv[i]=j;if(inv[i]===0)throw Error("not a field");}
function tr(x){let t=x; for(let j=1;j<6;j++){x=S[x];t^=x;}return t;}
const repA=[0,Array.from({length:64},(_,i)=>i).find(x=>tr(x)===1)];
const lines=[];for(let i=0;i<3;i++)for(let j=0;j<(1<<(6*(2-i)));j++){
 const q=[0,0,0];q[i]=1;for(let k=i+1;k<3;k++)q[k]=(j>>(6*(k-i-1)))&63;
 lines.push([q,[0,1,2].filter(x=>x!==i)]);
}
if(lines.length!==4161)throw Error("line count");
const old=new Uint16Array(4096),used=new Uint8Array(82),P=new Uint16Array(82);
let gstate=267824491;
function shuffle(P,n){
 for(let i=n-1;i>0;i--){gstate=(Math.imul(gstate,1664525)+1013904223)>>>0;const j=gstate%(i+1);[P[i],P[j]]=[P[j],P[i]];}
}
function greedy(P,n,goal){
 old.fill(0);used.fill(0);
 const hit=[];
 for(let i=0;i<n;i++){
  if(used[i])continue;
  for(let j=0;j<i;j++)if(!used[j]){
   const d=P[i]^P[j],t=old[d];
   if(t){
    const k=(t>>7)-1,l=t&127;
    if(!used[k]&&!used[l]){
     if(i===k||j===k||j===l||i===l)throw Error("inconsistent pairs");
     used[i]=used[j]=used[k]=used[l]=1;
     hit.push([P[i],P[j],P[k],P[l]]);
     break;
    }
   }
   old[d]=((i+1)<<7)|j;
  }
  if(hit.length>=goal)return hit;
 }
 return hit;
}

const O=4096,tt=repA[1],cube=new Set();
for(let x=1;x<64;x++)cube.add(mul(x,S[x]));
if(cube.size!==21)throw Error("wrong number cubes");
const cubeCov=new Set(),cRep=[];
for(let c=1;c<64;c++)if(!cubeCov.has(c)){cRep.push(c);for(let d of cube)cubeCov.add(mul(c,d));}
if(cRep.length!==3||cubeCov.size!==63)throw Error("cubic scalar class");
function add(P,Q,a1,c,a2,b){
 if(P===O)return Q;if(Q===O)return P;
 const x=P>>6,y=P&63,w=Q>>6,z=Q&63;
 let m;
 if(x!==w){m=mul(y^z,inv[x^w]);}
 else{
  const d=mul(a1,x)^c;
  if(y!==z||!d)return O;
  m=mul(S[x]^b^mul(a1,y),inv[d]);
 }
 const t=S[m]^mul(a1,m)^a2^x^w;
 const s=mul(m^a1,t)^y^mul(m,x)^c;
 return (t<<6)|s;
}

const TARGET=64,tries=128;
const cases=[];
const Fcov=new Set(),Frep=[];
for(let f=1;f<64;f++)if(!Fcov.has(f)){
 Frep.push(f);for(let g=f;!Fcov.has(g);g=S[g])Fcov.add(g);
}
for(let a of repA)for(let d of Frep)cases.push([1,0,a,0,d]);
for(let c of cRep){
 const img=new Set;for(let s=0;s<64;s++)img.add(S[S[s]]^mul(c,s));
 const cov=new Set;for(let b=0;b<64;b++)if(!cov.has(b)){
  for(let s of img)cov.add(b^s);
  for(let d of [0,mul(S[c],tt)])cases.push([0,c,0,b,d]);
 }
}
if(cases.length!==38||Fcov.size!==63)throw Error("compact curve cover");
let totalFail=0, failHist={}, testMin={};
let curves=[0,0],models=[0,0],chart=[0,0],byN=[{},{}],attempts=[{},{}],byCurve=[],fail=[],pic={};
let projQ=[];
for(let [a1,c,a2,b,d] of cases){
 const Q=[O];
 for(let x=0;x<64;x++)for(let y=0;y<64;y++){
  if((S[y]^mul(mul(a1,x)^c,y))===(mul(x,S[x])^mul(a2,S[x])^mul(b,x)^d))Q.push((x<<6)|y);
 }
 if(Q.length>81)throw Error("Hasse sanity check");
 if(Q.length<=TARGET)continue;
 const ty=a1?0:1;
 curves[ty]++;
 const set=new Set(Q);
 const trip=new Set();
 for(let P of Q){
  const D=add(P,P,a1,c,a2,b),T=add(D,P,a1,c,a2,b);
  if(!set.has(D)||!set.has(T))throw Error("group law escapes curve");
  trip.add(T);
 }
 const cover=new Set(),reps=[];
 for(let P of Q)if(!cover.has(P)){
  reps.push(P);for(let T of trip){const s=add(P,T,a1,c,a2,b);if(!set.has(s)||cover.has(s))throw Error("wrong subgroups");cover.add(s);}
 }
 if(cover.size!==Q.length||reps.length*trip.size!==Q.length||![1,3,9].includes(reps.length))throw Error("pic chart coverage");
 const pc=a1+":"+Q.length+":"+reps.length;pic[pc]=(pic[pc]||0)+1;
 const fail0=fail.length,num0=chart[ty];
 for(let J of reps){
  models[ty]++;
  projQ=[];
  if(J===O)for(let P of Q)projQ.push(P===O?[0,1,0]:[P>>6,P&63,1]);
  else{
   const xp=J>>6,yp=J&63,yn=yp^mul(a1,xp)^c;
   // |2O+J|, basis (x,(y+y(-J))/(x+x(J)),1).
   for(let P of Q){
    if(P===O){projQ.push([1,0,0]);continue;}
    if(P===J){projQ.push([0,1,0]);continue;}
    const x=P>>6,y=P&63;
    const t=x===xp ? mul(S[x]^b^mul(a1,y),inv[mul(a1,x)^c]) : mul(y^yn,inv[x^xp]);
    if(x===xp&&y!==yn)throw Error("wrong inverse point");
    const g=b^mul(a1,yn)^mul(a2,xp)^S[xp];
    const fv=mul(x^xp,S[t])^mul(mul(a1,x)^c,t)^S[x]^mul(a2^xp,x)^g;
    if(fv!==0)throw Error("degree-3 model calculation");
    projQ.push([x,t,1]);
   }
   const g=b^mul(a1,yn)^mul(a2,xp)^S[xp];
   let ncheck=2;
   for(let x=0;x<64;x++)for(let t=0;t<64;t++){
    if((mul(x^xp,S[t])^mul(mul(a1,x)^c,t)^S[x]^mul(a2^xp,x)^g)===0)ncheck++;
   }
   if(ncheck!==Q.length||new Set(projQ.map(z=>z.join(','))).size!==Q.length)throw Error("incomplete geometric chart");
  }
  for(let [l,[i,j]] of lines){
   let n=0;
   for(let z of projQ){
    const r=mul(l[0],z[0])^mul(l[1],z[1])^mul(l[2],z[2]);
    if(r!==0)P[n++]=(mul(z[i],inv[r])<<6)|mul(z[j],inv[r]);
   }
   if(n<=TARGET)continue;
   chart[ty]++;byN[ty][n]=(byN[ty][n]||0)+1;
   let best=[];
   for(let t=0;t<tries;t++){
    if(t)shuffle(P,n);
    const hit=greedy(P,n,n-TARGET);
    if(hit.length>best.length)best=hit;
    if(best.length>=n-TARGET){attempts[ty][t]=(attempts[ty][t]||0)+1;break;}
   }
   if(best.length<n-TARGET){totalFail++;let q=[ty,n,best.length].join('/');failHist[q]=(failHist[q]||0)+1;if(fail.length<1000)fail.push({a1,c,a2,b,d,J,l,n,packing:best.length,points:Array.from(P.slice(0,n))});}
   else{
    const pts=new Set(P.slice(0,n)),u=new Set;
    for(let e of best){
     if(e.length!==4||e.reduce((x,y)=>x^y,0))throw Error("wrong witness");
     for(let x of e){if(!pts.has(x)||u.has(x))throw Error("bad witness membership");u.add(x);}
    }
   }
  }
 }
 byCurve.push([a1,c,a2,b,d,Q.length,reps.length,chart[ty]-num0,fail.length-fail0]);
}

if(totalFail!==0||fail.length)throw Error("Missing smooth witnesses: "+JSON.stringify(fail));
if(curves.join(',')!=="13,9"||models.join(',')!=="29,17"||chart.join(',')!=="116119,53835")
 throw Error("unexpected smooth counts");
const smooth={curves,models,chart,byN,attempts,pic,byCurve};

const gamma=Array.from({length:63},(_,i)=>i+1).find(g=>S.every((v,x)=>(v^mul(g,x)^1)!==0));
if(gamma!==2)throw Error("anisotropy");
const forms=[];
for(let x=0;x<64;x++)forms.push([0,x,1]); // cusp Q=X^2, C=Y^2(aX+Y)
for(let x=0;x<64;x++)forms.push([1,1,x]); // nonsplit node Q=X^2+gammaXY+Y^2
forms.push([1,0,1]);
const stats=Array.from({length:2},()=>({models:0,charts:0,pointCounts:{},attempts:{}}));let sinFail=[];
const dirs=Array.from({length:64},(_,i)=>[1,i]);dirs.push([0,1]);
for(let [ty,a,b] of forms){
 const qq=(x,y)=>ty?S[x]^mul(gamma,mul(x,y))^S[y]:S[x];
 const cc=(x,y)=>mul(S[y],mul(a,x)^mul(b,y));
 const R=[[0,0,1]],R0=[[0,0,1]];
 for(let [x,y] of dirs){
  const q=qq(x,y),c=cc(x,y);
  if(q===0){if(c===0)throw Error("rational component");continue;}
  R.push([x,y,mul(c,inv[q])]);
 }
 for(let [x,y] of dirs)for(let z=0;z<64;z++)if((mul(z,qq(x,y))^cc(x,y))===0)R0.push([x,y,z]);
 if(JSON.stringify(R)!==JSON.stringify(R0)||R.length!==(ty?66:65))throw Error("point count");
 let st=stats[ty];st.models++;
 for(let [l,[i,j]] of lines){
  let n=0;
  for(let z of R){
   const r=mul(l[0],z[0])^mul(l[1],z[1])^mul(l[2],z[2]);
   if(r!==0)P[n++]=(mul(z[i],inv[r])<<6)|mul(z[j],inv[r]);
  }
  if(n<=TARGET)continue;
  st.charts++;st.pointCounts[n]=(st.pointCounts[n]||0)+1;
  let best=[];
  for(let t=0;t<64;t++){
   if(t)shuffle(P,n);
   const hit=greedy(P,n,n-TARGET);
   if(hit.length>best.length)best=hit;
   if(best.length>=n-TARGET){st.attempts[t]=(st.attempts[t]||0)+1;break;}
  }
  if(best.length<n-TARGET)sinFail.push({ty,a,b,l,n,points:Array.from(P.slice(0,n))});
  else{
   const pts=new Set(P.slice(0,n)),u=new Set;
   for(let e of best){
    if(e.length!==4||e.reduce((x,y)=>x^y,0))throw Error("wrong witness");
    for(let x of e){if(!pts.has(x)||u.has(x))throw Error("bad witness membership");u.add(x);}
   }
  }
 }
}
const gold=Array.from({length:64},(_,t)=>(S[t]<<6)|mul(t,S[t]));
const d=new Set();
for(let i=0;i<gold.length;i++)for(let j=0;j<i;j++){const x=gold[i]^gold[j];if(!x||d.has(x))throw Error("invalid Gold positive control");d.add(x);}

if(sinFail.length)throw Error("Missing singular witnesses: "+JSON.stringify(sinFail));
if(stats.map(s=>s.models).join(',')!=="64,65"||stats.map(s=>s.charts).join(',')!=="87360,218400")
 throw Error("unexpected singular counts");
const maximumAttempts=smooth.attempts.map(x=>1+Math.max(...Object.keys(x).map(Number)));
const totalCharts=chart.reduce((a,b)=>a+b,0)+stats.reduce((a,b)=>a+b.charts,0);
console.log(JSON.stringify({target:TARGET,coveredCharts:totalCharts,smooth,singular:stats,maximumAttempts,failures:0,
   Gold64:{points:gold.length,distinctPairSums:d.size}},null,2));
