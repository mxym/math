const R=Array.from({length:7},(_,i)=>[2,4,5,6].reduce((x,k)=>x|1<<((i+k)%7),0)),N=R.map(x=>x<<7).concat(R.map((x,j)=>R.reduce((t,y,i)=>t|(((y>>j)&1)<<i),0))),n=16384, pc=new Uint8Array(n),ed=new Uint8Array(n);let id=s=>31-Math.clz32(s&-s);
for(let s=1;s<n;s++){let k=id(s),t=s&(s-1);pc[s]=pc[t]+1;ed[s]=ed[t]+pc[N[k]&t]}
let weights=[7,24,0,0,0,41,0,0,0,0,18,19,0,0,0,25,0,0,0,0,72,46,0,0,0,0,0,0,0,0],ts=[];for(let a=0;a<=3;a++)for(let b=0;a+b<=3;b++)ts.push([a,b]);
let L=Infinity,ne=0,ct=0,wt={},ex;
for(let P=0;P<n;P++)if(pc[P]<=6&&ed[P]==0){let rest=n-1-P;for(let M=rest;;M=(M-1)&rest){if(ed[M]<=1){let good=true;for(let [X,opp,own,s] of [[P&127,M,P,6],[P&16256,M,P,6],[M&127,P,M,2],[M&16256,P,M,2]]){let need=0;for(let u=X;u;u&=u-1){let i=id(u);need+=s+pc[N[i]&own]-pc[N[i]&opp];if(pc[N[i]&opp]>(s==6?6:3))good=false}if(need>(s==6?17:6)-pc[opp])good=false}if(good){ct++;const col=k=>(P>>k&1)?1:(M>>k&1)?-1:0;let cost=0;
for(let i=0;i<14;i++){let a=pc[N[i]&P],b=pc[N[i]&M];for(let u=N[i];u;u&=u-1){let c=col(id(u)),j=ts.findIndex(([x,y])=>x==a-(c==1)&&y==b-(c==-1));cost+=weights[10*(1+col(i))+j]}}
let opp=0;for(let z=M&127;z;z&=z-1)opp+=pc[(~N[id(z)])&(16256&M)];
cost+=128*opp;let sign=pc[P&127]-pc[P&16256]-pc[M&127]+pc[M&16256];let k='s'+sign;wt[k]=Math.min(wt[k]||999999,cost);if(cost<L){L=cost;ex=[P,M,opp,sign]}}}if(!M)break}}
if(ct!==56155||wt.s0!==1008||wt.s7!==154||wt['s-7']!==154||Object.keys(wt).some(k=>Math.abs(+k.slice(1))>=14))throw Error('Fano replay');
console.log('PASS',ct,'necessary labeled 14-site restrictions, minimum tariff at angle 0/+7/-7:',wt.s0,wt.s7,wt['s-7'],'; therefore 1152D+154L+854L0<=458178');