'use strict';
const Z=x=>(x%7+7)%7,inv=[0,1,4,5,2,3,6],N=[0,1,2,3,4,5],per=a=>a.length?a.flatMap(x=>per(a.filter(y=>y!==x)).map(f=>[x,...f])):[[]], perms=per(N);
const pairs=[];for(let i of N)for(let j=i;j<6;j++)pairs.push([i,j]);const code=(x,y)=>pairs.findIndex(p=>p[0]===Math.min(x,y)&&p[1]===Math.max(x,y)),lcode=(p)=>p.reduce((v,j)=>32*v+j,0),pcode=p=>p.reduce((n,k)=>16*n+k,0),trans=perms.map(p=>pairs.map(([a,b])=>code(p[a],p[b])));
function ker(A){const n=36,pi=[];let r=0;for(let c=0;c<n;c++){let v=r;while(v<A.length&&!A[v][c])v++;if(v===A.length)continue;[A[v],A[r]]=[A[r],A[v]];let x=inv[A[r][c]];for(let j=c;j<n;j++)A[r][j]=A[r][j]*x%7;for(let i=0;i<A.length;i++)if(i!==r&&A[i][c]){x=7-A[i][c];for(let j=c;j<n;j++)A[i][j]=(A[i][j]+x*A[r][j])%7}pi.push(c);r++}const out=[];for(let f=0;f<n;f++)if(!pi.includes(f)){let a=Array(n).fill(0);a[f]=1;pi.forEach((c,i)=>a[c]=Z(-A[i][f]));out.push(a)}return out}
const ix=Array.from({length:36},(_,i)=>i),rng=n=>Array.from({length:n},(_,i)=>i);
function phi(pi){let W=ix.map(i=>[]);let add=(x,y)=>{W[x].push(y);W[y].push(x)};for(let i of ix)if(!(i&1))add(i,i+1);for(let i=0;i<12;i++){add(i,i+12);add(i+12,i+24);add(i+24,pi[i])}
 const L=ix.map(i=>ix.map(j=>i===j?3:W[i].includes(j)?-1:0));let H=ker([...L.map(r=>r.map(Z)),...rng(3).map(k=>ix.map(j=>1*((j/12>>>0)===k)))]);const dim=H.length;if(dim>=8)throw Error('too many modes');
 // Fix exact zero shore means; quantities reduced after division are lift independent.
 for(let v of H)for(let l=0;l<3;l++){let s=v.slice(12*l,12*l+12).reduce((a,b)=>a+b);if(s%7)throw Error('mean');v[12*l]-=s;}
 const LH=H.map(v=>L.map(r=>r.reduce((a,b,i)=>a+b*v[i],0))),d=H.map((v,i)=>H.map((w,j)=>Z(v.reduce((a,b,t)=>a+b*w[t],0)))),g=H.map((v,i)=>LH.map(w=>{let z=v.reduce((a,b,t)=>a+b*w[t],0);if(z%7)throw Error('integrality');return Z(z/7)}));
 let q0=0,q1=0,live=0;for(let t=1;t<7**dim;t++){let a=rng(dim).map(i=>(t/7**i|0)%7);if(a.find(Boolean)!==1)continue;const Q=M=>Z(a.reduce((z,v,i)=>z+v*a.reduce((k,u,j)=>k+u*M[i][j],0),0));if(Q(d))continue;q0++;if(Q(g))continue;q1++;
 let v=ix.map(i=>Z(a.reduce((z,k,j)=>z+k*H[j][i],0)));let ok=true;for(let x=0;x<7&&ok;x++)for(let y=0;y<7&&ok;y++){let c=[x,y,Z(-x-y)],wt=c.filter(Boolean).length+v.filter((b,i)=>Z(b+c[i/12>>>0])!==0).length;if(wt<16)ok=false;}if(ok)live++}
 return [dim,q0,q1,live];}
const visited=new Set,table=[],deg=N.map(x=>2),count={},sh={},len={},end={},by_table=[];let all=0,nmod=0,nlabel=0,norbits=0;
function tableAction(rows,k){let p=perms[k],w=Array(6);for(let i of N)w[p[i]]=trans[k][rows[i]];return lcode(w)}
function endpointForms(rows){let targets=rows.map(j=>pairs[j]),S=Array.from({length:6},()=>[]);let forms=[];let ff=Array(12),use=rng(6).filter(i=>targets[i][0]!==targets[i][1]);for(let b=0;b<2**use.length;b++){S.forEach(a=>a.length=0);for(let i of N){let u=use.indexOf(i);let a=u>=0&&((b>>u)&1)?1:0;for(let v=0;v<2;v++)S[targets[i][v^a]].push(2*i+v)}for(let f=0;f<64;f++){for(let i of N)for(let e=0;e<2;e++)ff[S[i][e]]=2*i+(e^(f>>i&1));forms.push(ff.slice())}}
 return forms}
function work(){all++;let key=lcode(table);if(visited.has(key))return;const row=table.map(j=>pairs[j]);for(let S=1;S<63;S++){let c=0;for(let i of N)if(S>>i&1)for(let j of row[i])if(!(S>>j&1))c++;if(c<2)return;}
 let st=[];for(let k=0;k<720;k++){let y=tableAction(table,k);visited.add(y);if(y===key)st.push(perms[k])}
 const l=720/st.length,n=nmod++;nlabel+=l;const gs=[];for(let p of st)for(let f=0;f<64;f++)gs.push(rng(12).map(j=>2*p[j>>1]+((j&1)^(f>>(j>>1)&1))));
 const eps=new Set;let sums={},rr=0,sz=0,sv=[];
 for(let v of endpointForms(table)){if(eps.has(pcode(v)))continue;let start=eps.size,w=Array(12);for(let p of gs){for(let i=0;i<12;i++)w[p[i]]=p[v[i]];eps.add(pcode(w))}let z=eps.size-start,b=phi(v),k=b.join('/');sums[k]=(sums[k]||0)+z;count[k]=(count[k]||0)+l*z;sh[k]=(sh[k]||0)+1;rr++;sz+=z;sv.push([v,z,b]);}
 norbits+=rr;const dup=table.filter(j=>pairs[j][0]===pairs[j][1]).length;if(sz!==2**(12-dup))throw Error('size');
 console.log('TABLE',n,key,JSON.stringify(table),l,rr,sz,JSON.stringify(sums));console.log('REC',n,JSON.stringify(sv));}
function gen(i){if(i===6){work();return}for(let j=0;j<21;j++){let [a,b]=pairs[j];if(deg[a]<1||deg[b]<(a===b?2:1))continue;deg[a]--;deg[b]--;table.push(j);gen(i+1);table.pop();deg[a]++;deg[b]++}}
gen(0);console.log('TOT',all,nmod,nlabel,norbits,JSON.stringify(count),JSON.stringify(sh));if(nmod!==42||all!==202410)throw Error('coverage');
