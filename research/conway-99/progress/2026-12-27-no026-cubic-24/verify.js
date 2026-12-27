'use strict';
const n=Number(process.argv[2]||10);if(n!==12)throw Error('use n=12 for 24 vertices');const pc=x=>x?1+pc(x&(x-1)):0,bit=i=>1<<i;
function comb(a,k){if(!k)return [[]];return a.flatMap((x,i)=>comb(a.slice(i+1),k-1).map(y=>[x,...y]))}
function perms(a){return !a.length?[[]]:a.flatMap((x,i)=>perms(a.filter((_,j)=>j!=i)).map(z=>[x,...z]))}
const R=Array.from({length:n-7},(_,i)=>i+7), nums=Array.from({length:n},(_,i)=>i), by0=[0b111,0b11001,0b1100001], Pmask=0b1111110;
const pot=comb(nums.slice(1),3).map(x=>x.reduce((a,b)=>a|bit(b),0)).filter(x=>pc(x&Pmask)<=2&&by0.every(y=>pc(x&y)<=1));
let perms0=[];for(let p of perms([0,1,2]))for(let rev=0;rev<8;rev++)for(let r of perms(R)){let pm=[0];for(let i=0;i<6;i++)pm.push(1+2*p[i>>1]+((i%2)^(rev>>(i>>1)&1)));pm.push(...r);perms0.push(pm)}
function canonSets(ss,gg){const v=ss.slice().sort((x,y)=>x-y), key=v.join(',');return !gg.some(g=>v.map(t=>g[id[t]]).sort((x,y)=>x-y).join(',')<key)}
let id=[];pot.forEach((x,i)=>id[x]=i);let gg=perms0.map(p=>Uint16Array.from(pot,x=>nums.reduce((s,i)=>s+((x>>i&1)<<p[i]),0)));perms0=[];
let killed=0;let hist={},finished=0,okglob=0,norep=0,all=0,raw=0,bytyp={};
function inspect(B){finished++;let seen=Array.from({length:2*n},()=>[]),F=[];for(let b=0;b<n;b++)for(let p=0;p<n;p++)if(B[b]>>p&1){let i=F.length;F.push([p,b]);seen[p].push([n+b,i]);seen[n+b].push([p,i])}
let par=F.map((_,i)=>i);function root(i){while(par[i]!=i){par[i]=par[par[i]];i=par[i]}return i}function join(a,b){a=root(a);b=root(b);if(a!=b)par[a]=b}
for(let start=0;start<2*n;start++){let dest={};for(let [a,ea] of seen[start])for(let [b,eb] of seen[a])if(b!=start)for(let [c,ec] of seen[b])if(c!=a){if(!dest[c])dest[c]=[];dest[c].push([ea,eb,ec])}
if(Object.values(dest).some(x=>x.length>2))return;
for(let group of Object.values(dest))if(group.length==2){let [x,y]=group;for(let i=0;i<3;i++)join(x[i],y[2-i])}}
okglob++;let L=F.map((_,i)=>root(i)),cset=[...new Set(L)];L=L.map(i=>cset.indexOf(i));let C=cset.length;hist[C]=(hist[C]||0)+1;if(seen.some(ns=>new Set(ns.map(([u,i])=>L[i])).size!=3))return;
norep++;let vec=Array(2*n),rel=[],Q=[0];vec[0]=Array(C).fill(0);for(let v of Q){for(let [u,i] of seen[v]){let w=vec[v].slice();w[L[i]]+=v<n?-1:1;if(vec[u]===undefined){vec[u]=w;Q.push(u)}else{let r=w.map((z,k)=>z-vec[u][k]);if(r.some(z=>z))rel.push(r)}}}
let rel0=new Map;function gcd(x,y){return y?gcd(y,x%y):Math.abs(x)}
function push(r){let g=r.reduce(gcd,0);if(!g)return;let z=r.map(v=>v/g),sign=z.find(v=>v!=0)<0?-1:1;z=z.map(v=>v*sign);rel0.set(z.join(','),z)}
rel.forEach(push);let core=[...rel0.values()];for(let r of core)for(let t of core){push(r.map((v,j)=>v+t[j]));push(r.map((v,j)=>v-t[j]))}
let incident=Array.from({length:C},()=>Array(C).fill(false));for(let nbh of seen)for(let [,i] of nbh)for(let [,j]of nbh)incident[L[i]][L[j]]=true;
for(let r of rel0.values())for(let x=0;x<C;x++){if(!r[x])continue;let vals=new Set([14*r[x]]);for(let j=0;j<C;j++)if(j!=x&&r[j]){let D=incident[x][j]?[2,4]:[-14,-4,-2,2,4,14];vals=new Set([...vals].flatMap(v=>D.map(t=>v+r[j]*t)))}if(!vals.has(0)){killed++;return}}
if(bytyp[C]==undefined)bytyp[C]=0;bytyp[C]++;if(norep<=25)console.log('WIT',JSON.stringify(B),L.join(','));
}
let start=Date.now();
for(let n2=0;n2<=n-3;n2++){let n1=12-2*n2,n0=n-3-n2-n1;if(n0<0||n1<=0)continue; // choose a nonflat root
let groups=[n0,n1,n2],cats=[0,1,2].map(k=>pot.filter(x=>pc(x&Pmask)==k));function rec(k,sel,g,deg){if(k==3){if(deg.some((v,i)=>i&&v!=3))return;inspect([...by0,...sel]);return}let m=groups[k];function take(t,ix,ss,dd,op){if(!t){if(!canonSets(ss,g))return;let key=ss.slice().sort((x,y)=>x-y).join(','),gg=g.filter(h=>ss.map(v=>h[id[v]]).sort((x,y)=>x-y).join(',')==key);rec(k+1,[...sel,...ss],gg,dd);return}for(let m=ix;m<=op.length-t;m++){let v=op[m],ee=dd.slice();if(nums.some(i=>(v>>i&1)&&++ee[i]>3))continue;if(ss.some(z=>pc(v&z)>1))continue;take(t-1,m+1,[...ss,v],ee,op)}}
let op=cats[k].filter(x=>sel.every(z=>pc(x&z)<=1));take(m,0,[],deg,op)}
rec(0,[],gg,nums.map(i=>i==0?3:i<=6?1:0))}
if(finished!==1731||okglob!==244||norep!==1||killed!==1)throw Error('unexpected board count');console.log('PASS',n,finished,okglob,hist,norep,killed,bytyp,Date.now()-start);