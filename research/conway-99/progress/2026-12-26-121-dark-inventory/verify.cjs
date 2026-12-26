// Physical dark-deck theorem for genuine 121 receipts on one physical square.
// Zhang, Yongxian. Run node verify.cjs. No external modules.
const R=[[0,0],[0,1],[0,2],[0,3],[0,4]],n=[2,1,4,4,40],lim=[2,1,4,4],m=Array.from({length:5},()=>Array(5).fill(0));
const lo=[[0,1,2,0,0],[2,0,0,0,0],[1,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0]];
const hi=[[0,1,2,0,10],[2,0,0,2,10],[1,0,0,1,10],[0,1,1,0,10],[2,1,2,2,10]];
function good(a,b){
 let C=new Int8Array(256),d=new Int8Array(16);function arc(s,t,l,h){if(l>h)throw Error("lb");C[s*16+t]+=h-l;d[s]-=l;d[t]+=l}
 for(let i=0;i<5;i++){arc(i==2||i==3?11:0,i+1,lo[a][i],hi[a][i]);arc(i+6,i==2||i==3?12:13,lo[b][i],hi[b][i])}
 arc(0,11,0,a==2||a==3?1:2);arc(12,13,0,b==2||b==3?1:2);
 for(let i=0;i<5;i++)for(let j=0;j<5;j++)if(m[i][j])arc(i+1,j+6,0,m[i][j]-(a==i&&b==j));
 arc(13,0,6,10);let need=0;
 for(let i=0;i<14;i++)if(d[i]>0){C[14*16+i]=d[i];need+=d[i]}else if(d[i]<0)C[i*16+15]=-d[i];
 let st=new Int8Array(16),pr=new Int8Array(16);while(need){pr.fill(-1);pr[14]=14;st[0]=14;let k=0,t=1;
 while(k<t&&pr[15]<0){let x=st[k++];for(let y=0;y<16;y++)if(pr[y]<0&&C[16*x+y]){pr[y]=x;st[t++]=y;if(y==15)break}}
 if(pr[15]<0)return false;let fac=need;for(let v=15;v!=14;v=pr[v])fac=Math.min(fac,C[16*pr[v]+v]);need-=fac;
 for(let v=15;v!=14;v=pr[v]){C[16*pr[v]+v]-=fac;C[16*v+pr[v]]+=fac}
 }return true;
}

function pop(v){v=v-((v>>>1)&0x55555555);v=(v&0x33333333)+((v>>>2)&0x33333333);return (((v+(v>>>4))&0x0F0F0F0F)*0x01010101)>>>24}
function graphPair(m,knownE=-1,limit=5000,wit=0){
 const types=[];for(let i=0;i<5;i++)for(let j=0;j<5;j++)if(i<4||j<4)for(let n=0;n<m[i][j];n++)types.push([i,j]);
 const nv=types.length, P=nv,Q=nv+1,n=nv+2,all=(1<<n)-1,ps=new Int32Array(n),ms=Int32Array.from({length:n},(_,i)=>all^(1<<i)),b=[new Int32Array(4),new Int32Array(4)];
 for(let i=0;i<nv;i++)for(let s=0;s<2;s++)if(types[i][s]<4)b[s][types[i][s]]|=1<<i;
 function ade(p,m,i,j,v){if(v){p[i]|=1<<j;p[j]|=1<<i}else{m[i]&=~(1<<j);m[j]&=~(1<<i)}}
 for(let i=0;i<nv;i++)for(let s=0;s<2;s++)ade(ps,ms,i,P+s,types[i][s]==2||types[i][s]==3);
 if(knownE>=0)ade(ps,ms,P,Q,knownE);else if(!wit)ade(ps,ms,P,Q,0); // ignoring an actual P-Q edge only relaxes all constraints protecting upper codegrees; no lower bound uses this edge.
 let rr=Array.from({length:n},()=>[]),nodes=0;
 for(let i=0;i<nv;i++)for(let s=0;s<2;s++){let typ=types[i][s];
  for(let k=0;k<4;k++)rr[i].push([b[s][k],lo[typ][k],hi[typ][k]]);
  rr[i].push([b[s][2]|b[s][3],0,(typ==2||typ==3)?1:2]);
 }
 function dfs(p,m){if(++nodes>limit)return -1;let best=null,beta=10000;
  for(;;){let change=0;best=null;beta=10000;
   for(let i=0;i<n;i++){
    if(p[i]&~m[i])return 0;
    for(let [m0,l,h]of rr[i]){
     let used=pop(p[i]&m0),free=m0&m[i]&~p[i],k=pop(free),need=l-used;
     if(used>h||need>k)return 0;
     if(free&&(used==h||k==need)){let x=free;while(x){let j=31-Math.clz32(x&-x);x&=x-1;ade(p,m,i,j,used!=h)}change++}
     else if(need>0){let lc=k-need,sc=k+lc;
      if(sc<beta){best=[i,free,need];beta=sc}
     }
    }
   }
   for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
    const common=pop(p[i]&p[j]),linked=p[i]>>j&1;
    if(common>2-linked)return 0;
    if(common==2&&(m[i]>>j&1)){ade(p,m,i,j,0);change++}
    if(common==2-linked){
     for(let [i0,j0]of [[i,j],[j,i]]){let x=p[i0]&m[j0]&~p[j0];
      while(x){let k=31-Math.clz32(x&-x);x&=x-1;ade(p,m,j0,k,0);change++}
     }
    }
   }
   if(!change)break;
  }
  if(!best)return 1;
  let [i,x,t]=best,j=31-Math.clz32(x&-x);let p1=new Int32Array(p),m1=new Int32Array(m);ade(p1,m1,i,j,1);let r=dfs(p1,m1);if(r)return r;
  ade(p,m,i,j,0);return dfs(p,m);
 }
 return dfs(ps,ms);
}

const emit=process.argv.includes('--emit-tables'),perm=new Uint8Array(42812),hits=[0,0,0,0],hs=[0,0,0],maxgap=-999,outs=[];
let gap0=-999;
function test(){
 const nr=hits[0]++;for(let i=0;i<5;i++)for(let j=0;j<5;j++)if(m[i][j]&&!good(i,j))return;
 ++hits[1];let z=graphPair(m,-1,5000);
 if(z<0)++hits[2];if(!z)return;++hits[3];perm[nr]=1;
 let a=0,k=0;for(let i=0;i<4;i++)for(let j=0;j<4;j++)if(i>=2&&j>=2)k+=m[i][j];for(let i=0;i<4;i++)for(let j=0;j<4;j++)a+=m[i][j];
 if(k>2)throw Error("tip common budget");hs[k]++;gap0=Math.max(gap0,a-k);
 if(emit)outs.push(m.map(r=>r.slice()));
}
function dfs(k,r,c){if(k==16){for(let i=0;i<4;i++){m[i][4]=r[i];m[4][i]=c[i]}m[4][4]=40-c.reduce((a,b)=>a+b);test();return}
 let i=k>>2,j=k&3,mx=Math.min(r[i],c[j]);for(let t=0;t<=mx;t++){r[i]-=t;c[j]-=t;m[i][j]=t;dfs(k+1,r,c);r[i]+=t;c[j]+=t}
}
dfs(0,lim.slice(),lim.slice());const assert=require('assert');assert.deepEqual(hits,[42812,8149,0,1637]);assert.deepEqual(hs,[150,518,969]);assert.equal(gap0,5);if(emit)console.log(JSON.stringify(outs));else console.log('PASS: 42812 -> 8149 -> 1637; no inconclusive node cap; by shared dark primary neighbors',hs,'max deck intersection minus shared primary neighbors',gap0);