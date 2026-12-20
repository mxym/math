const F7=x=>(x%7+7)%7,enc=(a,b,c,d)=>49*(7*a+b)+7*c+d, normid=z=>Math.min(z,enc(...dig(z).map(x=>F7(-x)))),dig=z=>[Math.floor(z/343),Math.floor(z/49)%7,Math.floor(z/7)%7,z%7];
function pairData(branch){
let G=Array.from({length:12},()=>new Set()),E=(a,b)=>{G[a].add(b);G[b].add(a)},mt=[[1,0,3,2],[2,3,0,1],[1,0,3,2]],ret=branch==='A'?[0,2,1,3]:[0,3,2,1];
for(let h=0;h<3;h++)for(let i=0;i<4;i++)E(4*h+i,4*h+mt[h][i]);for(let i=0;i<4;i++){E(i,4+i);E(4+i,8+i);E(8+i,ret[i])}
let u=branch==='A'?[1,4,3,6,6,4,3,1,0,0,0,0]:[2,1,5,6,0,0,0,0,5,6,2,1],v=branch==='A'?[1,4,3,6,0,0,0,0,6,3,4,1]:Array(12).fill(0);
for(let h of [u,v])for(let i=0;i<12;i++)if(F7(3*h[i]-[...G[i]].reduce((s,j)=>s+h[j],0)))throw 'nonharmonic';
let T=[],rhs=[];let th=x=>Math.floor(x/4),colid=(a,b)=>3*Math.min(a,b)+Math.max(a,b);
for(let i=0;i<12;i++)for(let j=i+1;j<12;j++){let w=2-Number(G[i].has(j))-Number(th(i)===th(j));for(let t of G[i])if(G[j].has(t))w--;if(w>0){T.push([[i,j],colid(th(i),th(j)),7*F7(u[i]+u[j])+F7(v[i]+v[j])]);rhs.push(w)}}return [T,rhs,G]
}
function setupB(){
const [T,ra,GA]=pairData('A'),[TC,rc,GC]=pairData('B'),dirs=[];for(let i=0;i<7;i++)for(let j=0;j<7;j++){if(i+j===0||7*i+j>7*F7(-i)+F7(-j))continue;dirs.push([i,j])}
if(dirs.length!==24||T.length!==54||TC.length!==50)throw 'basis';
let H=dirs.map(([a,b])=>T.map(t=>F7(a*Math.floor(t[2]/7)+b*(t[2]%7)))),
bucket=Array.from({length:9},()=>Array.from({length:7},()=>[]));
for(let k=0;k<TC.length;k++)bucket[TC[k][1]][Math.floor(TC[k][2]/7)].push(k);
const th=x=>Math.floor(x/4),co=(a,b)=>3*Math.min(a,b)+Math.max(a,b);let cfg=[];
for(let i=0;i<T.length;i++)for(let j=0;j<T.length;j++){let c=[2,2,2];for(let s of [...T[i][0],...T[j][0]])c[th(s)]--;if(c.some(t=>t<0))continue;let r=c.flatMap((v,k)=>Array(v).fill(k));cfg.push([i,j,co(...r)])}
let S=(A,B)=>A.map(t=>B.map(v=>t[0].flatMap(i=>v[0].map(j=>12*i+j)))),aa=S(T,T),ab=S(T,TC);
let tar=[...ra,...ra,...rc],n0=tar.length;for(let k=0;k<432;k++)tar.push(2-Number(Math.floor((Math.floor(k/12)%12)/4)===Math.floor((k%12)/4)));
return{T,TC,GA,GC,dirs,H,bucket,cfg,aa,ab,tar,n0}
}
function columnsB(S,i,j){let {T,TC,dirs,H,bucket,cfg,aa,ab,tar,n0}=S,cols=[],cap=new Uint16Array(tar.length);
for(let [a,b,t]of cfg){let p=F7(-H[i][a]-H[j][b]);for(let c of bucket[t][p]){let rr=[a,T.length+b,2*T.length+c,...aa[a][b].map(k=>k+n0),...ab[a][c].map(k=>k+n0+144),...ab[b][c].map(k=>k+n0+288)];for(let k of rr)cap[k]++;cols.push(rr)}}
return[cols,cap.some((v,k)=>v<tar[k])]
}
function parcheck(cols,target){
 let nr=target.length,nw=Math.ceil(nr/32),Bs=Array(nr).fill(null),rank=0;let w=new Uint32Array(nw);
 for(let i=0;i<=cols.length;i++){
    w.fill(0);if(i<cols.length){for(let h of cols[i])w[h>>>5]|=1<<(h%32)}else{for(let h=0;h<nr;h++)if(target[h]%2)w[h>>>5]|=1<<(h%32)}
    let found=false;
    for(let j=0;j<nw;j++){
     while(w[j]){let k=j*32+31-Math.clz32(w[j]&-w[j]);if(!Bs[k]){if(i===cols.length)return [1,i,rank];Bs[k]=Uint32Array.from(w);rank++;found=true;break}
       let q=Bs[k];for(let h=j;h<nw;h++)w[h]^=q[h]
     }if(found)break
    }
 }
 return [2,cols.length,rank]
}
function perm(a){if(!a.length)return [[]];return a.flatMap((v,i)=>perm(a.filter((x,j)=>j!==i)).map(z=>[v,...z]))}
let S=setupB(),{dirs}=S,one=[1,4,3,6,6,4,3,1,0,0,0,0],two=[1,4,3,6,0,0,0,0,6,3,4,1],vb=[2,1,5,6,0,0,0,0,5,6,2,1];
function aut(G,sigma){let out=[];for(let P of perm([0,1,2,3])){let v=P.map(i=>4*sigma[0]+i);for(let j=0;j<2;j++)v.push(...v.slice(-4).map(i=>[...G[i]].find(k=>Math.floor(k/4)===sigma[j+1])));if(v.every((k,i)=>[...G[i]].every(j=>G[k].has(v[j]))))out.push(v)}return out}
let acts=[];
for(let pi of perm([0,1,2])){let A=aut(S.GA,pi),B=aut(S.GC,pi);if(!B.length)continue;let aa=new Set();
for(let a of A)for(let b of B){let sg=[1,6].find(c=>b.every((v,i)=>F7(c*vb[i])===vb[v]));if(!sg)throw 'BC';let ds=dirs.map(([p,q])=>dirs.findIndex(([z,y])=>[1,6].some(s=>a.every((j,i)=>F7((p*one[j]+q*two[j])*sg)===F7(s*(z*one[i]+y*two[i]))))));if(ds.includes(-1))throw 'axis';aa.add(ds.join(','))}
if(aa.size!==1)throw 'B sign combos';acts.push([...aa][0].split(',').map(Number));}
let tab=[];for(let i=0;i<24;i++)for(let j=i;j<24;j++)tab.push([i,j]);let id=new Map(tab.map((v,i)=>[v.join(','),i])),seen=new Set(),reps=[];
for(let z=0;z<300;z++){if(seen.has(z))continue;let os=new Set(acts.map(f=>id.get(tab[z].map(q=>f[q]).sort((a,b)=>a-b).join(','))));os.forEach(a=>seen.add(a));reps.push([z,[...os]])}

