{const n=65536,R=[53,77,83,106,154,166,169,212],N=R.map(x=>x<<8).concat(R.map((x,j)=>R.reduce((t,y,i)=>t|(((y>>j)&1)<<i),0)));
const pc=new Uint8Array(n), ed=new Uint8Array(n),dm=new Uint8Array(n),df=new Uint8Array(n);const bc=x=>pc[x],id=x=>31-Math.clz32(x&-x);
for(let s=1;s<n;s++){let k=id(s),a=s&(s-1);pc[s]=pc[a]+1;ed[s]=ed[a]+bc(N[k]&a);dm[s]=Math.max(dm[a],bc(N[k]&a));for(let z=N[k]&a;z;z&=z-1)dm[s]=Math.max(dm[s],bc(s&N[id(z)]));}
for(let s=1;s<n;s++){let k=id(s),a=s&(s-1);df[s]=df[a];for(let z=a;z;z&=z-1)df[s]+=bc(N[k]&N[id(z)])==1}function shape(P,M,t){let F=255;let C=[P&F,P&(65280),M&F,M&(65280)],a=pc[C[0]],d=pc[C[1]],c=pc[C[2]],b=pc[C[3]];if(a+b-c-d!=t)return;if(t==7&&(!d||c))return;if(t==-7&&(!a||b))return;let e=0;for(let i=0;i<4;i++){let X=C[i],pos=i<2,opp=pos?M:P;let same=pos?P:M, need=(pos?6:2)*pc[X];for(let z=X;z;z&=z-1){let j=id(z),r=bc(opp&N[j]);if(r>(pos?7:3))return;need+=bc(same&N[j])-r;if(pos)e+=r}let U=(pos?17:6)-pc[opp];if(need>U+Math.min(U,df[X]))return}
return [a,b,c,d,e]}
let ts=[];for(let a=0;a<=3;a++)for(let b=0;b<=3-a;b++)ts.push([a,b]);let uniq=new Map(),ct=0;for(let P=0;P<n;P++)if(pc[P]<=6&&ed[P]==0){let sub=65535^P;for(let M=sub;;M=(M-1)&sub){if(ed[M]<=1 && shape(P,M,0)){++ct;let arr=Array(30+12+27).fill(0);const S=i=>(P>>i&1)?1:(M>>i&1)?-1:0;for(let k=0;k<16;k++){let a=bc(N[k]&P),b=bc(N[k]&M);if(S(k)==1&&b>2)throw Error();for(let z=N[k];z;z&=z-1){let s=S(id(z)),aa=a-(s==1),bb=b-(s==-1);let idx=ts.findIndex(([x,y])=>x==aa&&y==bb);arr[10*(S(k)+1)+idx]++}}
for(let i=0;i<16;i++)for(let j=0;j<i;j++)if((i>=8)!=(j>=8)&&!(N[i]>>j&1)){let nn=0;for(let z=N[i];z;z&=z-1)nn+=bc(N[id(z)]&N[j]);let a=S(i)+1,b=S(j)+1;let bcls=Math.max(a,b)*(Math.max(a,b)+1)/2+Math.min(a,b);arr[30+bcls]+=nn-4;
for(const [p,q]of [[i,j],[j,i]])for(let zz=N[p];zz;zz&=zz-1){let x=id(zz);if(bc(N[x]&N[q])===2)arr[42+9*(S(p)+1)+3*(S(q)+1)+S(x)+1]++}}
for(let i=0;i<16;i++)for(let j=0;j<i;j++)if((i>=8)==(j>=8)&&bc(N[i]&N[j])==1){let a=S(i)+1,b=S(j)+1;let bcls=Math.max(a,b)*(Math.max(a,b)+1)/2+Math.min(a,b);arr[36+bcls]++}
let key=arr.join(',');uniq.set(key,1+(uniq.get(key)||0))}if(!M)break}}

const weights=[53,139,0,0,0,257,0,0,0,0,122,124,0,0,0,146,4,0,0,0,479,316,0,0,0,0,0,0,0,0];
const gamma=[-14550,-33392,-45738,2043,-1824,0,-12950,-1260,-7652,0,0,12604,0];
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0); const assert=(ok,n)=>{if(!ok)throw Error(n)};
const extra=[342,798,0,0,0,1446,0,0,0,0,684,684,0,0,0,864,0,0,0,0,2646,1728,0,0,0,0,0,0,0,0,684,684,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,180,0,0,0,0,10374,0,0],gammaExtra=[169506,0,11730,-48747,1776,-31008,41260,-29868,7014,0,0,-42456,0];const dotE=(a,b)=>a.reduce((s,z,i)=>s+z*b[i],0);
let low=Infinity;let lowE=Infinity;
for(let key of uniq.keys()){let a=key.split(',').map(Number),v=dot(weights,a)+126*(a[42]+a[43])+18*a[42+25];let e=dotE(a.slice(0,30).concat(a.slice(42)),extra);lowE=Math.min(lowE,e);assert(e>=43776,'source joint');low=Math.min(low,v);assert(v>=7808,'source price '+v)}
assert(ct===17381&&uniq.size===897,'source coverage');
const sg=[-1,0,1],pairs=[[-1,-1],[-1,0],[-1,1],[0,0],[0,1]];let Q=[],count=0,minSlack=Infinity;
for(let i=0;i<3;i++)for(let j=i;j<3;j++)for(let k=j;k<3;k++)Q.push([sg[i],sg[j],sg[k]]);
function comb(arr,n,fn,from=0,s=[]){if(!n){fn(s.slice());return}for(let i=from;i<=arr.length-n;i++){s.push(arr[i]);comb(arr,n-1,fn,i+1,s);s.pop()}}
function recur(a,min){if(a.length<7){for(let i=min;i<5;i++){a.push(i);recur(a,i);a.pop()}return}
 let tips=a.flatMap(x=>pairs[x]),P=tips.filter(t=>t===1).length,M=tips.filter(t=>t===-1).length;for(let r of sg){
 if(M-P!==2+4*r||(r===1&&P)||(r===-1&&M>1)||(r===0&&P>2)||a.filter(i=>i===0).length>1)continue;
 ++count;let cap=Array(30).fill(0);comb(a,3,ks=>{for(let i of pairs[ks[0]])for(let j of pairs[ks[1]])for(let k of pairs[ks[2]]){let z=[i,j,k],p=z.filter(t=>t===1).length,b=z.filter(t=>t===-1).length;cap[10*(r+1)+ts.findIndex(([u,v])=>u===p&&v===b)]++}});
 // E is scaled by 6 so proportional root signatures never use a noninteger.
 let eq6=[r===-1?6:0,r===0?6:0,r===1?6:0,r===-1&&M===1?6:0,r===0?3*P*(P-1):0];
 for(let tri of Q){let terms=[];for(let v of [...new Set(tri)]){let copy=tri.slice();copy.splice(copy.indexOf(v),1);let ix=pairs.findIndex(pair=>pair[0]===copy[0]&&pair[1]===copy[1]);let mult=tri.filter(c=>c===v).length;
 terms.push(v===r?6*a.filter(i=>i===ix).length/mult:0)}
 for(let i=1;i<terms.length;i++)eq6.push(terms[0]-terms[i]);}
 assert(eq6.length===13 && eq6.every(Number.isSafeInteger),'equations');
 let charge=0,sup=Array(27).fill(0);
 for(let j0 of a){let w=[r,...pairs[j0]];for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){let x=w[j],p=w[i];for(let q of sg){let k=9*(p+1)+3*(q+1)+x+1,pr=(k===0||k===1)?126:k===25?18:0;let pop=q===-1?17:q===1?6:76,deg=q===-1?M:q===1?P:14-M-P;sup[k]+=((i===0?pop+w.filter(c=>c===q).length:0)-deg);charge+=pr*((i===0?pop+w.filter(c=>c===q).length:0)-deg);}}}
 let cplus=r===1&&a.includes(0)?1:0;let sx=dotE(gammaExtra,eq6)-9228*cplus-dotE(cap.concat(sup),extra);assert(sx>=0,'root joint '+sx);let slack=-dot(gamma,eq6)-6*(dot(weights,cap)+charge);assert(slack>=0,'star '+slack);minSlack=Math.min(minSlack,slack);
 }}
