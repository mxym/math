'use strict';const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),zlib=require('node:zlib');const seq=n=>Array.from({length:n},(_,i)=>i);
const {enumerate}=require('./geometry.js');
const oracle=(()=>{const pc=x=>{let n=0;for(;x;x&=x-1)++n;return n},bit=(x,i)=>x>>>i&1,assert=k=>{if(!k)throw Error('assert')};function words(A){let ok=(m)=>{for(let i=0;i<27;i++)if(pc(m&A[i])>2-bit(m,i) || (bit(m,i)&&(m&no[i])))return false;return true};let no=Array(27).fill(0);for(let i=0;i<27;i++)for(let j=0;j<i;j++)if(pc(A[i]&A[j])==2-bit(A[i],j)){no[i]|=1<<j;no[j]|=1<<i}
let half=[0,1,2].map(k=>Array.from({length:512},(_,m)=>{let a=pc(m&15),b=pc(m&496);return [m<<(9*k),a,b,a-b]}).filter(z=>z[1]<=3&&z[2]<=3&&ok(z[0])));
let out=[];
for(let x of half[0])for(let y of half[1])if(x[3]==y[3]&&x[1]+y[2]<=3&&ok(x[0]|y[0]))for(let z of half[2])if(x[3]==z[3]&&x[1]+z[2]<=3&&y[1]+z[2]<=3){let m=x[0]|y[0]|z[0];if(ok(m))out.push(m)}
return out}

function targets(a){let b=[72];for(let i=0;i<27;i++){b.push(14-pc(a[i]));for(let j=0;j<i;j++)b.push(2-bit(a[i],j)-pc(a[i]&a[j]));}return b.concat([1,1,1]);}
function column(m){let v=[1];for(let i=0;i<27;i++){v.push(bit(m,i));for(let j=0;j<i;j++)v.push(bit(m,i)*bit(m,j));}let u=[],b=[];for(let j=0;j<3;j++){u.push(pc((m>>>(9*j))&15));b.push(pc((m>>>(9*j))&496));};return v.concat([[0,1],[0,2],[1,2]].map(([i,j])=>+(u[i]+b[j]==3)));}


function budgets(G){
 let b=targets(G),pair=[[0,1],[0,2],[1,2]];
 for(let y=0;y<27;y++){
   let p=Math.floor(y/9);
   for(let k=0;k<3;k++){
     let [i,j]=pair[k];
     if(i!=p&&j!=p&&pc((G[y]>>>(9*i))&15)+pc((G[y]>>>(9*j))&496)==3)b[379+k]--;
   }
 }
 assert(b.length==382);return b
}


return {words,budgets,column};})();


const pc27=x=>{let n=0;for(;x;x&=x-1)++n;return n};
const DATA=Object.create(null), checked=new Set, hist=[0,0,0,0];

const mb=Buffer.from(JSON.parse(fs.readFileSync(path.join(__dirname,'labels.json'),'utf8')),'base64'),label=Array.from({length:mb.length/4},(_,i)=>mb.readUInt32LE(4*i));assert.equal(label.length,8527);assert.equal(new Set(label).size,8527);
const allSeen=new Set();
function receive(s){const a=zlib.inflateSync(Buffer.from(s,'base64'));let at=0;
 function get(){let n=0,m=1;for(;;){assert(at<a.length&&m<=2**49);let v=a[at++];n+=(v&127)*m;if(v<128){assert(Number.isSafeInteger(n));return n;}m*=128;}}
 function vec(){const out=[];let k=-1;for(let t=get();t;t--){k+=1+get();const v=get();out.push([k,v%2?-(v+1)/2:v/2]);}return out;}
 function tree(){let k=get();if(!k)return vec();assert.equal(k,1);return {n:get(),l:tree(),r:tree()}}
 for(let t=get();t;t--){const idx=get(),id=label[idx-1];assert(id!==undefined&&!allSeen.has(id));allSeen.add(id);
  const type=get();let pp;if(type===0)pp=[];else if(type===1)pp=vec();else if(type===3)pp=tree();else{assert.equal(type,2);pp={b:[]};for(let z=get();z;z--)pp.b.push([get(),vec()]);pp.v=vec();}
  DATA[id]=pp;
 }assert.equal(at,a.length);}
const shard=process.argv[2];const dir=path.join(__dirname,'prices');let files=fs.readdirSync(dir).filter(s=>/^part-.*\.json$/.test(s)).sort();assert(files.length>0);
for(const s of files){if(shard!==undefined&&s!==shard)continue;for(const txt of JSON.parse(fs.readFileSync(path.join(dir,s),'utf8')))receive(txt)}