const fs=require('fs'),zlib=require('zlib');let rows=fs.readFileSync(process.argv[2],'utf8').trim().split(/\r?\n/);
const F=new Set(),PC=new Set();
for(let row of rows){
 const [rr,dd,t]=row.split(' '),z=+rr,[i,j]=tab[z],rrs=columnsB(S,i,j)[0];let bytes=zlib.inflateSync(Buffer.from(t,'base64'));
 if(bytes.length!==4*S.tar.length)throw 'wrong label count';let u=S.tar.map((_,k)=>bytes.readInt32LE(4*k));
 let dots=rrs.map(col=>col.reduce((s,j)=>s+u[j],0));let b=S.tar.reduce((s,x,i)=>s+x*u[i],0);
 if(dots.some(x=>x<0)||b>=0||b!==Number(dd))throw 'not an integer dual witness for '+z;
 let orbit=reps.find(([k,g])=>k===z);if(!orbit)throw 'not representative';
 for(let k of orbit[1])F.add(k);
}
for(let z=0;z<tab.length;z++){let [i,j]=tab[z],c=columnsB(S,i,j)[0];if(parcheck(c,S.tar)[0]===1)PC.add(z);}
let union=new Set([...F,...PC]),star=[73,114];
console.log('35 explicit integer duals:',rows.length,'covered charts:',F.size,'GF2:',PC.size,'GF2-only:',[...PC].filter(x=>!F.has(x)),'algebraic union:',union.size,'including single star orbit:',new Set([...union,...star]).size);
if(rows.length!==35||F.size!==62||PC.size!==20||union.size!==63||new Set([...union,...star]).size!==65)throw 'receipt mismatch';
