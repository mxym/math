'use strict';
const C=(n,k)=>{let v=[];for(let m=0;m<1<<n;m++)if(pc(m)==k)v.push(m);return v};function pc(n){let b=0;for(;n;n&=n-1)b++;return b}
const ps=C(8,2),ts=C(8,3),edges=ps.map(m=>[...Array(8).keys()].filter(i=>m>>i&1)),te=ts.map(t=>ps.flatMap((q,i)=>(q&t)==q?[i]:[])),et=ps.map(p=>ts.flatMap((t,i)=>(t&p)==p?[i]:[]));
let mats=[];function match(m,l){if(!m){mats.push(l);return}let x=m&-m;for(let q of ps)if((q&m)==q&&(q&x))match(m^q,[...l,q]);}match(255,[]);
let perms=[];function pp(u,p){if(p.length==4){for(let sg=0;sg<16;sg++){let pm=[];for(let i=0;i<4;i++)for(let x=0;x<2;x++)pm.push(2*p[i]+(x^(sg>>i&1)));let a=[];for(let m=0;m<256;m++)a.push(pm.reduce((a,j,i)=>a+((m>>i&1)<<j),0));perms.push(a)}return}for(let j of [0,1,2,3])if(!(u>>j&1))pp(u|(1<<j),[...p,j]);}pp(0,[]);
const key=(a,b,m)=>[Math.min(a,b),Math.max(a,b),...m.slice().sort((a,b)=>a-b)].join('.');
let skips=new Set, reps=[];for(let a of ts)for(let b of ts)if(a<b&&!(a&b))for(let m of mats){let k=key(a,b,m);if(skips.has(k))continue;for(let perm of perms)skips.add(key(perm[a],perm[b],m.map(q=>perm[q])));let rem=ps.map(q=>2-(q==3||q==12||q==48||q==192)-m.includes(q)-((q&a)==q||(q&b)==q));if(Math.min(...rem)<0)continue;reps.push([a,b,m,rem]);}

const start=+(process.argv[1]||0),end=+(process.argv[2]||start+1),maxsol=+(process.argv[3]||0);
for(let u=start;u<Math.min(end,reps.length);u++){
 let [a,b,m,rr]=reps[u],sol=0,nodes=0,ex=null;let stabil=perms.filter(p=>key(p[a],p[b],m.map(z=>p[z]))==key(a,b,m));let idsSeen=new Set;
 let avail=new Uint8Array(ts.map((_,i)=>te[i].every(e=>rr[e]>0))), chosen=[];
 function rec(rem,live){if(maxsol&&sol>=maxsol)return;nodes++;let minv=1e9,best=[],r=-1;
  for(let e=0;e<28;e++)if(rem[e]){let t=et[e].filter(i=>live[i]&&te[i].every(j=>rem[j]>0));let cap=rem[e]==1?t.length:t.length*(t.length-1)/2;if(!cap)return;if(cap<minv){minv=cap;r=rem[e];best=t;if(cap==1)break;}}
  if(r<0){sol++;let zs=chosen.map(i=>ts[i]).sort((a,b)=>a-b),msg=zs.join('.');if(idsSeen.has(msg))return;for(let pp of stabil)idsSeen.add(zs.map(z=>pp[z]).sort((a,b)=>a-b).join('.'));console.log(JSON.stringify([u,sol-1,a,b,m,zs]));return;}
  const pick=(i,j)=>{let c=j<0?[i]:[i,j],ok=true;for(let t of c){live[t]=0;for(let e of te[t])if(--rem[e]<0)ok=false}if(ok){chosen.push(...c);rec(rem,live);chosen.length-=c.length}for(let t of c){live[t]=1;for(let e of te[t])rem[e]++}};
  if(r==1)for(let i of best)pick(i,-1);else for(let i=0;i<best.length;i++)for(let j=i+1;j<best.length;j++)pick(best[i],best[j]);
 }
 rec(rr,avail);
}
