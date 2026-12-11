"use strict";
const need=(s,m)=>{if(!s)throw new Error(m)};
// Original CodeTables [82,68,6] matrix, column j as bit j of each row.
const G=["15bea0000000000000001","81a20000000000000002","1f3e20000000000000004","2a30a0000000000000008","3baca0000000000000010","1306a0000000000000020","20b620000000000000040","13220000000000000080","231ea0000000000000100","3482a0000000000000200","23a0a0000000000000400","26b020000000000000800","3e0820000000000001000","2a82a0000000000002000","42ea0000000000004000","20b8a0000000000008000","eaca0000000000010000","1018a0000000000020000","2f9ca0000000000040000","bb620000000000080000","d1020000000000100000","2a2c20000000000200000","1c3420000000000400000","1f28a0000000000800000","488a0000000001000000","e0420000000002000000","378c20000000004000000","253820000000008000000","2cae20000000010000000","1f12a0000000020000000","3d8620000000040000000","1a0aa0000000080000000","b90a0000000100000000","1ab2a0000000200000000","169420000000400000000","2a6a0000000800000000","412a0000001000000000","896a0000002000000000","3b9e20000004000000000","1ca820000008000000000","39b0a0000010000000000","3626a0000020000000000","3aa020000040000000000","39c20000080000000000","68e20000100000000000","faa20000200000000000","3fb420000400000000000","271220000800000000000","2d2aa0001000000000000","308ca0002000000000000","352420004000000000000","90ea0008000000000000","332e20010000000000000","118220020000000000000","98820040000000000000","392220080000000000000","351ca0100000000000000","2ebaa0200000000000000","2804a0400000000000000","3c9c20800000000000000","1120a1000000000000000","330022000000000000000","123a24000000000000000","301228000000000000000","2494b0000000000000000","b4c0000000000000000","128b00000000000000000","2dc000000000000000000"];
const T=G.map(x=>BigInt("0x"+x)), piv=[], F=[];
let rank=0;
for(let j=0;j<82;j++){
 const b=1n<<BigInt(j),i=T.findIndex((r,k)=>k>=rank&&!!(r&b));
 if(i<0){F.push(j);continue;}
 [T[i],T[rank]]=[T[rank],T[i]];
 for(let k=0;k<T.length;k++)if(k!==rank&&(T[k]&b))T[k]^=T[rank];
 piv.push(j);rank++;
}
need(rank===68&&F.length===14,"rank");
const C=Array(82).fill(0);
for(let i=0;i<F.length;i++){const b=1n<<BigInt(F[i]);C[F[i]]=1<<i;for(let j=0;j<rank;j++)if(T[j]&b)C[piv[j]]|=1<<i;}
const parity=x=>{let s=0;while(x){x&=x-1;s^=1;}return s;};
need(C.every(x=>parity(x)===1),"even code");
const S=C.map(x=>(x^C[0])&8191), E=Array.from({length:8192},()=>[]);
need(new Set(S).size===82&&S.filter(x=>x%2===0).length===66,"size");
for(let i=0;i<82;i++)for(let j=0;j<i;j++){
 E[S[i]^S[j]].push([i,j]);
 for(let k=0;k<j;k++)for(let l=0;l<k;l++)E[S[i]^S[j]^S[k]^S[l]].push([i,j,k,l]);
}
need(!E[0].length,"unprojected Sidon");
const stat={},bad=[]; let pairDirections=0, minGroup=82,maxGroup=0;
let evenMinN=0,evenMinD=1,oddMax=0,iterMax=0;
const M=2**24;
for(let g=1;g<8192;g++){
 const es=E[g];
 if(!(g&1)){
   const deg=new Int16Array(82),loads=new Int32Array(82);
   for(const e of es)for(const i of e)deg[i]++;
   let N=0;for(const e of es){const w=Math.floor(1e6/Math.max(...e.map(i=>deg[i])));N+=w;for(const i of e)loads[i]+=w;}
   const D=Math.max(...loads);if(!evenMinN||N*evenMinD<evenMinN*D){evenMinN=N;evenMinD=D;}
   if(N<=16*D)bad.push([g,'even',N,D]); continue;
 }
 const zz=Array.from({length:82},()=>[]),ww=Array.from({length:82},()=>[]);let fix=-1,fi=-1;const load=new Float64Array(82),prev=new Float64Array(82);
 for(const e of es){const os=e.filter(i=>S[i]&1);if(os.length!==1)continue;let i=os[0];if(e.length===2){if(fix>=0)throw Error('two pairs');fix=e.find(j=>j!==i);fi=i;}else zz[i].push(e.filter(j=>j!==i));}
 if(fix>=0)pairDirections++;
 const os=S.map((x,i)=>(x&1)&&i!==fi?i:-1).filter(i=>i>=0);
 for(const i of os){ zz[i]=zz[i].filter(e=>!e.includes(fix)); ww[i]=zz[i].map(()=>1);
   minGroup=Math.min(minGroup, zz[i].length); maxGroup=Math.max(maxGroup, zz[i].length);
 }
 function check(){
  load.fill(0);if(fix>=0)load[fix]=M;
  for(const i of os){const w=ww[i],m=w.reduce((a,b)=>a+b,0);if(!m)throw Error('empty');let rem=M;
   for(let j=0;j<w.length;j++){const q=j===w.length-1?rem:Number(BigInt(M)*BigInt(w[j])/BigInt(m));rem-=q;for(const k of zz[i][j])load[k]+=q;}
  }
  return Math.max(...load.map((v,i)=>i===fix?0:v));
 }
 let v=check(),it=0;
 while(v>=M&&it<1){
  for(let i=0;i<82;i++)prev[i]=i===fix?0:Math.max(0,load[i]-(M*15/16));
  for(const i of os)for(let j=0;j<zz[i].length;j++)ww[i][j]=Math.max(1,M-zz[i][j].reduce((a,x)=>a+prev[x],0));
  v=check();it++;
 }
 if(v>=M)bad.push([g,'odd',v,it]);
 oddMax=Math.max(oddMax,v);iterMax=Math.max(iterMax,it);stat[it]=(stat[it]||0)+1;
}
need(bad.length===0,JSON.stringify(bad.slice(0,10)));
need(evenMinN===16704103&&evenMinD===1000000&&oddMax===16764202&&pairDirections===1056&&stat[0]===1276&&stat[1]===2820&&minGroup===9&&maxGroup===13,"audit totals");
console.log('PASS even: 4095 directions; minimum weight ratio',evenMinN,evenMinD);
console.log('PASS odd: 4096 directions; adjusted/unadjusted',stat[1],stat[0],'; max even load',oddMax,'of',M,'; pair directions',pairDirections,'; group size range',minGroup,maxGroup);
const Y=[3813,1810,1187,3217,2912,742,2119,2851,2697,4046,3752,427];
function fieldMul(a,b){let c=0;while(b){if(b&1)c^=a;b>>>=1;a<<=1;if(a&4096)a^=0x1053;}return c;}
function fieldPow(a,n){let b=1;while(n){if(n&1)b=fieldMul(a,b);a=fieldMul(a,a);n>>>=1;}return b;}
for(let a=1;a<4096;a++)need(fieldPow(a,4095)===1,"zero divisor");
const already=new Set(S.filter(x=>!(x&1)).map(x=>x>>>1));
let K=[0], J=[0];
for(let i=0;i<12;i++){const a=fieldPow(14,i);K=K.concat(K.map(x=>x^a));J=J.concat(J.map(x=>x^Y[i]));}
need(new Set(K).size===4096&&new Set(J).size===4096,"normalizing basis");
for(let i=0;i<4096;i++)need(already.has(J[i])===(K[i]===0||fieldPow(K[i],65)===1),"norm-one equivalence");
console.log("PASS S0 is exactly linearly equivalent to zero plus the norm-one subgroup");
