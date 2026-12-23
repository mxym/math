'use strict';
const ok=x=>{if(!x)throw Error('assertion')},range=n=>[...Array(n).keys()],pop=x=>{let n=0;while(x){n++;x&=x-1}return n},bits=x=>range(12).filter(i=>x>>i&1),per=a=>a.length?a.flatMap(x=>per(a.filter(y=>x!==y)).map(p=>[x,...p])):[[]];
const P=per([0,1,2,3]),perm=per([0,1]).flatMap(x=>per([2,3,4,5]).map(y=>x.concat(y))),T=m=>range(m.length).map(j=>m.reduce((v,w,i)=>v|((w>>j&1)<<i),0));
const tab=perm.map(p=>range(64).map(w=>p.reduce((s,i,j)=>s|((w>>j&1)<<i),0)));
function canonical(m){let best='';for(let t of tab){let x=m.map(w=>t[w]),k=x.slice(0,2).sort((a,b)=>a-b).concat(x.slice(2).sort((a,b)=>a-b)).join(',');if(!best||k<best)best=k}return best}
const represent=[[15,51,21,22,41,42],[15,51,21,26,38,41],[15,53,19,22,41,42],[15,53,19,26,38,41],[29,46,7,11,49,50],[29,46,7,19,41,50],[29,46,19,22,35,41]];
let known=new Map(represent.map((m,i)=>[canonical(m),i])),hist=Array(7).fill(0),degree=[4,4,3,3,3,3];
function gen(R){if(R.length===6){let t=T(R);if(t.some((x,i)=>pop(x)!==degree[i]||t.slice(0,i).some(y=>pop(x&y)>2)))return;let i=known.get(canonical(R));ok(i!==undefined);hist[i]++;return}for(let x=0;x<64;x++)if(pop(x)===degree[R.length]&&R.every(y=>pop(x&y)<=2)&&range(6).every(j=>{let n=R.filter(y=>(y>>j)&1).length+((x>>j)&1);return n<=degree[j]&&n+5-R.length>=degree[j]}))gen(R.concat(x))}
gen([]);ok(hist.join()==='288,288,2304,2304,576,2304,1152');console.log('balanced six-by-six classified',hist);
function squares(m){let c=0,f=0,t=T(m);for(let i=0;i<m.length;i++)for(let j=0;j<i;j++){let u=m[i]&m[j];for(let a of bits(u))for(let b of bits(u))if(a<b){c++;f+=pop(m[i])+pop(m[j])+pop(t[a])+pop(t[b])-8}}return[c,f]}
let max=new Map(),all=new Map(),okrep=new Set(known.keys()); const valid=new Set(represent.slice(4).map(canonical));
for(let [i,m] of represent.entries()){let dz=pop(m[0]&3)+pop(m[1]&3),witnesses=m.slice(2).concat(T(m).slice(2)).filter(w=>pop(w&3)===2).length;
if(i<=1){ok(dz===4);continue}if(i<=3){ok(dz===3&&witnesses===2);continue}
ok(dz===2&&witnesses===4);let ff=squares(m)[1];ok(ff===[52,52,56][i-4]);let mat=T(m);
for(let p of P){let f=range(4).map(j=>(15^(1<<p[j]))|(1<<(6+j))).concat(range(6).map(j=>(j<2?0:1<<(j-2))|(mat[j]<<4)));
let t=T(f),bb=squares(f)[0]-15;ok(f.concat(t).every(x=>pop(x)===4));
if([f,t].some(r=>r.some((x,j)=>r.slice(0,j).some(y=>pop(x&y)>2))))continue;
let eligible=[];for(let r=0;r<1024;r++)if(pop(r)===4){let cols=t.reduce((x,w,j)=>x+(pop(w&r)===3?1<<j:0),0);for(let c=cols;c;c=(c-1)&cols)if(pop(c)===4&&bits(r).every(i=>pop(f[i]&c)===3)){
let R=bits(r^1023),C=bits(c^1023),w=R.map(i=>C.reduce((a,j,k)=>a|((f[i]>>j&1)<<k),0)),dr=w.map(pop),dc=T(w).map(pop);if(dr.filter(z=>z===4).length!==2||dc.filter(z=>z===4).length!==2)continue;
let or=range(6).sort((a,b)=>dr[b]-dr[a]),oc=range(6).sort((a,b)=>dc[b]-dc[a]);let v=or.map(i=>oc.reduce((s,j,k)=>s|((w[i]>>j&1)<<k),0));
if(!valid.has(canonical(v)))continue;eligible.push([r,c,squares(v)[1]])}}
ok(eligible.length<=3);
function visit(k,V,n){if(k===eligible.length){max.set(bb,Math.max(max.get(bb)||0,n));all.set(bb,Math.max(all.get(bb)||0,V.length));ok(6*n<=156*bb);return}
visit(k+1,V,n);let [r,c,fv]=eligible[k];if(V.every(([rr,cc])=>(r&rr)||(c&cc)))visit(k+1,V.concat([[r,c]]),n+fv)}
visit(0,[],0)}}console.log('b, maximum admitted paying flags (unweighted F sum), multiplicity', [...max.keys()].sort((a,b)=>a-b).map(k=>[k,max.get(k),all.get(k)]));