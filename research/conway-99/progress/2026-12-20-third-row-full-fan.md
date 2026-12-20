# Full third-row fan over one fixed Conway prefix

Research progress, 2026-12-20. Zhang, Yongxian. This extends the [single-D census](2026-12-20-three-row-prefix-census.md): the same labeled first two exterior rows and independent position of the third point are fixed, but now its D column is unrestricted among the 963 degree-compatible profiles.

| Stage | Rows |
| --- | ---: |
| Enumerated simple third adjacency rows | 8,144,344 |
| Survive the known common-neighbor caps, pair Gram and three-column PSD tests | 2,971,034 |
| Survive the saturated-sign-cycle check | 2,469,499 |
| Survive individual pairwise Q/R allocations | 2,460,446 |
| Survive a joint Q/R allocation of the three columns and shared quotas | 2,191,257 |

The sign-cycle step discards 501,535 of the previous survivors. The original fixed-D subtotal is recovered. These are counts over this fixed labeled prefix only; surviving three-row charts need not admit any full graph. The Node script enumerates the degree-constrained simple rows and counts the successive gates. No estimated global reduction or run-time gain is claimed.

```javascript
function census(lo,hi){let P=[],sA=[[0,7],[2,9],[4,8],[5,6],[6,11],[7,10],[8,11],[9,10]],sB=[[0,6],[0,10],[1,4],[2,8],[2,11],[3,9],[5,10],[7,11]],roots=[[0,2],[4,6],[8,10]],Dy=[1,3,4,5],Dz=[1,3,8,9],key=([a,b])=>12*a+b,ix=Array(144).fill(-1),seq=arr=>arr.reduce((s,x)=>s|(1<<x),0),pc=Array(4096).fill(0);for(let i=1;i<4096;i++)pc[i]=pc[i>>1]+(i&1);for(let i=0;i<12;i++)for(let j=i+1;j<12;j++)if((i^1)!==j){ix[key([i,j])]=P.length;P.push([i,j]);}let r=roots.map(e=>ix[key(e)]),a=sA.map(e=>ix[key(e)]),b=sB.map(e=>ix[key(e)]),mm=P.map(p=>+a.includes(ix[key(p)])+2*+b.includes(ix[key(p)])),edges=P.map(p=>seq(p)),ym=seq(Dy),zm=seq(Dz),W=seq(roots[2]),dcap=Array.from({length:12},(_,i)=>2-Number(!!(W&(1<<i)))-Number(!!(W&(1<<(i^1)))));let profiles=[];function vals(pr,k,z){if(k===12){if(z===0)profiles.push(pr.slice());return}for(let d=0;d<=Math.min(z,dcap[k]);d++){pr[k]=d;vals(pr,k+1,z-d);}}vals([],0,4);let ori=(ss,dd)=>{let a=[];for(let q=ss;;q=(q-1)&ss){let p=q|dd, n=(ss^q)|dd;if(pc[p]===2&&pc[n]===2)a.push([q,ss^q,p,n]);if(!q)break}return a},OY=ori(ym,0),OZ=ori(zm,0),ip=(u,v)=>pc[u[0]&v[0]]+pc[u[1]&v[1]]-pc[u[0]&v[1]]-pc[u[1]&v[0]],ppair=(u,v)=>pc[u[2]&v[2]]<=1&&pc[u[3]&v[3]]<=1,YZ=[];for(let y of OY)if(y[0]&2)for(let z of OZ)if(ip(y,z)===2&&ppair(y,z))YZ.push([y,z]);
const totals=Array(8).fill(0),agg={},detail={};hi=Math.min(hi,profiles.length);for(let id=lo;id<hi;id++){let D=profiles[id],d=D.map((z,i)=>dcap[i]-z),sm=seq(D.map((w,i)=>w===1?i:12))&4095,dd=seq(D.map((w,i)=>w===2?i:12))&4095,OW=ori(sm,dd),x1=pc[sm&ym],x2=pc[sm&zm],s1=x1+2*pc[dd&ym],s2=x2+2*pc[dd&zm],look=[];let vec=Array(8).fill(0);
for(let ca=0;ca<=2;ca++){look[ca]=[];for(let cb=0;cb<=2;cb++){let k1=4-2*ca-s1,k2=4-2*cb-s2,ok1=Math.abs(k1)<=x1&&Math.abs(k2)<=x2&&((k1-x1)%2===0)&&((k2-x2)%2===0),gdiag=pc[sm],det=12*gdiag-4*k1*k1-4*k2*k2+4*k1*k2,ok2=ok1&&det>=0&&(4*gdiag>=k1*k1)&&(4*gdiag>=k2*k2),kbad=ok2&&(ym&zm&sm)&&Math.abs(k1)===x1&&Math.abs(k2)===x2&&k1*k2<0,easy=ok2&&OY.some(y=>OW.some(w=>ppair(y,w)&&ip(y,w)===k1))&&OZ.some(z=>OW.some(w=>ppair(z,w)&&ip(z,w)===k2)),real=easy&&YZ.some(([y,z])=>OW.some(w=>ppair(y,w)&&ppair(z,w)&&ip(y,w)===k1&&ip(z,w)===k2&&(!(y[2]&z[2]&w[2])||!(y[3]&z[3]&w[3]))));look[ca][cb]=[ok1,ok2,kbad,easy,real];}}
function leaf(ca,cb,bad){vec[0]++;if(bad||ca>2||cb>2)return;vec[1]++;let [pair,psd,cycle,easy,exact]=look[ca][cb];if(!pair)return;vec[2]++;if(!psd)return;vec[3]++;if(!cycle)vec[4]++;if(easy)vec[5]++;if(!cycle&&easy)vec[6]++;if(exact)vec[7]++;}
function dfs(i,ca,cb,mA,mB,bad){while(i<12&&d[i]===0)i++;if(i===12){leaf(ca,cb,bad);return}let need=d[i];function opt(start,k,x,y,aa,bb,no){if(k===0){d[i]=0;dfs(i+1,x,y,aa,bb,no);d[i]=need;return}for(let j=start;j<12;j++){let e=ix[12*i+j];if(e<0||!d[j]||r.includes(e))continue;let mm0=mm[e],mask=edges[e];d[j]--;opt(j+1,k-1,x+(mm0&1),y+(mm0>>1),(mm0&1)?aa|mask:aa,(mm0&2)?bb|mask:bb,no||!!((mm0&1)&&(aa&mask))||!!((mm0&2)&&(bb&mask)));d[j]++;}}
opt(i+1,need,ca,cb,mA,mB,bad);}
dfs(0,0,0,0,0,false);for(let k=0;k<8;k++)totals[k]+=vec[k];let ct=pc[sm];if(!(ct in agg))agg[ct]=Array(8).fill(0);for(let k=0;k<8;k++)agg[ct][k]+=vec[k];if(sm===seq([1,4,0,2])&&!dd)detail.target=vec;
}
return {lo,hi,possible:profiles.length,totals,agg,detail};}
console.log(JSON.stringify(census(0,963)));
```
