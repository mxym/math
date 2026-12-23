// node verify.js ; no external dependencies. All bitsets have at most 11 bits.
'use strict';
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error('mismatch '+JSON.stringify([a,b]));};
const size=Array(2048).fill(0); for(let m=1;m<size.length;m++)size[m]=size[m>>1]+(m&1);
const bits=(m,k)=>Array.from({length:k},(_,i)=>i).filter(i=>m>>i&1);
const setsof=(n,k)=>Array.from({length:1<<n},(_,i)=>i).filter(i=>size[i]==k);
const perms=a=>!a.length?[[]]:a.flatMap(k=>perms(a.filter(x=>x!=k)).map(p=>[k,...p]));
const s4=perms([0,1,2,3]), cmp=(x,y)=>x-y;
const pairs4=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]];
const pats=[];
function half(m,start,degree,dual) {
  if(m.length==7){
    if(degree.some(k=>k!=4))return;
    const key=m.join(',');
    if(s4.some(p=>m.map(z=>p.reduce((s,x,i)=>s+((z>>x&1)<<i),0)).sort(cmp).join(',')<key))return;
    pats.push(m.slice()); return;
  }
  for(let x=start;x<16;x++) {
    const d=degree.map((v,j)=>v+(x>>j&1)),c=dual.map((v,j)=>v+((x>>pairs4[j][0]&x>>pairs4[j][1])&1));
    if(d.some(v=>v>4||v+(6-m.length)<4)||c.some(v=>v>2))continue;
    half([...m,x],x,d,c);
  }
}
half([],1,[0,0,0,0],Array(6).fill(0));
eq(pats,[[1,6,7,10,11,12,13],[3,5,6,9,10,12,15],[3,5,6,10,11,12,13]]);
const T4=setsof(11,4).map(m=>bits(m,11)), s7=[0,1,2,3,4].map(k=>setsof(7,k)), picks=Array.from({length:128},(_,m)=>bits(m,7));
function census(a,b) {
  // Old=the two groups of four, new=the two groups of seven.
  // a[i] is the four-bit old-column mask of new row i; b[j] is the old-row mask of new column j.
  const old=Array.from({length:4},(_,i)=>b.reduce((s,p,j)=>s+((p>>i&1)<<(j+4)),0));
  const ac=Array.from({length:4},(_,k)=>a.reduce((s,p,i)=>s+((p>>k&1)<<(i+4)),0));
  const need=b.map(v=>4-size[v]), done=Array(7).fill(0), cs=b.slice(), rows=[], hist=[0,0,0,0,0];
  let max=0, sample=null;const cand=a.map(v=>s7[4-size[v]].filter(m=>old.every(z=>size[(z>>4)&m]<=2)));
  function rec(i) {
    if(i==7) {
      if(need.some((k,j)=>done[j]!=k))return;
      const A=[...old,...rows.map((r,j)=>(r<<4)|a[j])];
      let n=0,val=0,slots=[];const AT=Array.from({length:11},(_,j)=>A.reduce((s,v,i)=>s+((v>>j&1)<<i),0));for(const [p,q,r,s] of T4){let un=A[p]|A[q]|A[r]|A[s];if(size[un]!=7)continue;n++;let h=(1<<p)|(1<<q)|(1<<r)|(1<<s), k=2047^un;const X=bits(2047^h,11).filter(i=>size[A[i]&k]==2),Y=bits(2047^k,11).filter(j=>size[AT[j]&h]==2);let poss=(i,j)=>!(A[i]>>j&1)&&bits(AT[j]&~h,11).every(u=>!(A[u]&A[i]&~k));let degX=X.map(i=>Y.filter(j=>poss(i,j)).length),degY=Y.map(j=>X.filter(i=>poss(i,j)).length);let res=Math.min(degX.reduce((s,d)=>s+Math.min(d,4),0),degY.reduce((s,d)=>s+Math.min(d,4),0));val+=res;slots.push([res,X.length,Y.length]);}if(val>max){max=val;sample=[A,slots];}
      if(n<1||n>4)throw Error('unexpected holes: '+n);
      hist[n]++; return;
    }
    for(const m of cand[i]){
      if(rows.some((r,j)=>size[r&m]+size[a[i]&a[j]]>2))continue;
      const cols=picks[m]; let ok=true;
      for(const j of cols){
        if(done[j]>=need[j]||bits(a[i],4).some(k=>size[cs[j]&ac[k]]>=2)){ok=false;break;}
        if(cols.some(k=>k<j&&size[cs[j]&cs[k]]>=2)){ok=false;break;}
      }
      if(!ok)continue;
      rows.push(m);for(const j of cols){done[j]++;cs[j]|=1<<(i+4);}rec(i+1);
      rows.pop();for(const j of cols){done[j]--;cs[j]^=1<<(i+4);}
    }
  }
  rec(0);return [hist.slice(1),max,sample];
}
const expect=[[13032,3780,0,108],[18432,3240,144,0],[23772,1680,72,0],[43854,0,6624,576],[37164,5472,288,0],[50360,3344,240,0]];
const expMax=[54,36,42,54,42,44];let k=0;for(let i=0;i<3;i++)for(let j=i;j<3;j++){const h=census(pats[i],pats[j]);eq(h[0],expect[k]);eq(h[1],expMax[k++]);console.log(i,j,h[0],h[1]);}console.log('PASS');

