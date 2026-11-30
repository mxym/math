"use strict";
const {bit,at,par,ok,trans,design,measure,dense,qr}=require("./verify_factor_grid_code_bridges.js");
const rev=L=>L.slice().reverse();
function native(L,opt={}){
 const {N,B,Y,E,O}=design(L);let vars=N,enc=[],H=[],blocks=[],g0=[],g1=[],u,v;
 for(let i=0;i<N;i++)H.push(["H",i]);
 const cnot=(i,j)=>enc.push(["C",i,j]),flip=i=>enc.push(["X",i]),toff=(i,j,k)=>enc.push(["H",k],["T",i,j,k],["H",k]);
 const lookup=new Map();
 for(const d of B){const s=vars++,t=vars++,r=vars++,a=vars++,b=vars++,w=vars++;
  lookup.set(d,[a,b]);blocks.push({d,s,t,r,a,b,w});H.push(["H",s],["H",t],["H",r]);
  cnot(d,a);cnot(s,a);toff(d,s,a);cnot(d,b);flip(d);flip(s);toff(d,s,w);toff(w,t,b);toff(d,s,w);flip(s);flip(d)}
 u=vars++;v=vars++;H.push(["H",u],["H",v]);let magic=[["T",B[0],u,v]];
 for(let {d,s,t,r} of blocks)magic.push(["T",d,t,r],["T",s,t,r]);
 E.forEach(([d,y],i)=>{const g=["T",...lookup.get(d),y];if(opt.drop0!==i)g0.push(g);if(opt.drop1!==i)g1.push(g)});
 let [a,b,z]=O;for(let {s} of blocks)a^=bit(s);let [tail,q]=measure(vars,[a,b,z]);
 return [vars,H.concat(enc,magic.filter((g,i)=>i!==opt.dropMagic),g0,Y.map(y=>["H",y]),g1,rev(enc),tail),q];
}
const xorset=(S,k)=>S.has(k)?S.delete(k):S.add(k);
const key=v=>v.slice().sort((a,b)=>a-b).join(",");
const dec=k=>k===""?[]:k.split(",").map(Number);
function readBlocks(n,C){
 let H=new Set(),j=0;while(C[j][0]==="H"){ok(!H.has(C[j][1]));H.add(C[j++][1])}
 let lo=j,ops=[],p=Array.from({length:n},(_,i)=>i);
 function find(i){while(p[i]!==i){p[i]=p[p[i]];i=p[i]}return i}
 while(j<C.length){let [g,...v]=C[j];
  if(g==="X"||g==="C"){ops.push([g,...v]);j++}
  else if(g==="H"&&C[j+1]?.[0]==="T"&&C[j+2]?.[0]==="H"&&C[j+2][1]===v[0]&&C[j+1].slice(1).includes(v[0])){
    let k=v[0],[a,b]=C[j+1].slice(1).filter(x=>x!==k);v=[a,b,k];ops.push(["F",...v]);j+=3}
  else break;
  for(let i=1;i<v.length;i++)p[find(v[i])]=find(v[0]);
 }
 const enc=C.slice(lo,j),D=new Map();
 for(let i=0;i<n;i++){let r=find(i);if(!D.has(r))D.set(r,{w:[],logical:[],ops:[]});D.get(r).w.push(i);if(H.has(i))D.get(r).logical.push(i)}
 for(let op of ops)D.get(find(op[1])).ops.push(op);
 for(const A of D.values()){
  ok(A.w.length<=8&&A.logical.length<=8,"exceeded local truth-table budget");A.idx=new Map(A.w.map((x,i)=>[x,i]));A.table=[];
  for(let k=0;k<2**A.logical.length;k++){let x=0;A.logical.forEach((v,i)=>{if(k>>i&1)x|=1<<A.idx.get(v)});
   for(const [g,...v] of A.ops){let [a,b,c]=v.map(i=>1<<A.idx.get(i));
    if(g==="X")x^=a;else if(g==="C"){if(x&a)x^=b}else if(x&a&&x&b)x^=c}
   A.table.push(x)}
 }
 return {j,enc,H,D,find};
}
function anfCube(v,D,find){
 let A=new Map();for(const i of v){let r=find(i);A.set(r,(A.get(r)||0)|(1<<D.get(r).idx.get(i)))}
 let terms=[[]];
 for(const [r,mask] of A){let B=D.get(r),f=B.table.map(x=>Number((x&mask)===mask)),d=B.logical.length;
  for(let j=0;j<d;j++)for(let k=0;k<f.length;k++)if(k>>j&1)f[k]^=f[k^(1<<j)];
  let ls=[];for(let k=0;k<f.length;k++)if(f[k])ls.push(B.logical.filter((x,i)=>k>>i&1));
  terms=terms.flatMap(a=>ls.map(b=>a.concat(b)))}
 return terms;
}
function gauss(Q){
 let k=0;
 for(;;){let term;for(let x of Q)if(x.includes(",")){term=dec(x);break}
  if(!term){for(let x of Q)if(x!=="")return [0,0];return [Q.has("")?-1:1,k]}
  let [a,b]=term,X=[],Y=[],R=new Set();
  for(let x of Q){let v=dec(x),i=v.includes(a),j=v.includes(b);if(i&&j)continue;
   if(i)X.push(v.filter(y=>y!==a));else if(j)Y.push(v.filter(y=>y!==b));else R.add(x)}
  for(let h of X)for(let l of Y)xorset(R,key([...new Set(h.concat(l))]));
  Q=R;k++;
 }
}
function analyze(n,C,q,sector=[]){
 const {j,enc,H,D,find}=readBlocks(n,C);let t=j,G=new Set(),post=[],before=true,early=0,earlyCubic=0,late=0;const cache=new Map();
 for(;;){let [op,...v]=C[t];
  if(op==="T"){
   let tag=key(v),T=cache.get(tag);if(!T){T=anfCube(v,D,find);cache.set(tag,T)}
   if(before){early++;if(T.some(x=>x.length===3))earlyCubic++;for(let x of T){ok(x.length<=3);xorset(G,key(x))}}
   else {late++;for(let x of T){ok(x.length<=2);if(x.length)post.push([x.length===2?"CZ":"Z",...x])}}
  }else if(op==="H"&&D.get(find(v[0])).w.length===1&&H.has(v[0])){before=false;post.push(C[t])}
  else break;t++;
 }
 for(let i=0;i<enc.length;i++)ok(String(enc[enc.length-1-i])===String(C[t+i]),"decoder mismatch");
 post=post.concat(C.slice(t+enc.length));let a=0n,b=bit(q),s=0;
 for(let i=post.length-1;i>=0;i--){let g=post[i];if(g[0]==="Z")s^=at(a,g[1]);else [a,b,s]=trans([a,b,s],[g])}
 let mask=0n;for(let x of H)mask|=bit(x);if(a&~mask)return {val:[0,0],early,earlyCubic,late};
 let Q=new Set();if(s)Q.add("");for(let x of H)if(at(b,x))Q.add(String(x));
 for(let m of G){let v=dec(m),U=v.filter(i=>at(a,i));for(let z=1;z<1<<U.length;z++){
  const del=U.filter((x,i)=>z>>i&1);xorset(Q,key(v.filter(x=>!del.includes(x))))}}
 let val,visits=0;
 if(sector.length){
  // Fast path for a nontrivial quadratic interior and an affine boundary
  // character. More general boundary interactions require new contractions.
  let which=new Map(sector.map((x,i)=>[x,i])),rm=new Set(),lab=0;
  for(let k of Q){let v=dec(k),b=v.filter(x=>which.has(x));if(b.length){ok(v.length===1);lab+=2**which.get(b[0])}else rm.add(k)}
  let [sg,e]=gauss(rm),total=0;ok(sector.length<=24);
  for(let i=0;i<2**sector.length;i++){let x=lab&i;x^=x>>>16;x^=x>>>8;x^=x>>>4;total+=1-2*((0x6996>>>(x&15))&1)}
  visits=2**sector.length;ok(total===0||total===visits);val=total?[sg,e]:[0,0];
 }else val=gauss(Q);
 return {val,early,earlyCubic,late,initialANF:G.size,derivativeANF:Q.size,visits};
}
function profile(){
 const out=[];
 for(let L of [2,3,4,8,12,22,32,48]){
   let [n,C,q]=native(L);let t=Date.now(),S=analyze(n,C,q);ok(S.val[0]===1&&S.val[1]===1);
   let ms=Date.now()-t,sweep=null;
   if([16,20,22].includes(L)){let B=Array.from({length:L},(_,i)=>i*L+Math.floor(L/2)-1);
    let t0=Date.now(),r=analyze(n,C,q,B);ok(r.val.toString()===S.val.toString()&&r.visits===2**L);sweep=[r.visits,Date.now()-t0]}
   out.push({L,n,nativeGates:C.length,ms,...S,sweep});
 }
 for(let L of [2,3,4,6]){
  const {E,B}=design(L);for(let i=0;i<2*B.length+1;i++){let a=analyze(...native(L,{dropMagic:i})).val;
   ok(i===0?(a[0]===1&&a[1]===0):(a[0]===1&&a[1]===2))}
  for(let j=0;j<E.length;j++)for(let name of ["drop0","drop1"])ok(analyze(...native(L,{[name]:j})).val[0]===0);
  out.push({L,allSingleEdits:2*B.length+1+2*E.length})
 }
 for(let opt of [{},{drop1:0},{dropMagic:1}]){let n=native(2,opt),[z,den]=dense(...n),[s,k]=analyze(...n).val;ok(z*(1n<<BigInt(k))===BigInt(s)*den)}
 out.push({denseIntegerTests:3});return out;
}
function independently(){
 let seed=12919173;const draw=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return Math.floor(seed/4294967296*n)};
 let rank=0n;const image=[];for(let d=0;d<2;d++)for(let s=0;s<2;s++)for(let t=0;t<2;t++)
  image.push(d|(s<<1)|(t<<2)|((d|s)<<3)|((d|((s^1)&t))<<4));
 for(let a=1;a<32;a++)ok(new Set(image.map(x=>par(BigInt(a&x)))).size===2);
 let stab=0;for(let a=0;a<8;a++)for(let b=0;b<8;b++){let signs=new Set();
  for(let x=0;x<8;x++)signs.add(par(BigInt(b&x))^Number(x===7)^Number((x^a)===7));
  if(signs.size===1)stab++}ok(stab===1);
 for(let i=0;i<256;i++){let n=1+draw(7),G=new Set();for(let a=0;a<n;a++){
  if(draw(2))G.add(String(a));for(let b=0;b<a;b++)if(draw(2))G.add(key([a,b]))}
  if(draw(2))G.add("");let v=0;
  for(let x=0;x<2**n;x++){let z=0;for(let k of G)if(dec(k).every(i=>x>>i&1))z^=1;v+=1-2*z}
  let [s,e]=gauss(G);ok(v*2**e===s*2**n)}
 for(let j=0;j<128;j++){
  let H=[0,1,2,3,4].map(i=>["H",i]),enc=[["C",0,5],["C",1,5],["H",5],["T",0,1,5],["H",5]],C=H.concat(enc);
  for(let k=0;k<1+draw(6);k++){let f=new Set();while(f.size<3)f.add(draw(5));C.push(["T",...f])}
  C.push(["H",3]);for(let k=0;k<1+draw(7);k++){C.push(["T",draw(2),5,2+draw(3)]);if(draw(3)===0)C.push(["H",3])}
  C.push(...rev(enc));for(let k=0;k<9;k++){let i=draw(6),j=(i+1+draw(5))%6;
   C.push(draw(2)?["H",i]:[draw(2)?"C":"CZ",i,j])}
  let q=draw(6),[s,e]=analyze(6,C,q).val,[v,d]=dense(6,C,q);ok((v<<BigInt(e))===BigInt(s)*d);
 }
 return {affineCodeDimension:5,cczStateUnsignedStabilizers:stab,gaussianTests:256,randomNativeEncoded:128};
}
if(require.main===module)console.log(JSON.stringify([independently(),...profile()],null,2));
