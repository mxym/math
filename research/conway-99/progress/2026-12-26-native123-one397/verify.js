const n=65536,R=[53,77,83,106,154,166,169,212],N=R.map(x=>x<<8).concat(R.map((x,j)=>R.reduce((t,y,i)=>t|(((y>>j)&1)<<i),0)));
const pc=new Uint8Array(n), ed=new Uint8Array(n),dm=new Uint8Array(n),df=new Uint8Array(n);const bc=x=>pc[x],id=x=>31-Math.clz32(x&-x);
for(let s=1;s<n;s++){let k=id(s),a=s&(s-1);pc[s]=pc[a]+1;ed[s]=ed[a]+bc(N[k]&a);dm[s]=Math.max(dm[a],bc(N[k]&a));for(let z=N[k]&a;z;z&=z-1)dm[s]=Math.max(dm[s],bc(s&N[id(z)]));}
for(let s=1;s<n;s++){let k=id(s),a=s&(s-1);df[s]=df[a];for(let z=a;z;z&=z-1)df[s]+=bc(N[k]&N[id(z)])==1}function shape(P,M,t){let F=255;let C=[P&F,P&(65280),M&F,M&(65280)],a=pc[C[0]],d=pc[C[1]],c=pc[C[2]],b=pc[C[3]];if(a+b-c-d!=t)return;if(t==7&&(!d||c))return;if(t==-7&&(!a||b))return;let e=0;for(let i=0;i<4;i++){let X=C[i],pos=i<2,opp=pos?M:P;let same=pos?P:M, need=(pos?6:2)*pc[X];for(let z=X;z;z&=z-1){let j=id(z),r=bc(opp&N[j]);if(r>(pos?7:3))return;need+=bc(same&N[j])-r;if(pos)e+=r}let U=(pos?17:6)-pc[opp];if(need>U+Math.min(U,df[X]))return}
return [a,b,c,d,e]}
let ts=[];for(let a=0;a<=3;a++)for(let b=0;b<=3-a;b++)ts.push([a,b]);let uniq=new Map(),ct=0;for(let P=0;P<n;P++)if(pc[P]<=6&&ed[P]==0){let sub=65535^P;for(let M=sub;;M=(M-1)&sub){if(ed[M]<=1 && shape(P,M,0)){++ct;let arr=Array(30+12).fill(0);const S=i=>(P>>i&1)?1:(M>>i&1)?-1:0;for(let k=0;k<16;k++){let a=bc(N[k]&P),b=bc(N[k]&M);if(S(k)==1&&b>2)throw Error();for(let z=N[k];z;z&=z-1){let s=S(id(z)),aa=a-(s==1),bb=b-(s==-1);let idx=ts.findIndex(([x,y])=>x==aa&&y==bb);arr[10*(S(k)+1)+idx]++}}
for(let i=0;i<16;i++)for(let j=0;j<i;j++)if((i>=8)!=(j>=8)&&!(N[i]>>j&1)){let nn=0;for(let z=N[i];z;z&=z-1)nn+=bc(N[id(z)]&N[j]);let a=S(i)+1,b=S(j)+1;let bcls=Math.max(a,b)*(Math.max(a,b)+1)/2+Math.min(a,b);arr[30+bcls]+=nn-4}
for(let i=0;i<16;i++)for(let j=0;j<i;j++)if((i>=8)==(j>=8)&&bc(N[i]&N[j])==1){let a=S(i)+1,b=S(j)+1;let bcls=Math.max(a,b)*(Math.max(a,b)+1)/2+Math.min(a,b);arr[36+bcls]++}
let key=arr.join(',');uniq.set(key,1+(uniq.get(key)||0))}if(!M)break}}

const weights=[7,24,0,0,0,41,0,0,0,0,18,19,0,0,0,25,0,0,0,0,72,46,0,0,0,0,0,0,0,0];
const gamma=[8182,-6462,-9120,-2680,-320,-1302,-64,-1502,-931,0,0,0,0];
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0); const assert=(ok,n)=>{if(!ok)throw Error(n)};
let low=Infinity;
for(let key of uniq.keys()){let a=key.split(',').map(Number),v=dot(weights,a)+32*a[30];low=Math.min(low,v);assert(v>=1152,'source price '+v)}
assert(ct===17381&&uniq.size===644,'source coverage');
const sg=[-1,0,1],pairs=[[-1,-1],[-1,0],[-1,1],[0,0],[0,1]];let Q=[],count=0,minSlack=Infinity;
for(let i=0;i<3;i++)for(let j=i;j<3;j++)for(let k=j;k<3;k++)Q.push([sg[i],sg[j],sg[k]]);
function comb(arr,n,fn,from=0,s=[]){if(!n){fn(s.slice());return}for(let i=from;i<=arr.length-n;i++){s.push(arr[i]);comb(arr,n-1,fn,i+1,s);s.pop()}}
function recur(a,min){if(a.length<7){for(let i=min;i<5;i++){a.push(i);recur(a,i);a.pop()}return}
 let tips=a.flatMap(x=>pairs[x]),P=tips.filter(t=>t===1).length,M=tips.filter(t=>t===-1).length;for(let r of sg){
 if(M-P!==2+4*r||(r===1&&P)||(r===-1&&M>1)||(r===0&&P>4)||a.filter(i=>i===0).length>1)continue;
 ++count;let cap=Array(30).fill(0);comb(a,3,ks=>{for(let i of pairs[ks[0]])for(let j of pairs[ks[1]])for(let k of pairs[ks[2]]){let z=[i,j,k],p=z.filter(t=>t===1).length,b=z.filter(t=>t===-1).length;cap[10*(r+1)+ts.findIndex(([u,v])=>u===p&&v===b)]++}});
 // E is scaled by 6 so proportional root signatures never use a noninteger.
 let eq6=[r===-1?6:0,r===0?6:0,r===1?6:0,r===-1&&M===1?6:0,r===0?3*P*(P-1):0];
 for(let tri of Q){let terms=[];for(let v of [...new Set(tri)]){let copy=tri.slice();copy.splice(copy.indexOf(v),1);let ix=pairs.findIndex(pair=>pair[0]===copy[0]&&pair[1]===copy[1]);let mult=tri.filter(c=>c===v).length;
 terms.push(v===r?6*a.filter(i=>i===ix).length/mult:0)}
 for(let i=1;i<terms.length;i++)eq6.push(terms[0]-terms[i]);}
 assert(eq6.length===13 && eq6.every(Number.isSafeInteger),'equations');
 let slack=-dot(gamma,eq6)-6*dot(weights,cap);assert(slack>=0,'star '+slack);minSlack=Math.min(minSlack,slack);
 }}
recur([],0);
const limit=-dot(gamma,[17,76,6,2,9,0,0,0,0,0,0,0,0])+32*10*(17*16/2-1);
assert(count===29&&limit===458178&&Math.floor(limit/1152)===397,'last price');
console.log('PASS',ct,'labeled 016 restrictions;',uniq.size,'full profile rows;',count,'root matched stars; min source price',low,'min sixfold star slack',minSlack,'; 1152 D <=',limit, 'so D<=397.');
