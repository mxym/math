const bits=n=>n?bits(n&(n-1))+1:0, P=[...Array(12).keys()],pairs=[];for(let i=0;i<4;i++)for(let j=0;j<i;j++)pairs.push([i,j]);
const perm=a=>a.length?a.flatMap((x,i)=>perm(a.filter((_,k)=>i!=k)).map(s=>[x,...s])):[[]];
let outf=[],stats=[];
for(let [l,m,n]of [[0,3,3],[1,2,3],[2,2,2]]){
 const Q=[[0,l,m,n],[l,0,n,m],[m,n,0,l],[n,m,l,0]],G=Array(12).fill(0),omit=[];
 const edge=(x,y)=>{G[x]^=1<<y;G[y]^=1<<x};for(let i=0;i<4;i++){const a=[];for(let j=0;j<4;j++)if(i!=j)for(let k=0;k<3-Q[i][j];k++)a.push(j);omit.push(...a);for(let z=0;z<3;z++)edge(3*i+z,3*i+(z+1)%3);}
 let count=[0,0,0,0],systems=[];
 const evalg=()=>{count[0]++;for(let i of P)for(let j=0;j<i;j++)if(bits(G[i]&G[j])>2-( (G[i]>>j)&1))return;count[1]++;
 const quad=[],gr=[];let E=[];for(let i of P)for(let j=0;j<i;j++)if(G[i]>>j&1)E.push([i,j,((i/3)|0)==((j/3)|0)?1:2]);
 for(let a of P)for(let b=a+1;b<12;b++)for(let c=b+1;c<12;c++)for(let d=c+1;d<12;d++){let z=1<<a|1<<b|1<<c|1<<d;if([a,b,c,d].every(x=>bits(G[x]&z)==2)){quad.push(z);gr.push(E.map(([x,y],i)=>(z>>x&1)&&(z>>y&1)?i:-1).filter(i=>i>=0));}}
 if(quad.length<9)return;count[2]++;const used=Array(E.length).fill(0);
 function choose(k,pos,sel){if(!k){if(E.every((t,i)=>used[i]==t[2])){count[3]++;systems.push([G.slice(),sel.map(i=>quad[i])]);}return;}
 for(let i=pos;i+k<=quad.length;i++){if(gr[i].some(j=>used[j]>=E[j][2]))continue;for(let j of gr[i])used[j]++;choose(k-1,i+1,[...sel,i]);for(let j of gr[i])used[j]--;}}
 choose(9,0,[]);};
 function R(k){if(k==6){evalg();return;}let [i,j]=pairs[k],a=P.filter(x=>(x/3|0)==i&&omit[x]!=j),b=P.filter(x=>(x/3|0)==j&&omit[x]!=i);for(let p of perm(b)){a.forEach((x,u)=>edge(x,p[u]));R(k+1);a.forEach((x,u)=>edge(x,p[u]));}}
 R(0);stats.push([[l,m,n],count]);outf.push(...systems);}
console.log(stats);if(outf.length!=1)throw Error('need unique shape');const [g,f]=outf[0];if((g[0]>>3&1)||[8,11].some(y=>!(g[0]>>y&1)||!(g[3]>>y&1)))throw Error('missing witness');if(!f.includes((1<<1)|(1<<2)|(1<<4)|(1<<5)))throw Error('missing forced V rectangle');console.log('must add 0-3 from rim caps of square 1,2,4,5; already common 8,11');
