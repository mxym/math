// Zhang, Yongxian. Last-seven e11 all-field inventory; Node.js, no dependencies.
function ham3(m){let a=[];let deg=[3,3, m==2?4:3],lim=Array(8).fill(0),go=(k,left,ds,wall)=>{if(k==8){if(!left&&ds.every((x,i)=>x==deg[i])&&wall.every(n=>n<=1))a.push(Array.from(lim));return}for(let n=0;n<=left;n++){let d=ds.map((z,i)=>z+n*(k>>i&1));if(d.some((v,i)=>v>deg[i]))break;let w=wall.map((z,i)=>z+n*((k&[3,5,6][i])==[3,5,6][i]));if(Math.max(...w)>1)break;lim[k]=n;go(k+1,left-n,d,w)}};go(0,7,[0,0,0],[0,0,0]);return a}

function runH3(m,Cp,Cn,limnodes=Infinity){
let pc=Array.from({length:1024},(_,i)=>i.toString(2).split("1").length-1),bit=(s,i)=>s>>i&1,finds=(d,n)=>Array.from({length:1<<n},(_,i)=>i).filter(x=>pc[x]==d),hi=Array(3).fill(0),hm=Array(3).fill(0);
let pm=Cp.flatMap((n,k)=>Array(n).fill(k)),nm=Cn.flatMap((n,k)=>Array(n).fill(k)); // 7+7 tails
let PR=Array(10).fill(0),NR=Array(10).fill(0);
for(let i=0;i<3;i++)if(i<m){PR[i]=1<<i;NR[i]=1<<i}
for(let i=0;i<7;i++)for(let j=0;j<3;j++){
if(bit(pm[i],j)){PR[3+i]|=1<<j;NR[j]|=1<<(3+i)}
if(bit(nm[i],j)){NR[3+i]|=1<<j;PR[j]|=1<<(3+i)}}
let la=0,fn=0,hiw=0,ex=null,frq={};
let choices=pm.map((s,i)=>finds(4-pc[s],7).filter(z=>{let full=(z<<3)|s;return PR.slice(0,3).every(v=>pc[v&full]<=2)}));
let marg=nm.map(v=>4-pc[v]),use=Array(7).fill(0),r=Array(7).fill(0);
// selected U on P side, opposite U on N side. Outside V_i (old minus shore) x sees 3 on each.
let sets=finds(4,7).map(x=>x<<3);
let us=sets.map(mask=>({mask,cs:[0,1,2,3,4,5,6,7,8,9].filter(j=>bit(mask,j))})),popset=new Uint16Array(1024);
function setsR(rows){
 let res=[];for(let id=0;id<sets.length;id++){
 let U=sets[id],ones=0,zero=0,two=0,ok=true;
 for(let j=0;j<10;j++){let z=pc[rows[j]&U];if(z==0){zero|=1<<j;if(j<3||pc[zero]>1){ok=false;break}}else if(z==1)ones|=1<<j;else if(z==2)two|=1<<j;else {ok=false;break}}
 if(!ok|| (zero?pc[ones]!=2:pc[ones]!=4))continue;
 if(pc[ones&7]>1)continue;
 res.push([U,!!zero,ones,zero]);
 }return res}
function F(rows,U,V){
 let score=0;for(let x=U;x;){let a=x&-x; x^=a;let v=rows[31-Math.clz32(a)]&(~V&1023);for(let y=x;y;){let b=y&-y;y^=b;let w=rows[31-Math.clz32(b)]&(~V&1023);if(pc[v&w]==2)score+=pc[v]+pc[w]-4;}} // both large-shore middle endpoints have degree2; weight is du+dv-4.
 return score}
function evalBoard(){fn++;let pos=setsR(NR),neg=setsR(PR);let count=0,h=0;let totflag=0;
 for(let [U,b1,o,z]of pos)for(let [V,b2,o2,z2]of neg){if(b1&&b2)continue;if((V&z)!=z||(U&z2)!=z2||pc[V&o]!=(b1?1:3)||pc[U&o2]!=(b2?1:3))continue;count++;
 let F1=F(PR,U,V),F2=F(NR,V,U);
 let pr=(b1||b2)?1:2;h+=pr*(F1+F2);totflag+=(F1+F2)>0;}
 hi[0]=Math.max(hi[0],count);hi[1]=Math.max(hi[1],totflag);if(h>hiw){hiw=h;ex=[PR.slice(),NR.slice(),count]}}
function go(i){if(++la>limnodes)return;
 if(i==7){evalBoard();return}
 let maxr=(i>0&&pm[i]==pm[i-1])?r[i-1]:128;for(let g of choices[i]){
 if(g>maxr)continue;let good=true;
 for(let j=0;j<7;j++){if(bit(g,j)&&use[j]>=marg[j]||!bit(g,j)&&marg[j]-use[j]>6-i){good=false;break}}
 if(!good)continue;let old=PR[3+i];let p=old|(g<<3);
 for(let j=0;j<i;j++)if(pc[p&PR[3+j]]>2){good=false;break}if(!good)continue;
 // optional canonical perm for columns sharing type: column prefix vectors by sorted type, first unequal bit decreasing
 for(let j=1;j<7;j++)if(nm[j]==nm[j-1]&&(NR[3+j]>>3)==(NR[2+j]>>3)&&bit(g,j)<bit(g,j-1)){good=false;break}if(!good)continue;
 for(let j=0;j<7;j++)if(bit(g,j)){let n=NR[3+j]|(1<<(3+i));for(let k=0;k<3;k++)if(pc[n&NR[k]]>2){good=false;break}for(let k=0;k<j;k++)if(bit(g,k)&&pc[n&(NR[3+k]|(1<<(3+i)))]>2){good=false;break}if(!good)break}
 if(!good)continue;r[i]=g;PR[3+i]=p;for(let j=0;j<7;j++)if(bit(g,j)){use[j]++;NR[3+j]|=1<<(3+i)};go(i+1);for(let j=0;j<7;j++)if(bit(g,j)){use[j]--;NR[3+j]^=1<<(3+i)}PR[3+i]=old;
 if(la>limnodes)break;}
}
go(0);return {nodes:la,boards:fn,hi,hiw,ex}}
function rrflex(n,m){
 let pop=Array.from({length:64},(_,i)=>i.toString(2).split("1").length-1),
 U=Array.from({length:(1<<n)},(_,i)=>i).filter(i=>pop[i]==4),V=Array.from({length:(1<<m)},(_,i)=>i).filter(i=>pop[i]==4);
 let R=Array(n).fill(0),C=Array(m).fill(0),nmat=0,max=0,mxc=0,opt=null,counts={};
 let ds=(a)=>{let h=[0,0,0,0,0];for(let x of a){if(x>2)return -1;++h[x]}if(h[1]==3&&h[2]==1)return 0;if(h[1]==1&&h[2]==2&&h[0]==1)return 1;return -1};
 function go(i,lo){if(i==n){nmat++;let sum=0,cnt=0;for(let u of U)for(let v of V){let a=[],b=[],l=[],k=[];for(let j=0;j<n;j++)((u>>j&1)?a:l).push(pop[R[j]&v]);for(let j=0;j<m;j++)((v>>j&1)?b:k).push(pop[C[j]&u]);let A=ds(a),B=ds(b);if(A<0||B<0||A+B>1)continue;
 let Rable=t=>t.every(z=>z==1||z==2)&&t.filter(z=>z==1).length<=1;
 let Qable=t=>t.every(z=>z>=1&&z<=3)&&t.filter(z=>z==1).length<=2&&t.filter(z=>z==3).length<=1;
 let q= -1;if(Rable(l)&&Rable(k))q=0;else if(Rable(l)&&Qable(k)||Rable(k)&&Qable(l))q=1;
 if(q<0)continue;cnt++;
 // count doubled total F (allows two inverse completions). Even if QRR and QQR both possible for this M-only cut, actual old large profiles after knowing all f are fixed.
 let c=q?21:A+B?(n+m==10?28:34):n+m==10?52:60;sum+=c;
 }
 if(sum>max){max=sum;opt=R.slice()}mxc=Math.max(mxc,cnt);return}
 let mask=1<<i;for(let r=lo;r<(1<<m);r++){if(pop[r]>4)continue;let ok=true;for(let j=0;j<i;j++)if(pop[r&R[j]]>2)ok=false;for(let j=0;j<m;j++)if(r>>j&1){if(pop[C[j]]==4)ok=false;for(let k=0;k<j;k++)if((r>>k&1)&&pop[C[j]&C[k]]>=2)ok=false}
 if(!ok)continue;R[i]=r;for(let j=0;j<m;j++)if(r>>j&1)C[j]|=mask;go(i+1,r);for(let j=0;j<m;j++)if(r>>j&1)C[j]^=mask}
 }go(0,0);return {n,m,nmat,max,mxc,opt}}
