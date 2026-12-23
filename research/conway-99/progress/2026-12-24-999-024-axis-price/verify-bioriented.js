// node verify.js ; no external dependencies. All bitsets have at most 12 bits.
'use strict';
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error('mismatch '+JSON.stringify([a,b]));};
const size=Array(4096).fill(0); for(let m=1;m<size.length;m++)size[m]=size[m>>1]+(m&1);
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
const S5=perms([0,1,2,3,4]), pp5=[];for(let i=0;i<5;i++)for(let j=0;j<i;j++)pp5.push([j,i]);const pats5=[];
function arm5(ms,lo,d,c,k){if(ms.length==8){if(d.some(s=>s!=4))return;const key=ms.join(',');for(let p of S5){if(ms.map(z=>p.reduce((s,x,j)=>s+((z>>x&1)<<j),0)).sort(cmp).join(',')<key)return;}pats5.push(ms.slice());return;}
 for(let m=lo;m<32;m++){if(size[m]!=2&&size[m]!=3)continue;let tw=k+(size[m]==2);if(tw>4||ms.length+1-tw>4)continue;let nd=d.map((z,i)=>z+(m>>i&1)),nc=c.map((z,i)=>z+((m>>pp5[i][0]&m>>pp5[i][1])&1));if(nd.some(x=>x>4||x+7-ms.length<4)||nc.some(x=>x>2)||ms.some(k=>size[k&m]>2))continue;arm5([...ms,m],m,nd,nc,tw);}}
arm5([],1,[0,0,0,0,0],Array(10).fill(0),0);const T4=setsof(12,4).map(m=>bits(m,12)), s7=[0,1,2,3,4].map(k=>setsof(7,k)), picks=Array.from({length:128},(_,m)=>bits(m,7));
function bill(A,AT){let n=0,tot=0;for(const [p,q,r,s] of T4){let h=(1<<p)|(1<<q)|(1<<r)|(1<<s),un=A[p]|A[q]|A[r]|A[s];if(size[un]!=7)continue;let k=4095^un;let sites=bits(4095^h,12);if(sites.some(x=>size[A[x]&k]<2||size[A[x]&k]>3))continue;let X=sites.filter(x=>size[A[x]&k]==3),Y=bits(un,12).filter(y=>size[AT[y]&h]==2);n++;let val=0;for(let i of X)for(let j of Y)if(!(A[i]>>j&1)&&bits(AT[j]&~h,12).every(a=>!(A[a]&A[i]&~k)))val++;tot+=val;}
      return [n,tot];}
function census(a,b) {
  // Old hole: four rows and five columns; leftover: eight rows and seven columns.
  // a[i] is the five-bit old-column mask of new row i; b[j] is the old-row mask of new column j.
  const old=Array.from({length:4},(_,i)=>b.reduce((s,p,j)=>s+((p>>i&1)<<(j+5)),0));
  const ac=Array.from({length:5},(_,k)=>a.reduce((s,p,i)=>s+((p>>k&1)<<(i+4)),0));
  const need=b.map(v=>4-size[v]), done=Array(7).fill(0), cs=b.slice(), rows=[], hist=[0,0,0,0,0];
  let cnt=0,max=0,wmax=0;const cand=a.map(v=>s7[4-size[v]].filter(m=>old.every(z=>size[(z>>5)&m]<=2)));
  function rec(i) {
    if(i==8) {
      if(need.some((k,j)=>done[j]!=k))return;
      const A=[...old,...rows.map((r,j)=>(r<<5)|a[j])];
      const AT=Array.from({length:12},(_,j)=>A.reduce((z,r,i)=>z+((r>>j&1)<<i),0));let [n,tot]=bill(A,AT),[nr,rev]=bill(AT,A);tot+=rev;if(!n)throw Error("initial hole missing");hist[n]=(hist[n]||0)+1;cnt++;max=Math.max(max,n);wmax=Math.max(wmax,tot);return;
    }
    for(const m of cand[i]){
      if(rows.some((r,j)=>size[r&m]+size[a[i]&a[j]]>2))continue;
      const cols=picks[m]; let ok=true;
      for(const j of cols){
        if(done[j]>=need[j]||bits(a[i],5).some(k=>size[cs[j]&ac[k]]>=2)){ok=false;break;}
        if(cols.some(k=>k<j&&size[cs[j]&cs[k]]>=2)){ok=false;break;}
      }
      if(!ok)continue;
      rows.push(m);for(const j of cols){done[j]++;cs[j]|=1<<(i+4);}rec(i+1);
      rows.pop();for(const j of cols){done[j]--;cs[j]^=1<<(i+4);}
    }
  }
  rec(0);return [cnt,max,wmax,hist.slice(1)];
}

eq(pats5,[[3,3,12,12,21,22,25,26],[3,5,9,14,17,22,26,28],[3,10,12,13,17,21,22,26],[3,10,12,13,18,21,22,25],[3,10,13,14,17,21,22,24],[3,10,13,14,19,20,20,25],[10,11,12,13,17,18,21,22],[10,11,12,13,18,19,20,21]]);
const expect=[[51600,1,24,[51600,0,0,0]],[89856,2,26,[88992,864,0,0]],[80064,2,24,[78648,1416,0,0]],[82998,2,26,[81018,1980,0,0]],[82884,2,24,[80964,1920,0,0]],[63504,2,24,[62736,768,0,0]],[68484,2,26,[67428,1056,0,0]],[60528,2,26,[59376,1152,0,0]],[84264,2,40,[84096,168,0,0]],[155520,1,16,[155520,0,0,0]],[114636,2,36,[112896,1740,0,0]],[125784,2,36,[123624,2160,0,0]],[124212,2,40,[122040,2172,0,0]],[95208,2,36,[95040,168,0,0]],[92028,3,48,[90720,876,432,0]],[79932,3,48,[78624,444,864,0]],[112208,2,36,[112080,128,0,0]],[207936,1,32,[207936,0,0,0]],[156500,2,44,[155156,1344,0,0]],[171016,2,44,[169000,2016,0,0]],[169476,2,44,[167732,1744,0,0]],[128056,2,32,[127592,464,0,0]],[131212,2,32,[130060,1152,0,0]],[118832,2,36,[117472,1360,0,0]]];
const shard=+(process.argv[2]||0),total=+(process.argv[3]||1);let done=0;
for(let i=0;i<3;i++)for(let j=0;j<8;j++){
 const k=8*i+j;if(k%total!==shard)continue;
 const ans=census(pats5[j],pats[i]);eq(ans,expect[k]);done++;console.log(i,j,JSON.stringify(ans));
}
console.log('PASS',done,'of 24 ordered arm types, both orientations jointly billed');

