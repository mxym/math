function ranksolve(n,cap=3){
 const P=[],Q=[],inv=[0,1,4,5,2,3,6];
 for(let i=0;i<n;i++){let a=Array(6).fill(0),b=a.slice(),h=Math.floor(i/4)*2,u=i%4;
  if(u===0)a[h]=1;else if(u===1)a[h+1]=1;else if(u===2)a[h]=6;else a[h+1]=6;
  let w=[[3,6],[6,3],[4,1],[1,4]][u];b[h]=w[0];b[h+1]=w[1];P.push(a);Q.push(b)}
 let V=P.map(a=>Q.map(b=>a.map((v,j)=>(v+b[j])%7)));
 function extend(B,v){let w=v.slice();for(let p=0;p<6;p++){if(!w[p])continue;if(B[p]){let z=7-w[p];for(let j=p;j<6;j++)w[j]=(w[j]+z*B[p][j])%7}else{let b=B.slice(),z=inv[w[p]];for(let j=p;j<6;j++)w[j]=w[j]*z%7;b[p]=w;return b}}return B}
 let total=0,out=[],hist={};
 function walk(i,used,B,t,pi){if(i===n){out.push(pi.slice());hist[t]=(hist[t]||0)+1;return}
  for(let j=0;j<n;j++)if(!(used>>j&1)){let Bp=extend(B,V[i][j]);let rank=t+(Bp!==B);if(rank>cap)continue;pi[i]=j;walk(i+1,used|1<<j,Bp,rank,pi)}}
 walk(0,0,[],0,[]);
 return {out,hist};
}
let {out,hist}=ranksolve(12,4);console.error('labeled third ranks',JSON.stringify(hist));if(hist[3]!==32||hist[4]!==3680)throw Error('coverage');const pk=p=>p.map(x=>String.fromCharCode(65+x)).join('');let S=new Set(out.filter(a=>a.join()).map(pk));let ps=[];function perms(a,p=[]){if(!a.length){ps.push(p);return}for(let i=0;i<a.length;i++)perms(a.slice(0,i).concat(a.slice(i+1)),p.concat(a[i]))};perms([0,1,2]);let gs=[];let loc=[[0,1,2,3],[1,0,3,2],[2,3,0,1],[3,2,1,0]];for(let p of ps)for(let x of loc)for(let y of loc)for(let z of loc){let arr=[x,y,z];gs.push(Array.from({length:12},(_,j)=>4*p[j>>2]+arr[j>>2][j%4]));}let reps=[];for(let k of S){let p=Array.from(k,c=>c.charCodeAt(0)-65);let c=0;for(let g of gs){let a=[];for(let i=0;i<12;i++)a[g[i]]=g[p[i]];if(S.delete(pk(a)))c++}reps.push([p,c]);}if(reps.length!==49)throw Error('orbit coverage');console.log(JSON.stringify(reps));