recur([],0);
const limit=-dot(gamma,[17,76,6,2,9,0,0,0,0,0,0,0,0]);
assert(count===17&&limit===3071900&&Math.floor(limit/7808)===393,'last price');
console.log('PASS',ct,'labeled 016 restrictions;',uniq.size,'full profile rows;',count,'root matched stars; min source price',low,'min sixfold star slack',minSlack,'; 7808 D <=',limit, 'so D<=393.');


}
{const R=Array.from({length:7},(_,i)=>[2,4,5,6].reduce((x,k)=>x|1<<((i+k)%7),0)),N=R.map(x=>x<<7).concat(R.map((x,j)=>R.reduce((t,y,i)=>t|(((y>>j)&1)<<i),0))),n=16384, pc=new Uint8Array(n),ed=new Uint8Array(n);let id=s=>31-Math.clz32(s&-s);
for(let s=1;s<n;s++){let k=id(s),t=s&(s-1);pc[s]=pc[t]+1;ed[s]=ed[t]+pc[N[k]&t]}
let weights=[7,24,0,0,0,41,0,0,0,0,18,19,0,0,0,25,0,0,0,0,72,46,0,0,0,0,0,0,0,0],ts=[];for(let a=0;a<=3;a++)for(let b=0;a+b<=3;b++)ts.push([a,b]);
let boards=new Set();let L=Infinity,ne=0,ct=0,wt={},ex;
for(let P=0;P<n;P++)if(pc[P]<=6&&ed[P]==0){let rest=n-1-P;for(let M=rest;;M=(M-1)&rest){if(ed[M]<=1){let good=true;for(let [X,opp,own,s] of [[P&127,M,P,6],[P&16256,M,P,6],[M&127,P,M,2],[M&16256,P,M,2]]){let need=0;for(let u=X;u;u&=u-1){let i=id(u);need+=s+pc[N[i]&own]-pc[N[i]&opp];if(pc[N[i]&opp]>(s==6?6:3))good=false}if(need>(s==6?17:6)-pc[opp])good=false}if(good){ct++;const col=k=>(P>>k&1)?1:(M>>k&1)?-1:0;let cost=0, out=Array(63).fill(0);
for(let i=0;i<14;i++){let a=pc[N[i]&P],b=pc[N[i]&M];for(let u=N[i];u;u&=u-1){let c=col(id(u)),j=ts.findIndex(([x,y])=>x==a-(c==1)&&y==b-(c==-1));cost+=weights[10*(1+col(i))+j];out[10*(1+col(i))+j]++}}
let opp=0;for(let z=M&127;z;z&=z-1)opp+=pc[(~N[id(z)])&(16256&M)];
cost+=128*opp;let sign=pc[P&127]-pc[P&16256]-pc[M&127]+pc[M&16256];if(sign==0 || Math.abs(sign)==7){for(let p=0;p<7;p++)for(let q=7;q<14;q++)if(!(N[p]>>q&1)){let i=col(p)+1,j=col(q)+1,a=Math.max(i,j);out[57+a*(a+1)/2+Math.min(i,j)]++}
for(let p=0;p<14;p++)for(let q=0;q<14;q++)if((p<7)!=(q<7)&&!(N[p]>>q&1))for(let u=N[p];u;u&=u-1){let x=id(u);if(pc[N[x]&N[q]]!=2)throw Error('bad');out[30+9*(col(p)+1)+3*(col(q)+1)+col(x)+1]++}boards.add(Math.abs(sign)+':'+out.join(','))}let k='s'+sign;wt[k]=Math.min(wt[k]||999999,cost);if(cost<L){L=cost;ex=[P,M,opp,sign]}}}if(!M)break}}
if(ct!==56155||wt.s0!==1008||wt.s7!==154||wt['s-7']!==154||Object.keys(wt).some(k=>Math.abs(+k.slice(1))>=14))throw Error('Fano replay');
console.log('PASS',ct,'necessary labeled 14-site restrictions, minimum tariff at angle 0/+7/-7:',wt.s0,wt.s7,wt['s-7'],'; therefore 1152D+154L+854L0<=458178');


const coeff=[342,798,0,0,0,1446,0,0,0,0,684,684,0,0,0,864,0,0,0,0,2646,1728,0,0,0,0,0,0,0,0,684,684,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,180,0,0,0,0,10374,0,0],gam=[169506,0,11730,-48747,1776,-31008,41260,-29868,7014,0,0,-42456,0];const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let m=Infinity;for(const k of boards){const b=k.split(':')[1].split(',').map(Number),v=dot(b,coeff);m=Math.min(m,v);if(v<38304)throw Error('Fano tariff');}
const B=dot(gam,[17*6,76*6,6*6,2*6,9*6,0,0,0,0,0,0,0,0])+10374*66;
if(B-9228-38304*25!==352931*48||43776*387+9228+38304*25-B!==624)throw Error('final accounting '+B+' gap '+(43776*387+9228+38304*25-B));
console.log('PASS Fano profiles',boards.size,'min',m,'; budget',B,'; D <= 352931/912 < 387 for cap-positive Y, L>=25');
}
