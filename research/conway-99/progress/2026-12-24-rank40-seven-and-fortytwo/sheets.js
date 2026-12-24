
const pc=a=>{let c=0;for(;a;a&=a-1)c++;return c}
function run(gi,vals){
 let n=(1+Math.sqrt(1+8*vals.length))/2,m=vals.length,ends=[],id=Array.from({length:n},()=>Array(n).fill(-1)),M=Array.from({length:n},()=>Array(n).fill(0));
 for(let i=0;i<n;i++)for(let j=0;j<i;j++){let z=ends.length;id[i][j]=id[j][i]=z;M[i][j]=M[j][i]=vals[z];ends.push([i,j])}
 let opts=Array.from({length:m},()=>[]),use=[];
 for(let c=1;c<1<<n;c++){let v=[];for(let i=0;i<n;i++)if(c>>i&1)v.push(i);if(v.length<2||v.length>6)continue;
  let q=[];for(let i of v)for(let j of v)if(i>j)q.push(id[i][j]);
  if(q.some(k=>vals[k]===0))continue;
  let good=true;
  for(let i of v)for(let j of v)if(i>j)for(let k of v)if(j>k&&M[i][j]===1&&M[i][k]===1&&M[j][k]===1)good=false;
  if(!good)continue;let ix=use.length;use.push({c,v,q});for(let k of q)opts[k].push(ix)
 }
 let H=Array(17).fill(0),nodes=0,keys=new Set;function walk(rem,d,lst,last){
  nodes++;if(d.some(x=>x>4)||lst.length>14)return;if(d.some((x,i)=>x===4&&rem.some((v,k)=>v&&ends[k].includes(i))))return;
  let best=null,bi=-1;
  for(let z=0;z<m;z++)if(rem[z]){let pp=opts[z].filter(ix=>ix>=last[z]&&use[ix].v.every(i=>d[i]<4)&&use[ix].q.every(k=>rem[k]));
   if(!pp.length)return;if(!best||pp.length<best.length){best=pp;bi=z}
  }
  if(bi<0){
   let cols=lst.map(k=>use[k].c);for(let i=0;i<n;i++)for(let r=d[i];r<4;r++)cols.push(1<<i);if(cols.length>14)return;
   while(cols.length<14)cols.push(0);cols.sort((a,b)=>a-b);let key=cols.join(':');if(keys.has(key))return;keys.add(key);H[0]++;
   console.log(JSON.stringify([gi,cols]));
   return
  }
  for(let ix of best){let u=use[ix],rr=rem.slice(),ds=d.slice(),ll=last.slice();for(let k of u.q)rr[k]--;for(let i of u.v)ds[i]++;ll[bi]=ix;
   walk(rr,ds,lst.concat([ix]),ll)
  }
 }walk(vals,Array(n).fill(0),[],Array(m).fill(0));console.error('gram',gi,keys.size,nodes)
}
require('readline').createInterface({input:process.stdin}).on('line',l=>run(...JSON.parse(l)));
