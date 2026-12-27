const R=[53,77,83,106,154,166,169,212],adj=(i,j)=>{if((i<8)===(j<8))return 0;if(i>j)[i,j]=[j,i];return(R[i]>>(j-8))&1;},rng=n=>[...Array(n).keys()],pool=rng(16),pos=rng(8),neg=pos.map(x=>8+x);
const perm=(l)=>l.length?l.flatMap(x=>perm(l.filter(y=>x!==y)).map(r=>[x,...r])):[[]];
let autos=[];for(const pp of perm(pos)){let nn=pos.map(y=>pos.find(z=>pos.every(i=>adj(i,y+8)===adj(pp[i],z+8))));if(nn.every(x=>x!==undefined))autos.push([...pp,...nn.map(x=>x+8)]);}
const key=r=>String.fromCharCode(...r),present=[];let seen=new Set;
for(let p of pos)for(let q of neg)if(!adj(p,q))for(let x of pos)if(x!==p&&!adj(x,q))for(let a of neg)if(adj(p,a))for(let b of pos)if(adj(b,q))for(let y of neg)if(y!==q&&!adj(y,p)&&adj(x,y)){let u=[p,q,x,a,b,y],k=key(u);if(!seen.has(k)){present.push(u);for(let t of autos)seen.add(key(u.map(z=>t[z])))}}
function subboards(base,mask){let out=[],seen=new Set;for(let p of pos)for(let q of neg)if(!adj(p,q))for(let r of pos)if(r!==p)for(let s of neg)if(s!==q){let v=[p,q,r,s];if(base.some((z,i)=>base.some((w,j)=>adj(z,w)!==adj(v[i],v[j]))))continue;
let k=key(v);if(seen.has(k))continue;for(let t of autos)seen.add(key(v.map(z=>t[z])));let next=mask;let map=pool.map(i=>v.includes(i)?base[v.indexOf(i)]:next++);out.push(map);}
return out;}
const dEdges=pool.flatMap(i=>pool.filter(j=>i<j&&adj(i,j)).map(j=>[i,j])), rr40=rng(40);
function join(f,g,h){
let nbs=rr40.map(i=>[]),lo=new Uint32Array(40),hi=new Uint32Array(40);let masks=[pool,g,h];for(let mp of masks)for(let [u,v] of dEdges){let i=mp[u],j=mp[v];if(j<32?(lo[i]>>>j&1):(hi[i]>>>(j-32)&1))continue;
nbs[i].push(j);nbs[j].push(i);if(j<32)lo[i]|=1<<j;else hi[i]|=1<<(j-32);if(i<32)lo[j]|=1<<i;else hi[j]|=1<<(i-32);}
let A=(i,j)=>j<32?(lo[i]>>>j)&1:(hi[i]>>>(j-32))&1, nco=new Uint8Array(1600);for(let k of rr40){let n=nbs[k];for(let a=0;a<n.length;a++)for(let b=0;b<a;b++){let i=n[a],j=n[b],s=i>j?40*i+j:40*j+i;if(++nco[s]>2-A(i,j))return null;}}
return [f,g,h];}
function allboards(){let out=[],n=0;for(let f of present){let [p,q,x,a,b,y]=f;let G=subboards([p,q,x,a],16),H=subboards([p,q,b,y],28);for(let g of G)for(let h of H){n++;let v=join(f,g,h);if(v)out.push(v)}}return [n,out];}const [n,boards]=allboards();if(autos.length!==8||seen.size!==3328||present.length!==416||n!==244256||boards.length!==8)throw new Error("board census");console.log(JSON.stringify({n,boards}));
