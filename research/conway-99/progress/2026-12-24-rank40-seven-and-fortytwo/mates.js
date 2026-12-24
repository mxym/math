
const pc=a=>{let n=0;for(;a;a&=a-1)n++;return n};
const n=8,tot=[0,0,0,0],lb=(i,j)=>(Math.min(i,j)*14+Math.max(i,j)),dig=(i,j)=>1n<<BigInt(lb(i,j));
function processBoard(gi,cols){
 tot[0]++;let S=[]; for(let f=0;f<n;f++)S.push(cols.reduce((s,v,i)=>s+((v>>f&1)<<i),0));
 let pairs=[];for(let i=0;i<n;i++)for(let j=0;j<i;j++)if(pc(S[i]&S[j])===1)pairs.push([S[i],S[j]]);
 let P=0n;for(let s of S)for(let i=0;i<14;i++)if(s>>i&1)for(let j=0;j<i;j++)if(s>>j&1)P|=dig(i,j);
 let groups=[...new Set(cols)],bag=groups.map(v=>cols.flatMap((x,i)=>x===v?[i]:[])),mp=Array(14).fill(-1),out=[];
 function gen(i,start){
  while(i<groups.length&&!bag[i].length)i++,start=i;
  if(i===groups.length){
   if(pairs.some(([a,b])=>{for(let i=0;i<14;i++)if((a>>i&1)&&(b>>mp[i]&1))return false;return true}))return;
   tot[1]++;let O=S.map(s=>{let gr=out.filter(z=>z.every(i=>!(s>>i&1)));if(gr.length!==3)throw Error('M');let r=[];
    for(let k=0;k<8;k++){let[a,b,c]=gr.map((z,i)=>k>>i&1?z.slice().reverse():z);
     let es=[[a[0],b[0]],[a[1],c[0]],[b[1],c[1]]];let m=es.reduce((s,v)=>s|dig(...v),0n);if(!(m&P))r.push([m,es])}return r});
   if(O.some(x=>!x.length))return;tot[2]++;
   function solve(U,taken,neg){if(!U.length){tot[3]++;console.log(JSON.stringify([gi,tot[0],tot[1],tot[3],out,S,neg]));return}
    let opts=U.map(i=>O[i].filter(([m])=>!(m&taken)));let j=0;for(let k=1;k<opts.length;k++)if(opts[k].length<opts[j].length)j=k;let v=U[j],T=U.filter(i=>i!==v);
    for(let [m,es]of opts[j]){neg[v]=es;solve(T,taken|m,neg)}
   }solve(S.map((_,j)=>j),0n,[]);return;
  }
  let a=bag[i].pop();for(let j=Math.max(i,start);j<groups.length;j++)if(bag[j].length&&!(groups[i]&groups[j])){
   let b=bag[j].pop();mp[a]=b;mp[b]=a;out.push([a,b]);gen(i,j);out.pop();bag[j].push(b)
  }bag[i].push(a)
 }gen(0,0)
}
require('readline').createInterface({input:process.stdin}).on('line',s=>processBoard(...JSON.parse(s))).on('close',()=>{console.error('TOTAL',tot);require('assert').deepStrictEqual(tot,[11,427,238,156])})
