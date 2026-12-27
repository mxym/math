const adj=Array.from({length:21},()=>Array(21).fill(0)), pairs = []; const cn=(x,y)=>adj[x][y]=adj[y][x]=1;cn(0,1);
for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){let k=(i<2 && j>=2)?2:1;for(let n=0;n<k;n++){let v=5+pairs.length;pairs.push([i,j]);cn(v,i);cn(v,j)}}
const sgn=x=>x<5?1:-1, nodes=[];
for(let q=0;q<5;q++)for(let s=q+1;s<5;s++)if(!adj[q][s])for(let p=5;p<21;p++)if(!adj[p][q]&&!adj[p][s]){
const I=[p,q,s],v=x=>x===p?1:(x===q||x===s?-1:0),K=(a,b)=>a===b?3:-adj[a][b],S=Array.from({length:21},(_,x)=>sgn(x)+I.reduce((r,i)=>r+K(x,i)*v(i),0));
const commonP=S.flatMap((a,i)=>a===2?[i]:[]),commonN=S.flatMap((a,i)=>a===-2?[i]:[]);
if(commonP.length>2||commonN.length!==2||!commonP.includes(p)||!commonN.includes(q)||!commonN.includes(s))throw "bad";
const shape=q<=1?1:2;if(shape===1&&commonP.length!==2)continue;if(shape===2&&commonP.length!==1)throw 'bad';
nodes.push({q,s,p,I,v,K,S,shape,commonP,commonN});}
const crit=(a,b)=>{let c=0;for(let x of a.I)for(let y of b.I)c+=a.v(x)*a.K(x,y)*b.v(y);
return c;};
function cliques(N,compatible,visit) {function go(q,k){visit(q,k);for(let i=0;i<k.length;i++){let v=k[i],left=k.slice(i+1).filter(t=>compatible[v][t]);go(q.concat([v]),left)}}go([],Array.from({length:N},(_,i)=>i))}
const G=nodes.map((a,i)=>nodes.map((b,j)=>{if(i===j||![1,3,5].includes(crit(a,b)))return false;if(a.shape===1&&b.shape===1&&a.s===b.s&&a.q!==b.q)return false;return true;}));let H={};
cliques(nodes.length,G,k=>{let a=k.filter(i=>nodes[i].shape===1).length,b=k.length-a;H[a+'_'+b]=(H[a+'_'+b]||0)+1});
const exact={"0_0":1,"1_0":6,"2_0":12,"3_0":8,"3_1":36,"2_1":72,"2_2":24,"1_1":54,"1_2":72,"1_3":48,"0_1":15,"0_2":48,"0_3":64};if(nodes.length!==21||Object.keys(H).length!==Object.keys(exact).length||Object.keys(H).some(k=>H[k]!==exact[k]))throw new Error(JSON.stringify(H));console.log('PASS: 21 labelled potential receipts, no five-receipt account;',H);