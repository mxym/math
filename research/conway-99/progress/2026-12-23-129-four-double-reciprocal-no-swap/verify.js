const assert=require('node:assert/strict');
function proofC8(){
const V=[0,1,2,3,4,5,6,7],C=[53,77,83,106,154,166,169,212],rot=C.map(m=>C.indexOf(((m<<1)&255)|(m>>7)));
let orbit=[0];while(!orbit.includes(rot[orbit.at(-1)]))orbit.push(rot[orbit.at(-1)]);
assert.equal(orbit.length,8);
const tr=V.map(i=>C.reduce((w,m,j)=>w+((m>>i&1)<<j),0)),pm=[0,2,4,7,1,3,5,6];
assert.deepEqual(tr.map(m=>C.indexOf(pm.reduce((s,i,j)=>s+((m>>j&1)<<i),0))),[0,4,1,5,2,6,7,3]);
let U=[];for(let i of V)for(let j of V)if(i>j&&!((C[0]>>i&1)||(C[0]>>j&1))&&C.filter(m=>(m>>i&1)&&(m>>j&1)).length==1)U.push([i,j]);
assert.deepEqual(U,[[7,6]]);
let Bs=[];for(let i of V)for(let j of V)if(i>j&&((C[i]&C[j]).toString(2).replaceAll('0','').length==1)&&U[0].every(k=>(C[i]>>k&1)+(C[j]>>k&1)==1)&&[i,j].every(k=>U[0].filter(z=>C[k]>>z&1).length==1))Bs.push([i,j]);assert.deepEqual(Bs,[[4,1],[5,1],[5,2],[6,2]]);
}
function findGeom(){
proofC8();const {stat,ker}=gen();assert.deepEqual(stat,[404544,21808,2,2,240]);assert.deepEqual(ker.map(q=>q[0]),[4495,4495]);
let [f,g]=ker.map(x=>x[1]),mp=f[0][2],mp2=g[0][2];
let trans=Array(29);for(let i=0;i<16;i++){trans[i]=mp2[i];trans[mp[i]]=i;}trans[27]=28;trans[28]=27;assert.equal(new Set(trans).size,29);
let gset=new Set(g.map(b=>b[5].join(',')));
for(let b of f){let H=Array(29).fill(0);for(let i=0;i<29;i++)for(let j=0;j<29;j++)if(b[5][i]>>j&1)H[trans[i]]|=1<<trans[j];assert(gset.delete(H.join(',')));}assert.equal(gset.size,0);
return f;
}
function hashP(){
const n=4,V=[0,1,2,3],P=[];for(let i of V)for(let j of V)if(j<i)P.push([i,j]);const perms=a=>a.length?a.flatMap(x=>perms(a.filter(y=>x!=y)).map(q=>[x,...q])):[[]],pp=perms(V);
let ans=[];
for(let cc=0;cc<729;cc++){let a=Array(n).fill(0),c=cc;for(let [i,j] of P){let t=c%3;c=c/3|0;if(t!=1)a[i]|=1<<j;if(t!=0)a[j]|=1<<i;}
let sig=a.join(',');let key=String.fromCharCode(...a);if(pp.some(z=>String.fromCharCode(...z.map(i=>z.reduce((m,j,t)=>m+((a[i]>>j&1)<<t),0)))<key))continue;
let J=[];for(let i of V)for(let j of V)if((a[i]>>j&1)&&(a[j]>>i&1))J.push([i,j]);
for(let bits=0;bits<2**J.length;bits++){let y=Array(n).fill(0);J.forEach(([i,j],t)=>{if(bits>>t&1)y[i]|=1<<j;});
let ok=true;for(let [i,j] of P){let ks=V.filter(k=>(a[k]>>i&1)&&(a[k]>>j&1)),m=2-ks.length;
let ri=2-(a[i]>>j&1)-ks.reduce((s,k)=>s+(y[k]>>i&1),0),rj=2-(a[j]>>i&1)-ks.reduce((s,k)=>s+(y[k]>>j&1),0);
if(ri<0||rj<0||Math.max(ri,rj)>m){ok=false;break;}
let e=ks.reduce((s,k)=>s+(y[k]>>i&1)*(y[k]>>j&1),0),x=y[i]>>j&1,z=y[j]>>i&1;let good=false;for(let h=e+Math.max(0,ri+rj-m);h<=e+Math.min(ri,rj);h++)if(h+x+z<=1||(h==0&&x&&z))good=true;if(!good){ok=false;break;}
}if(ok){let sw=P.filter(([i,j])=>(y[i]>>j&1)&&(y[j]>>i&1));assert(sw.length>=2);ans.push([a,y]);}}
}assert.equal(ans.length,6);return ans;}
function gen(){
const V=[0,1,2,3,4,5,6,7],W=Array.from({length:16},(_,i)=>i),C=[53,77,83,106,154,166,169,212],Z=Array(16).fill(0);
for(let i of V)for(let j of V)if(C[j]>>i&1){Z[i]|=1<<(8+j);Z[8+j]|=1<<i;}const adj=(i,j)=>Z[i]>>j&1;
const sub=(a,d)=>d==0?[[]]:a.flatMap((x,i)=>sub(a.slice(i+1),d-1).map(b=>[x,...b]));
const perms=a=>a.length?a.flatMap((x,i)=>perms(a.slice(0,i).concat(a.slice(i+1))).map(t=>[x,...t])):[[]];
const pc=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return(((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24};
let stat=[0,0,0,0,0],ker=[],H2bs=[[4,1],[5,1],[5,2],[6,2]].map(L=>[7,6,...L.map(x=>8+x)]);const Y=8;
for(let z1 of [6,7])for(let z2 of [6,7])for(let countU=0;countU<=3;countU++){
let countV=3-countU,U2s=sub(V.filter(x=>x!=0).map(x=>x+8),countU),V2s=sub(V.filter(x=>x!=z2),countV);
for(let u1 of sub(V.filter(x=>x!=z1),countU))for(let v1 of sub(V.slice(1).map(x=>x+8),countV))
for(let uset of U2s)for(let vset of V2s)for(let u2 of perms(uset))for(let v2 of perms(vset)){
stat[0]++;const n1=[z1,Y,...u1,...v1],n2=[Y,z2,...u2,...v2];
if(n1.some((x,i)=>n1.some((w,k)=>adj(x,w)!=adj(n2[i],n2[k]))))continue;stat[1]++;
let mp=Array(16);n2.forEach((x,i)=>mp[x]=n1[i]);let idx=16;for(let i of W)if(mp[i]===undefined)mp[i]=idx++;if(idx!=27)throw 1;
let core=[...Z,...Array(11).fill(0)];for(let i of W)for(let j of W)if(adj(i,j))core[mp[i]]|=1<<mp[j];
const bad=G=>G.some((m,i)=>G.some((n,j)=>i<j&&(pc(m&n)+(m>>j&1)>2)));
if(bad(core))continue;stat[2]++;
let pos2=0,neg2=0;for(let i of V){pos2|=1<<mp[i];neg2|=1<<mp[i+8];}
let opts=[[],[]];for(let w=0;w<2;w++)for(let b of H2bs){let roots=b.map(x=>w?mp[x]:x),r=roots.reduce((m,x)=>m|(1<<x),0),pp=w?255:pos2,nn=w?65280:neg2;
let jpriv=[[],[]];for(let x=0;x<27;x++){if(w?mp.includes(x):x<16)continue;if(pp>>x&1)jpriv[0].push(x);if(nn>>x&1)jpriv[1].push(x);}
let c=pc(r&pp),d=pc(r&nn);for(let h=Math.max(1,c,d);h<=2;h++)
for(let su of sub(jpriv[0],h-c))for(let sv of sub(jpriv[1],h-d)){
let newr=su.concat(sv).reduce((m,x)=>m|1<<x,r);
if(core.some((m,x)=>pc(m&newr)+(newr>>x&1)>2))continue;
let G=core.map((m,x)=>m|((newr>>x&1)<<27));G.push(newr);
if(bad(G))continue;opts[w].push([newr,b,roots,h]);}}
if(opts.some(z=>!z.length))continue;stat[3]++;
let combos=0;let signs=Array(27).fill(0);for(let z of W){signs[z]+=z<8?1:-1;signs[mp[z]]+=z<8?1:-1;}
let final=0,cb=0,ext=[];for(let [r] of opts[0])for(let [s] of opts[1]){if(pc(r&s)>2)continue;const G=core.map((m,x)=>m|((r>>x&1)<<27)|((s>>x&1)<<28));G.push(r,s);if(bad(G))continue;combos++;
let POS=Array.from({length:27},(_,x)=>x).filter(x=>signs[x]==1),NEG=Array.from({length:27},(_,x)=>x).filter(x=>signs[x]==-1);
let pMask=POS.reduce((s,x)=>s|1<<x,0),nMask=NEG.reduce((s,x)=>s|1<<x,0);
const rec=(t)=>{if(t==POS.length){if(NEG.some(z=>pc(G[z]&pMask)!=4))return;
let jj=[[255,65280],[pos2,neg2]],OK=true;
for(let [pp,nn] of jj){let h2=0;for(let v=0;v<29;v++){if((pp|nn)>>v&1)continue;let k=pc(G[v]&pp);if(k!=pc(G[v]&nn)||k>2){OK=false;break;}if(k==2)h2|=1<<v;}if(!OK)break;
if(pc(h2)>8||G.some((m,v)=>(h2>>v&1)&&(m&h2))||G.some((m,v)=>((pp|nn)>>v&1)&&pc(m&h2)>2)){OK=false;break;}}
if(OK){cb++;ext.push([n1,n2,mp,r,s,G.slice()]);}return;}
let x=POS[t],missing=4-pc(G[x]&nMask);
if(missing<0)return;
let choices=NEG.filter(y=>!(G[x]>>y&1)&&pc(G[y]&pMask)<4&&!((x<16)&&(y<16))&&!(mp.includes(x)&&mp.includes(y)));
for(let YB of sub(choices,missing)){for(let y of YB){G[y]|=1<<x;G[x]|=1<<y;}if(!bad(G))rec(t+1);for(let y of YB){G[y]^=1<<x;G[x]^=1<<y;}}
};rec(0);} if(combos){stat[4]+=combos;ker.push([cb,ext]);} 
}
}return {stat,ker};}
function verifyProof(cert){
 const assert=require('node:assert/strict');const geom=findGeom();hashP();
 const M=29,V=Array.from({length:M},(_,i)=>i),C27=V.slice(0,27),mp=geom[0][2];
 const mask=(v)=>v.reduce((x,j)=>x|1<<j,0),pc=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return(((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24;},bits=m=>{let z=[];while(m){let i=31-Math.clz32(m&-m);z.push(i);m&=m-1;}return z;}, wide=(m,L)=>L.reduce((x,u,j)=>x+((m>>j&1)<<u),0),dot=(r,b)=>r[0].reduce((s,h,k)=>s+b[h]*r[1][k],0);
 const pp=[255,mask(mp.slice(0,8))],nn=[65280,mask(mp.slice(8))],Y=[8,7],Ymask=mask(Y),roots=[27,28],sm=[pp[0]|nn[0],pp[1]|nn[1]];
 const fs=geom.map(z=>z[5]),base=V.map(i=>fs.reduce((v,g)=>v&g[i],(1<<29)-1));
 const cap=[];for(let i of V)for(let j=0;j<i;j++)cap.push([i,j]);const sat=G=>G.map((m,i)=>G.reduce((s,n,j)=>s+((i!=j&&pc(m&n)+(m>>j&1)>=2?1:0)<<j),0));
 const fit=(G,S,m,ix)=>{for(let i of ix)if(S[i]&m)return false;for(let i of V)if(pc(G[i]&m)+(m>>i&1)>2)return false;return true;};
 const part=(p,n)=>{let z=[],P=bits(p),N=bits(n);for(let i=0;i<256;i++){let d=pc(i);if(d>2)continue;for(let j=0;j<256;j++)if(pc(j)==d)z.push([wide(i,P)|wide(j,N),d]);}return z;};const P0=part(pp[0],nn[0]),P1=part(pp[1],nn[1]),sb=sat(base),inter=sm[0]&sm[1],cols=[];
 for(let [u,c] of P0)for(let [v,d] of P1)if(!((u^v)&inter))for(let rt=0;rt<4;rt++){
  if(((rt&1)&&c==2)||((rt&2)&&d==2))continue;let m=u|v|(rt<<27),ix=bits(m);if(!fit(base,sb,m,ix))continue;
  let ids=[0,...ix.map(i=>i+1)];for(let i of ix)for(let j of ix)if(j<i)ids.push(30+i*(i-1)/2+j);
  for(let t of [0,1])if((t?d:c)==2){let j=436+17*t;ids.push(j++);for(let i of bits(sm[t])){if(m>>i&1)ids.push(j);j++;}}
  cols.push({m,ix,c,d,ids});
 }
 assert.equal(cols.length,4030);const words=Math.ceil(cols.length/32),rays=cert.base;
 const asrec=(r,dim)=>{assert(r[0].length==r[1].length&&new Set(r[0]).size==r[0].length);let a=Array(dim).fill(0),norm=0; r[0].forEach((h,i)=>{let w=r[1][i];assert(Number.isSafeInteger(h)&&h>=0&&h<dim&&Number.isSafeInteger(w));a[h]=w;norm+=Math.abs(w);});assert(norm*1000<2**52);return a;};
 const neg=rays.map(r=>{let a=asrec(r,470),n=new Uint32Array(words);cols.forEach((c,i)=>{if(c.ids.reduce((s,h)=>s+a[h],0)<0)n[i>>5]|=1<<(i&31);});return n;});
 const left=[];let phase=0;const mproof=new Map(cert.mark.map(z=>[z.slice(0,3).join(','),z[3]]));
 for(let idx=0;idx<fs.length;idx++){let G=fs[idx],S=sat(G),H=sm.map((s,t)=>mask(V.filter(i=>!(s>>i&1)&&pc(G[i]&pp[t])==2)));let b=[70,...G.map(m=>14-pc(m))];
  for(let [i,j] of cap)b.push(2-(G[i]>>j&1)-pc(G[i]&G[j]));
  for(let t of [0,1])b.push(8-pc(H[t]),...bits(sm[t]).map(i=>2-pc(G[i]&H[t])));assert(b.length==470);
  let avail=new Uint32Array(words),ci=[];cols.forEach((c,k)=>{if((c.c==2&&(c.m&H[0]))||(c.d==2&&(c.m&H[1]))||!fit(G,S,c.m,c.ix))return;avail[k>>5]|=1<<(k&31);ci.push(k);});
  if(!cert.left.includes(idx)){assert(rays.some((r,t)=>dot(r,b)<0&&neg[t].every((s,k)=>!(s&avail[k]))),'base unpriced '+idx);continue;}left.push(idx);
  const sig=(t,h)=>(pp[t]>>h&1)-(nn[t]>>h&1),params=[];
  for(let t of [0,1]){let L=bits(G[roots[t]]),fixed=mask(L.filter(h=>sig(t,h)==1)),free=L.filter(h=>sig(t,h)==0&&!Y.includes(h)&&!(G[h]&Ymask)),sets=[];
   for(let s=0;s<1<<free.length;s++){let r=fixed|wide(s,free);if(pc(r)>6)continue;
    if(L.some(h=>{let actual=pc(G[h]&r),req=(r>>h&1)-sig(t,h);return actual>req||((G[h]&G[roots[t]])&&actual!=req);}))continue;sets.push(r);
   }params.push(sets);
  }
  for(let r of params[0])for(let s of params[1]){
   const rs=[r,s],c0=G[27]&G[28];if(r&s || ((r|s)&c0)!=c0)continue;
   let mk=idx+','+r+','+s,rr=mproof.get(mk);assert(rr,'missing signed marking '+mk);
   let bb=b.slice(),tr=[[],[]];
   for(let t of [0,1]){let p=roots[t],q=roots[1-t];tr[t].push([bb.length,-1,1]);bb.push(6-pc(rs[t]));
    for(let h of bits(G[p]|G[q]|1<<q)){let req=(G[p]>>h&1)?(rs[t]>>h&1)-sig(t,h):1-sig(t,h)-2*(h==Y[t]);tr[t].push([bb.length,h,1]);bb.push(req-pc(G[h]&rs[t]));}
   }
   let eq=bb.length;
   for(let h of C27){if(Y.includes(h))continue;let zeta=pc(G[h]&Ymask),sum=0;for(let t of [0,1]){
    let is=rs[t]>>h&1,near=G[roots[t]]>>h&1,known=pc(G[h]&rs[t])+sig(t,h)-1+near-3*is;sum+=known;
    let hi=is?-2:near?0:1,lo=is?-2:near?0:-1;
    tr[t].push([bb.length,h,1],[bb.length+1,h,-1]);bb.push(hi-known,known-lo);
   }for(let t of [0,1])tr[t].push([bb.length,h,1],[bb.length+1,h,-1]);bb.push(2*zeta-sum,sum-2*(zeta-1));}
   let W=asrec(rr,bb.length);assert(W.slice(eq).every(a=>a>=0));assert(dot(rr,bb)<0);
   let coeff=tr.map(row=>{let v=Array(30).fill(0);for(let [k,h,c] of row)v[h+1]+=W[k]*c;return v;});
   for(let k of ci){let o=cols[k],m=o.m,basev=o.ids.reduce((s,h)=>s+W[h],0);for(let lev=0;lev<3;lev++){
    if(!lev&&((m>>27)&3)==3)continue;if(lev&&(!(m>>roots[lev-1]&1)||(m&Ymask)))continue;
    let good=true;for(let t of [0,1])for(let h of bits(G[roots[t]])){if(!!(rs[t]>>h&1)!=(lev==t+1)&&(m>>roots[t]&1)&&(m>>h&1))good=false;}
    if(!good)continue;let val=basev;if(lev){let w=coeff[lev-1];val+=w[0]+o.ix.reduce((s,h)=>s+w[h+1],0);}assert(val>=0,'negative signed column');
   }}
   mproof.delete(mk);phase++;
  }
 }
 assert.deepEqual(left,cert.left);assert.equal(mproof.size,0);console.log('PASS',fs.length,'rooted boards;',rays.length,'integer first prices;',left.length,'residual boards;',phase,'signed branches');
}

verifyProof(JSON.parse(require('node:fs').readFileSync(process.argv[2],'utf8')));
