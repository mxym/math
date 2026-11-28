// Portable, exact binary certificate. Run with Node.js; no dependencies.

const pe=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]], q=a=>((a&1)*((a>>>5)&1)^((a>>>1)&1)*((a>>>4)&1)^((a>>>2)&1)*((a>>>3)&1));
const beta=(a,b)=>q(a)^q(b)^q(a^b), pack=(a,b,c,d)=>a|(b<<6)|(c<<12)|(d<<18);
const As=Array.from({length:64},(_,i)=>i).filter(q), bad=Array.from({length:63},(_,i)=>i+1).filter(x=>!q(x));
const reps=[], seen=new Uint8Array(1<<24);
const s=As.map(a=>Array.from({length:64},(_,x)=>x^(beta(a,x)?a:0)));
let total=0;
for(const a of As) for(const b of As) if(a!==b)
 for(const c of As) if(c!==a&&c!==b) for(const d of As) if(d!==a&&d!==b&&d!==c) {
 const u=pack(a,b,c,d); if(seen[u]) continue;
 reps.push([a,b,c,d]);const pending=[u];seen[u]=1;
 for(let i=0;i<pending.length;++i) {
   const t=pending[i],x=t&63,y=t>>>6&63,z=t>>>12&63,w=t>>>18;
   for(const p of s){const v=pack(p[x],p[y],p[z],p[w]);if(!seen[v]){seen[v]=1;pending.push(v);}}
 }
 total+=pending.length;
}

const contr=Array.from({length:8},(_,v)=>{
 const labs=[0,...[1,2,3].filter(j=>v>>>(j-1)&1)];const c=Array(64);
 for(const a of As){const r=new Uint16Array(16);
  for(const i of labs)for(const j of labs)for(let h=0;h<6;++h) if(a>>>h&1){
   const [s,t]=pe[h];r[4*i+s]^=1<<(4*j+t);r[4*i+t]^=1<<(4*j+s);}
  c[a]=r;
 }return c;
});
const badlo=new Int32Array(64),badhi=new Int32Array(64);
for(const a of As)for(let i=0;i<bad.length;++i)if(!beta(a,bad[i])) {
 if(i<32)badlo[a]|=1<<i; else badhi[a]|=1<<(i-32);
}
const pairRows=(i,j)=>{
 const r=new Uint16Array(28*28*16),vals=new Uint8Array(28*28),lo=new Int32Array(28*28),hi=new Int32Array(28*28);
 let p=0;
 for(const a of As)for(const b of As){vals[p]=a^b;lo[p]=badlo[a]&badlo[b];hi[p]=badhi[a]&badhi[b];
  for(let t=0;t<16;++t)r[p*16+t]=contr[i][a][t]^contr[j][b][t];++p;
 }return {r,vals,lo,hi};
};
const fixRows=[new Uint16Array(16),new Uint16Array(16)];
const piv=new Uint16Array(16);
let checks=0,lowRank=0,lowest=[];
for(const fixed of [[0,1,2,3],[0,1,2,4]]){
 const rem=[0,1,2,3,4,5,6,7].filter(x=>!fixed.includes(x)),C=pairRows(rem[0],rem[1]),D=pairRows(rem[2],rem[3]);
 for(const aa of reps){
  fixRows[0].fill(0);let val=0,lo=-1,hi=-1;
  aa.forEach((a,i)=>{for(let j=0;j<16;++j)fixRows[0][j]^=contr[fixed[i]][a][j];val^=a;lo&=badlo[a];hi&=badhi[a]});
  for(let i=0;i<784;++i){
   const vv=val^C.vals[i], vl=lo&C.lo[i], vh=hi&C.hi[i];
   for(let j=0;j<16;++j)fixRows[1][j]=fixRows[0][j]^C.r[i*16+j];
   for(let k=0;k<784;++k){
    if(!(vv^D.vals[k]) || ((vl&D.lo[k])|(vh&D.hi[k]))) continue;
    ++checks;
    piv.fill(0);let rank=0;
    for(let j=0;j<16&&rank<8;++j){
     let x=fixRows[1][j]^D.r[k*16+j];
     while(x){const y=31-Math.clz32(x);if(!piv[y]){piv[y]=x;++rank;break;}x^=piv[y];}
    }
    if(rank<8) {
     ++lowRank;
     if(lowest.length<10) {
      const A=Array(8);fixed.forEach((v,j)=>A[v]=aa[j]);
      const bb=[As[Math.floor(i/28)],As[i%28],As[Math.floor(k/28)],As[k%28]];
      rem.forEach((v,j)=>A[v]=bb[j]);lowest.push({rank,A});
     }
    }
   }
  }
 }
}
if (reps.length!==70 || total!==491400 || checks!==82411584 || lowRank!==0)
  throw new Error(JSON.stringify({reps:reps.length,total,checks,lowRank,lowest}));
const witness=[28,15,33,28,60,28,28,28];
if (witness.reduce((a,b)=>a^b,0)!==14 ||
    bad.some(b=>witness.every(a=>!beta(a,b))) ||
    JSON.stringify(Array.from({length:64},(_,i)=>i).filter(b=>witness.every(a=>!beta(a,b))))!==JSON.stringify([0,12,22,26]))
  throw new Error("invalid rank-eight witness");
const rows=new Uint16Array(16);
for(let v=0;v<8;++v)for(let i=0;i<16;++i)rows[i]^=contr[v][witness[v]][i];
let wr=0;piv.fill(0);
for(let x of rows)while(x){const i=31-Math.clz32(x);if(piv[i])x^=piv[i];else{piv[i]=x;++wr;break;}}
if (wr!==8) throw new Error("witness rank "+wr);
console.log(JSON.stringify({orderedQuadrupleOrbits:reps.length,orderedQuadruples:total,
                            admissibleCoverChecks:checks,rankBelowEight:lowRank,witnessRank:wr}));
