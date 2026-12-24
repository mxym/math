'use strict';
const rl=require('readline').createInterface({input:process.stdin});
const pc=x=>{x=x-((x>>>1)&0x55555555);x=(x&0x33333333)+((x>>>2)&0x33333333);return (((x+(x>>>4))&0x0f0f0f0f)*0x01010101)>>>24;};
const mk=a=>a.reduce((s,j)=>s|(1<<j),0);
const stats=new Map();let boards=0;
function one(pack){
 let [A,ds,al,dd,ww,typ,links,ix,ax,sub]=pack; let key=A.join('')+':'+ds.join('');if(!stats.has(key))stats.set(key,[0,0,0,0]);let stat=stats.get(key);stat[0]++;stat[1]+=sub.length;
 let fs=typ.map((x,j)=>x?j:-1).filter(j=>j>=0),pn=fs.filter(j=>typ[j]>0),nn=fs.filter(j=>typ[j]<0),ext=typ.map((x,j)=>!x?j:-1).filter(j=>j>=0);
 let n0=typ.length,roots=[n0,n0+1,n0+2],n=n0+3;
 let full=(1<<n)-1, allF=mk(fs),Pm=mk(pn),Nm=mk(nn),allR=mk(roots),E=mk(ext);
 let base=new Int32Array(n), known=new Int32Array(n); let eo=(a,b)=>{base[a]|=1<<b;base[b]|=1<<a},fix=(a,b)=>{known[a]|=1<<b;known[b]|=1<<a};
 for(let [a,b] of links)eo(a,b);
 for(let [a,b]of [[0,1],[0,2],[1,2]])eo(roots[a],roots[b]);
 for(let i=0;i<3;i++)for(let j of ww[i])eo(roots[i],j);
 for(let i of roots)for(let j=0;j<n;j++)fix(i,j);
 for(let i=0;i<3;i++){
  let [pd,md]=dd[i], both=[...pd,...md];
  for(let x of both)for(let y of both)fix(x,y);
  for(let j=0;j<3;j++){if(j==i || !ww[j].length)continue;
   for(let [ss,dt]of [[0,pd],[1,md]])for(let x of dt)fix(x,ww[j][ss]);
  }
 }
 let P=[],T=[],Z=[],tipTests=[]; // both reflections for each ray
 for(let a=0;a<3;a++){
  for(let s=0;s<2;s++){
   let act=[0,1,2].filter(i=>i!=a),p=mk([...act.map(i=>roots[i]),...dd[a][s]]);
   let ng=mk([roots[a],...dd[a][1-s],...act.filter(i=>ww[i].length).map(i=>ww[i][1-s])]);P.push(p);T.push(ng);Z.push(full^(p|ng)); 
  }
  for(let i=0;i<3;i++)if(i!=a&&ww[i].length)for(let s=0;s<2;s++)tipTests.push([ww[i][s],mk(dd[a][1-s])]);
 }
 let tipAs=new Int32Array(n);for(let i=0;i<3;i++)for(let j of ww[i])tipAs[j]=i+1;
 let W=Int32Array.from(base),blocked=new Int32Array(n);
 for(let i=0;i<n;i++)blocked[i]=(1<<i)|known[i];
 function prelim(i,R,H){
  for(let j=0;j<i;j++)if(pc(R[i]&R[j])>2-((R[j]>>>i)&1))return false;
  for(let t=0;t<P.length;t++){
   let tpos=(P[t]>>>i)&1,ng=(T[t]>>>i)&1;
   let x=pc(R[i]&P[t]),maxp=ng||!tpos?2:((allR>>>i)&1?1:0);
   if(x>maxp)return false;
   let m=pc(R[i]&T[t]);if(ng&&m)return false;
   if(!tpos&&!ng&&m>x+2+pc((H[i]&~R[i])&P[t]))return false;
   if(ng&&pc(H[i]&P[t])<2)return false;
  }
  return true;
 }
 let ndom0=0;
 for(let rows of sub){
  W.set(base);
  for(let u=0;u<7;u++){
    let m=rows[u];for(let v=0;v<7;v++)if(m>>v&1){let a=pn[u],b=nn[v];W[a]|=1<<b;W[b]|=1<<a;}
  }
  let opts=[];let fail=false;
  for(let x of ext){
   let pi=base[x]&Pm,ni=base[x]&Nm;
   let ap=pi?[pn.find(v=>v>=0&&(pi>>v&1))]:[-1,...pn.filter(i=>!(blocked[x]>>i&1))];
   let an=ni?[nn.find(v=>v>=0&&(ni>>v&1))]:[-1,...nn.filter(i=>!(blocked[x]>>i&1))];
   let choices=[];for(let p of ap)for(let q of an){if((p<0)!=(q<0))continue;
    let m=p<0?0:(1<<p)|(1<<q);choices.push(m);
   }
   if(!choices.length){fail=true;break;}opts.push([x,choices]);
  } 
  if(fail)continue;
  opts.sort((a,b)=>a[1].length-b[1].length);
  let test=(lev)=>{
   let H=Int32Array.from(W);
   for(let k=lev;k<opts.length;k++){
    let [x,ch]=opts[k];let u=ch.reduce((a,b)=>a|b,0);H[x]|=u;
    for(let v of fs)if(u>>v&1)H[v]|=1<<x;
   }
   for(let i=0;i<n;i++)if(!prelim(i,W,H))return false;
   for(let [t,m] of tipTests)if(pc(W[t]&m)>1||!(H[t]&m))return false;
   for(let k=0;k<P.length;k++){
    let hit=0;for(let i=0;i<n;i++)if(!(T[k]>>i&1)&&(W[i]&P[k]))hit|=1<<i;
    for(let i=0;i<n;i++)if((Z[k]>>i&1)&&pc(W[i]&P[k])==2&&(W[i]&hit))return false;
   }return true;
  };
  if(!test(0))continue;stat[2]++;
  let count=(lev)=>{
   if(lev==opts.length){stat[3]++;console.log(JSON.stringify([A,ds,al,dd,ww,typ,Array.from(W)]));return;}
   let [x,ch]=opts[lev];for(let m of ch){
    let old=W[x];let plus=m&~old;W[x]|=m;
    for(let v of fs)if(plus>>v&1)W[v]|=1<<x;
    if(test(lev+1))count(lev+1);
    for(let v of fs)if(plus>>v&1)W[v]&=~(1<<x);
    W[x]=old;
   }
  };count(0);
 }
 boards++;
}
rl.on('line',z=>one(JSON.parse(z)));
