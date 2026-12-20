const output=(()=>{
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
const prs=[[0,1,2],[0,2,1],[1,2,0]];
const nz=(a,b)=>a<3&&b<3&&a!=b;
const N=Array.from({length:15},()=>Array(15).fill(0)), source=[...Array(5).keys()];
function isPSD(m){
  let a=m.map(row=>row.map(BigInt));
  while(a.length){
    if(a.some((r,i)=>r[i]<0n))return false;
    const q=a.findIndex((r,i)=>r[i]>0n);if(q<0)return a.every(r=>r.every(v=>v===0n));
    const z=a[q][q], row=a[q], idx=[...a.keys()].filter(i=>i!=q);
    a=idx.map(i=>idx.map(j=>z*a[i][j]-row[i]*row[j]));
    let d=0n;for(const r of a)for(let x of r){x=x<0n?-x:x;let y=d;while(x){let t=y%x;y=x;x=t;}d=y;}
    if(d>1n) for(let i=0;i<a.length;i++)for(let j=0;j<a.length;j++)a[i][j]/=d;
  }return true;
}
function spec(){
 let r=[...Array(10).keys()].map(i=>[...Array(15).keys()].map(j=>N[3*Math.floor(i/2)+i%2][j]-N[3*Math.floor(i/2)+2][j]));
 let K=r.map((u,i)=>r.map((v,j)=>(Math.floor(i/2)===Math.floor(j/2)?36*(i===j?2:1):0)-u.reduce((s,e,k)=>s+e*v[k],0)));
 return isPSD(K);
}

const matT=A=>A[0].map((_,j)=>A.map(x=>x[j]));
const mul=(a,b)=>a.map(row=>matT(b).map(col=>row.reduce((s,x,i)=>s+x*col[i],0)));
const trans=Array.from({length:15},(_,i)=>Array.from({length:8},(_,j)=>{
 const a=Math.floor(i/3),b=i%3,k=Math.floor(j/2),h=j%2;
 return (a===4?-1:+(a===k))*(b===2?-1:+(b===h));
}));
const R=trans, T=matT(R), G=mul(T,R);
function uniqueLeak(N){
 let vv=[];
 for(let k=0;k<15;k++){
   const hh=[];
   for(let j=0;j<5;j++){
     let q=[0,1,2].filter(h=>N[3*j+h][k]%2);
     if(q.length)hh.push(q.map(h=>3*j+h));
   }
   if(!hh.length)continue;
   if(hh.length!==2||hh.some(z=>z.length!==2)||hh[0][0]%3!==hh[1][0]%3||hh[0][1]%3!==hh[1][1]%3)throw Error('unexpected parity');
   const z=T.map(row=>row[hh[0][0]]-row[hh[0][1]]-row[hh[1][0]]+row[hh[1][1]]);
   vv.push(z);
 }
 return vv;
}
function gap(N) {
 const Nt=matT(N), XR=mul(Nt,R), YR=mul(N,R), X=mul(matT(XR),XR),Y=mul(matT(YR),YR);
 const A=uniqueLeak(N),B=uniqueLeak(Nt);
 for(let i=0;i<8;i++)for(let j=0;j<8;j++){
   X[i][j]+=A.reduce((s,x)=>s+x[i]*x[j],0);Y[i][j]+=B.reduce((s,x)=>s+x[i]*x[j],0);
 }
 const K=mul(T,YR);
 const Ks=(i,j)=>K[i][j];
 for(const [l,h,s] of [[1,3,1],[-2,-1,1],[-4,3,-1]]) {
   const H=Array.from({length:16},(_,i)=>Array.from({length:16},(_,j)=>s*(
     i<8&&j<8? X[i][j]+4*l*h*G[i][j]:
     i>=8&&j>=8? Y[i-8][j-8]+4*l*h*G[i-8][j-8]:
     -(l+h)*2*(i<8?Ks(i,j-8):Ks(j,i-8))
   )));
   if(!isPSD(H))return l;
 }return 0;
}

function run(p){
 let opts=[];
 const qs = (i,j,a)=>(i===j?1:2)-(a?+(j!==p[i]):0);
 for(let a=0;a<5;a++){
   const Z=source.filter(b=>!nz(a,b)), l=[], q=[...Array(3).keys()].flatMap(i=>[...Array(3).keys()].map(j=>qs(i,j,a<3)));
   function fill(k,r){
     if(k===Z.length){l.push(r.slice());return;}
     for(const pp of perms){if(pp.some((z,i)=>q[3*i+z]===0))continue;for(let i=0;i<3;i++)q[3*i+pp[i]]--;r.push(pp);fill(k+1,r);r.pop();for(let i=0;i<3;i++)q[3*i+pp[i]]++;}
   }
   fill(0,[]);opts.push([Z,l]);
 }
 let col=source.map(b=>[...Array(3).keys()].flatMap(i=>[...Array(3).keys()].map(j=>qs(i,j,b<3))));
 for(let a=0;a<5;a++)for(let b=0;b<5;b++)for(let i=0;i<3;i++)for(let j=0;j<3;j++)N[3*a+i][3*b+j]=nz(a,b)?+(j!==p[i]):0;
 let tally=0,ok=0,first=null, fail={};
 function descend(a){
   if(a===5){tally++;if(spec()){ok++;const g=gap(N);fail[g]=(fail[g]||0)+1;if(!g&&first===null)first=N.map(r=>r.slice());}return;}
   const [Z,L]=opts[a];
   for(const r of L){if(r.some((pp,k)=>pp.some((j,i)=>!col[Z[k]][3*i+j])))continue;
     for(let k=0;k<Z.length;k++){const b=Z[k],pp=r[k];for(let i=0;i<3;i++)for(let j=0;j<3;j++)N[3*a+i][3*b+j]=2*(j===pp[i]);for(let i=0;i<3;i++)col[b][3*i+pp[i]]--;}
     descend(a+1);
     for(let k=0;k<Z.length;k++)for(let i=0;i<3;i++)col[Z[k]][3*i+r[k][i]]++;
   }
 }
 descend(0);return [p,opts.map(x=>x[1].length),tally,ok,fail,first];
}
return prs.map(run)
})();
const expected=[[900,48],[84,0],[60,12]];output.forEach((o,i)=>{const [p,menus,total,psd,fail,first]=o;if(JSON.stringify([total,psd])!==JSON.stringify(expected[i])||Object.keys(fail).some(k=>k!=='1')||(fail[1]||0)!==psd||first!==null)throw Error('unexpected count');console.log(p,menus,total,psd,fail);});
