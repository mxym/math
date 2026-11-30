"use strict";
// Node.js, no dependencies. Integer/dyadic control computations.
const bit=i=>1n<<BigInt(i), at=(a,i)=>Number((a>>BigInt(i))&1n);
const par=a=>{let z=0;while(a){a&=a-1n;z^=1}return z};
const ok=(b,m)=>{if(!b)throw Error(m||"assert")};
function trans(p,C,rev=false){
 let [a,b,s]=p;for(let j=0;j<C.length;j++){let [op,i,k]=C[rev?C.length-1-j:j],x=at(a,i),z=at(b,i);
 if(op==="H"){s^=x&z;if(x!==z){a^=bit(i);b^=bit(i)}}
 else if(op==="C"){if(x)a^=bit(k);if(at(b,k))b^=bit(i)}
 else if(op==="CZ"){let y=at(a,k);s^=x&y;if(x)b^=bit(k);if(y)b^=bit(i)}
 else if(op==="X")s^=z;else throw Error(op)}
 return [a,b,s];
}
function design(L){
 let N=L*L,B=[],Y=[],E=[];for(let i=0;i<N;i++) ((Math.floor(i/L)+i%L)%2?Y:B).push(i);
 for(let x of B)for(let y of [x-1,x+1,x-L,x+L])if(y>=0&&y<N&&Math.abs(Math.floor(y/L)-Math.floor(x/L))+Math.abs(y%L-x%L)===1)E.push([x,y]);
 const bank=E.map(([x,y])=>["CZ",x,y]), h=Y.map(y=>["H",y]), O=trans([B.reduce((a,x)=>a|bit(x),0n),0n,0],bank.concat(h,bank));
 return {N,B,Y,E,O};
}
function measure(n,p){
 let [a,b]=p,q=0,C=[];
 if(a){while(!at(a,q))q++;for(let i=0;i<n;i++)if(i!==q&&at(a,i))C.push(["C",q,i]);
 [a,b]=trans(p,C);ok(a===bit(q)&&!at(b,q));for(let i=0;i<n;i++)if(at(b,i))C.push(["CZ",q,i]);C.push(["H",q])}
 else {ok(b);while(!at(b,q))q++;for(let i=0;i<n;i++)if(i!==q&&at(b,i))C.push(["C",i,q])}
 let [x,z,s]=trans(p,C);ok(!x&&z===bit(q));if(s)C.push(["X",q]);return [C,q];
}
function native(L,d0=-1,d1=-1){
 let {N,B,Y,E,O}=design(L),anc=new Map(B.map((x,i)=>[x,N+i])),u=N+B.length,v=u+1,n=v+1,C=[];
 for(let x=0;x<N;x++)C.push(["H",x]);C.push(["H",u],["H",v]);
 for(let x of B)C.push(["C",x,anc.get(x)]);C.push(["T",B[0],u,v]);
 E.forEach(([x,y],i)=>{if(i!==d0)C.push(["T",x,anc.get(x),y])});C.push(...Y.map(x=>["H",x]));
 E.forEach(([x,y],i)=>{if(i!==d1)C.push(["T",x,anc.get(x),y])});
 let [a,b,s]=O;for(let x of B)if(at(a,x))a^=bit(anc.get(x));
 let [M,q]=measure(n,[a,b,s]);return [n,C.concat(M),q];
}
function auto(n,C,q){
 // Only the native gate list is provided. Check all syntax before replacement.
 let j=0,H=new Set(),pair=new Map();while(C[j][0]==="H"){let x=C[j++][1];ok(!H.has(x));H.add(x)}
 while(C[j][0]==="C"){let [,x,k]=C[j++];ok(H.has(x)&&!H.has(k)&&!pair.has(x)&&!pair.has(k));pair.set(x,k);pair.set(k,x)}
 const pre=C.slice(0,j),magic=C[j].slice(1);ok(C[j][0]==="T"&&new Set(magic).size===3);
 let last=C.length-1;while(C[last][0]!=="T")last--;let post=[],count=0;
 for(const g of C.slice(j+1,last+1)){
 const [op,...v]=g;if(op==="H"){ok(!pair.has(v[0]));post.push(g);continue}
 ok(op==="T"&&new Set(v).size===3);let x=v.find(x=>pair.has(x)&&v.includes(pair.get(x)));ok(x!==undefined);
 let y=v.find(z=>z!==x&&z!==pair.get(x));post.push(["CZ",x,y]);count++}
 post=post.concat(C.slice(last+1));let [a,b,s]=trans([0n,bit(q),0],post,true),d=0;
 magic.forEach((i,j)=>{d|=at(a,i)<<j});let bias=0,chars=0;
 for(let l=0;l<8;l++){let c=0;for(let e=0;e<8;e++)c+=1-2*(par(BigInt(l&e))^Number(e===7)^Number((e^d)===7));
 if(!c)continue;let mask=0n;magic.forEach((v,j)=>{if(l>>j&1)mask|=bit(v)});
 let [x,_,z]=trans([a,b^mask,s],pre,true);if(!x)bias+=c*(1-2*z)/8;chars++}
 return [bias,count,chars];
}
function gridFunctional(L,d0=-1,d1=-1){
 let {B,Y,E,O}=design(L),bank=d=>E.filter((e,i)=>i!==d).map(([x,y])=>["CZ",x,y]);
 let [a,b,s]=trans(O,bank(d0).concat(Y.map(y=>["H",y]),bank(d1)),true);
 let factor=(1-2*s)/(at(a,B[0])?2:1);return [b,factor];
}
function sectors(L){
 let [b,f]=gridFunctional(L),cut=0n,label=0;for(let i=0;i<L;i++){let k=i*L+Math.floor(L/2)-1;cut|=bit(k);label+=at(b,k)*2**i}
 if(b&~cut)return [0,0];let z=0;for(let i=0;i<2**L;i++){let x=label&i;x^=x>>>16;x^=x>>>8;x^=x>>>4;z+=1-2*((0x6996>>>(x&15))&1)}
 return [f*z/2**L,2**L];
}
function dense(n,C,q){
 // Integer amplitudes throughout; independent of tableau and encoding.
 let v=Array(1<<n).fill(0n),h=0;v[0]=1n;for(let [g,i,j,k] of C){let a=1<<i,b=1<<j;
 if(g==="H"){h++;for(let x=0;x<v.length;x++)if(!(x&a)){let y=x^a,t=v[x];v[x]=t+v[y];v[y]=t-v[y]}}
 else if(g==="X"||g==="C"){let t=g==="X"?a:b;for(let x=0;x<v.length;x++)if(!(x&t)&&(g==="X"||(x&a)))[v[x],v[x^t]]=[v[x^t],v[x]]}
 else {ok(g==="CZ"||g==="T");let m=a|b|(g==="T"?1<<k:0);for(let x=0;x<v.length;x++)if((x&m)===m)v[x]=-v[x]}}
 let z=0n;for(let x=0;x<v.length;x++)z+=((x>>q)&1?-1n:1n)*v[x]*v[x];return [z,1n<<BigInt(h)];
}
function qr(L,mask){
 let {N,E}=design(L),rows=Array(N).fill(0n);
 for(let [a,b] of E){if(mask(a)===mask(b))continue;if(!mask(a))[a,b]=[b,a];rows[a]|=bit(b)}
 const B=new Map();for(let r of rows){while(r){let k=r.toString(2).length;if(!B.has(k)){B.set(k,r);break}r^=B.get(k)}}return B.size;
}
function test(){
 let reports=[];for(let L of [2,3]){let E=design(L).E;let cases=[[-1,-1],[0,-1],[-1,1],[0,1]];
 if(L===2)for(let i=0;i<E.length;i++)cases.push([i,-1],[-1,i]);for(let [d,e] of cases){let n=native(L,d,e),[z,k]=dense(...n),[a]=auto(...n);ok(z*8n===BigInt(a*8)*k)}
 reports.push({direct:L,cases:cases.length})}
 for(let L of [2,3,4,6,9]){let h=design(L).E.length;for(let i=0;i<h;i++)for(let [d,e] of [[i,-1],[-1,i]]){
 let [b]=gridFunctional(L,d,e);ok(b!==0n);ok(auto(...native(L,d,e))[0]===0)}
 reports.push({deletionSide:L,gates:2*h})}
 for(let L of [4,8,12,16,20,22,32,48]){let [n,C,q]=native(L);let t=Date.now(),[a,rep,chars]=auto(n,C,q),ms=Date.now()-t;
 ok(a===0.5&&qr(L,x=>x%L<Math.floor(L/2))===L);let sweep=null;
 if(L<=22){t=Date.now();let [b,visits]=sectors(L);ok(b===a&&visits===2**L);sweep=[visits,Date.now()-t]}
 reports.push({L,n,gates:C.length,replaced:rep,chars,p:(1-a)/2,ms,sweep})}
 return reports;
}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(test(),null,2));

if(typeof module!=="undefined")module.exports={bit,at,par,ok,trans,design,measure,dense,qr};