function take(k){return Object.hasOwn(DATA,k)}
function matrix(cols,b,e){
 const rows=Array.from({length:b.length},()=>[]);
 for(let j=0;j<cols.length;j++)for(let i of cols[j])rows[i].push(j);
 return [cols,rows,b,e];
}
function ints(cols,rows,b,e){
 const hi=Int16Array.from(cols,c=>Math.max(0,Math.min(...c.map(k=>b[k])))),lo=new Int16Array(cols.length);
 const ls=new Int32Array(rows.length),hs=Int32Array.from(rows,r=>r.reduce((s,j)=>s+hi[j],0));
 const Q=rows.map((_,i)=>i),seen=Uint8Array.from(Q,()=>1);
 for(let a=0;a<Q.length;a++){let i=Q[a];seen[i]=0;const l=b[i]-ls[i],h=hs[i]-b[i];if(l<0||(e[i]&&h<0))return false;
  for(const j of rows[i]){const nk=Math.min(hi[j],lo[j]+l),nl=e[i]?Math.max(lo[j],hi[j]-h):lo[j];if(nk<nl)return false;
   if(nk===hi[j]&&nl===lo[j])continue;const dl=nl-lo[j],dh=nk-hi[j];lo[j]=nl;hi[j]=nk;
   for(const k of cols[j]){ls[k]+=dl;hs[k]+=dh;if(!seen[k]){Q.push(k);seen[k]=1}}
  }}
 return true;}
function verify(m,p){const [cols,rows,b,e]=m;
 if(!p.length){assert(!ints(cols,rows,b,e));return}
 const y=Array(b.length).fill(0);
 assert(p.every(([i,k])=>Number.isInteger(i)&&i>=0&&i<b.length&&Number.isSafeInteger(k)&&k!=0&&(e[i]||k>=0)));
 assert.equal(new Set(p.map(v=>v[0])).size,p.length);assert(p.reduce((z,v)=>z+Math.abs(v[1]),0)*100<Number.MAX_SAFE_INTEGER);
 for(const [i,k]of p)y[i]=k;
 assert(b.reduce((z,v,i)=>z+v*y[i],0)<0);assert(cols.every(c=>c.reduce((z,i)=>z+y[i],0)>=0));}
function sparseWord(w){const r=[0];const hits=[];
 for(let q=w;q;q&=q-1){const i=31-Math.clz32(q&-q),k=1+i*(i+1)/2;r.push(k);for(const j of hits)r.push(k+1+j);hits.push(i);}
 for(const [idx,[i,j]]of [[0,1],[0,2],[1,2]].entries()){const h=pc27((w>>>(9*i))&15)+pc27((w>>>(9*j))&496);if(h===3)r.push(379+idx);}
 return r;}
function checkCore(id,G,W,b){
 const pr=DATA[id],eq=seq(382).map(i=>i<379),cols=W.map(sparseWord);
 const alive=seq(W.length).map(()=>true);
 if(pr&&!Array.isArray(pr)&&Object.hasOwn(pr,'n')){
    const ord=seq(W.length).sort((j,k)=>W[j]-W[k]);
    function walk(t,ix,rhs){
     if(Array.isArray(t)){verify(matrix(ix.map(j=>cols[j]),rhs,eq),t);return;}
     const j=ix.find(k=>W[k]===t.n);assert(j!==undefined);
     walk(t.l,ix.filter(k=>k!==j),rhs);
     const b2=rhs.slice();for(const i of cols[j])--b2[i];walk(t.r,ix,b2);
    }
    walk(pr,ord,b);hist[3]++;
 }else if(Array.isArray(pr)){verify(matrix(cols,b,eq),pr);hist[pr.length?1:0]++}else{
   for(const [z,pp]of pr.b){assert(Number.isInteger(z)&&z>=0&&z<W.length&&alive[z]);let w=W[z],cc=[],aa=[];
    for(let j=0;j<W.length;j++)if(alive[j]){const q=pc27(W[j]&w);if(q<=2)cc.push(cols[j]);
     if(q<=1){let ca=cols[j].concat([382]);for(let i=0;i<27;i++)if(W[j]>>>i&1)ca.push(383+i);aa.push(ca);}}
    let rhs=b.slice();for(const k of cols[z])rhs[k]--;rhs.push(14-pc27(w));for(let i=0;i<27;i++)rhs.push(2-((w>>>i)&1)-pc27(G[i]&w));
    verify(matrix(cc.concat(aa),rhs,eq.concat(Array(28).fill(true))),pp);alive[z]=false;
   }
   verify(matrix(cols.filter((c,j)=>alive[j]),b,eq),pr.v);hist[2]++;
 }
 checked.add(id);}

enumerate((id,G)=>{if(take(id)){const W=oracle.words(G),rhs=oracle.budgets(G);checkCore(id,G,W,rhs);}});
assert.equal(checked.size,allSeen.size);if(shard===undefined)assert.equal(checked.size,8527);assert(checked.size>0);console.log('PASS 12-edge A2',checked.size,hist);