const assert=require("node:assert/strict");
function own(){
let pc=Array.from({length:64},(_,i)=>i.toString(2).split("1").length-1);let H={};
for(let small of [[2,3,3,3],[2,2,3,4]]){let cand=small.map(d=>pc.map((x,i)=>x==d?i:-1).filter(i=>i>=0)),r=[];
function go(j){if(j<4){for(let t of (j==0?[cand[j][0]]:cand[j])){r.push(t);go(j+1);r.pop()}return}let c=Array.from({length:6},(_,i)=>r.reduce((s,v)=>s+(v>>i&1),0)),sr=c.slice().sort().join();if(!["1,2,2,2,2,2","1,1,2,2,2,3"].includes(sr))return;let q=c.filter(z=>z==1).length-1;for(let i=0;i<6;i++)for(let j=0;j<i;j++)if(r.filter(x=>(x>>i&1)&&(x>>j&1)).length>2)return;let w=0;for(let i=0;i<4;i++)for(let k=0;k<i;k++){let z=r[i]&r[k];if(pc[z]>2)return;if(pc[z]==2){let sum=0;for(let j=0;j<6;j++)if(z>>j&1)sum+=c[j];w+=pc[r[i]]+pc[r[k]]+sum-8}}let leaves=c.map((v,i)=>v==1?i:-1).filter(i=>i>=0),sep=q&&!r.some(x=>leaves.every(l=>x>>l&1)),k=[small[3],q,Number(sep)].join("/");H[k]=Math.max(H[k]||0,w)}
go(0)}return H}
let o=own();console.log("own-shore maximum F by small/Q/distinct leaf parents:",o);assert.deepEqual(o,{"3/0/0":3,"3/1/0":9,"3/1/1":6,"4/0/0":5,"4/1/0":6,"4/1/1":7});
let pro=[];for(let m of [2,3]){let H=ham3(m);let perm=[[0,1,2],[1,0,2],...(m==3?[[0,2,1],[1,2,0],[2,0,1],[2,1,0]]:[])];let permC=(c,p)=>{let d=Array(8).fill(0);for(let i=0;i<8;i++){let z=0;for(let k=0;k<3;k++)if(i>>k&1)z|=1<<p[k];d[z]=c[i]}return H.findIndex(x=>x+''==d+'')};let seen=new Set();for(let i=0;i<H.length;i++)for(let j=0;j<H.length;j++){if(seen.has(i+','+j))continue;let orb=new Set();for(let p of perm){let a=permC(H[i],p),b=permC(H[j],p);assert.ok(a>=0&&b>=0);orb.add(a+','+b);orb.add(b+','+a)}for(let v of orb)seen.add(v);pro.push([m,i,j,orb.size]);}assert.equal(seen.size,H.length**2)}
assert.deepEqual(pro,[[2,0,0,1],[3,0,0,3],[3,0,1,6],[3,0,3,6],[3,0,4,6],[3,3,3,1],[3,3,4,2],[3,4,4,1]]);let expected=[[222742,45389,21,18,140],[39492,5652,27,27,176],[41250,5428,25,25,176],[17723,2482,17,17,89],[157028,23238,21,21,137],[11623,1551,12,8,32],[80171,10567,13,13,62],[626135,109532,18,16,98]];
for(let t=0;t<pro.length;t++){let [m,i,j,sz]=pro[t],H=ham3(m),a=runH3(m,H[i],H[j]);let row=[a.nodes,a.boards,...a.hi.slice(0,2),a.hiw];console.log("RRR",pro[t],row);assert.deepEqual(row,expected[t])}
let cases=[[4,4,2494,60,1],[5,4,7198,240,4],[6,4,16100,416,10],[5,5,126031,648,18]];
for(let [n,m,tot,max,cap]of cases){let x=rrflex(n,m);console.log("Q",n,m,x.nmat,x.max,x.mxc);assert.deepEqual([x.nmat,x.max,x.mxc],[tot,max,cap])}
assert.deepEqual([704,2*704+8*324,3*704+8*(324+120+30),4*704+8*3*(120+30)],[704,4000,5904,6416]);console.log("PASS");
