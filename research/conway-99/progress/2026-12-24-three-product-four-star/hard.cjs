const {D4}=require("./catalog.cjs");
const C8=[53,77,83,106,154,166,169,212];
const FN8=Array.from({length:16},(_,i)=>i<8?C8[i]<<8:C8.reduce((v,a,k)=>v+((a>>(i-8)&1)<<k),0));
const PS=a=>a.length?a.flatMap(x=>PS(a.filter(y=>y!=x)).map(b=>[x,...b])):[[]];const idm=(m,n=18)=>Array.from({length:n},(_,i)=>i).filter(i=>m>>i&1);
const pop=a=>{let z=0;for(;a;a&=a-1)z++;return z};
const H16=[];for(let pp=0;pp<256;pp++)if(pop(pp)==4)for(let nn=0;nn<256;nn++)if(pop(nn)==4){let m=pp|nn<<8;
let e=idm(pp,8).reduce((v,p)=>v+pop(C8[p]&nn),0);if(e<11||e>12)continue;
if(FN8.some((v,i)=>pop(v&(m>>i&1?m:65535^m))>3))continue;
H16.push([m,e]);}

function local(X,hh,e,prior0,ts){
let A=idm(hh&511),B=idm(hh&~511),C=idm(511^hh&511),D=idm((511<<9)^hh&~511),opts=new Map(),base=new Set(),sum=0;
if(e==11&&C.some(i=>!(X[i]&hh))&&D.some(i=>!(X[i]&hh)))return [];
if([...C,...D].some(i=>pop(X[i]&hh)>2))return [];
function lists(part,req,base){
let col=part.map(k=>pop(X[k]&hh));let ans=[],v=[];
function step(k){if(k==4){if(col.some(u=>u))return;ans.push(v.slice());return}
for(let f=1;f<32;f++)if(pop(f)==req[k]){let s=0,ok=true;
for(let j=0;j<5;j++)if(f>>j&1){s|=1<<part[j];if(!col[j])ok=false}
if(!ok)continue;for(let j=0;j<5;j++)col[j]-=f>>j&1;v.push(s|base[k]);step(k+1);v.pop();for(let j=0;j<5;j++)col[j]+=f>>j&1;}}
step(0);return ans}
for(let [M,ev] of H16)if(ev==e){let pp=idm(M&255),nn=idm(M&65280),ep=idm((65535^M)&255),en=idm((65535^M)&65280);
for(let P of PS(A))for(let Q of PS(B)){
if(P.some((p,i)=>Q.some((q,j)=>(X[p]>>q&1)!=(FN8[pp[i]]>>nn[j]&1))))continue;
let loc=[];pp.forEach((k,i)=>loc[k]=P[i]);nn.forEach((k,i)=>loc[k]=Q[i]);
let u=ep.map(k=>idm(FN8[k]&M).reduce((v,j)=>v|(1<<loc[j]),0)),v=en.map(k=>idm(FN8[k]&M).reduce((v,j)=>v|(1<<loc[j]),0)),cross=ep.map(k=>en.reduce((v,j,s)=>v+((FN8[k]>>j&1)<<s),0));
let canon=PS([0,1,2,3]).flatMap(pa=>PS([0,1,2,3]).map(pb=>[pa.map(a=>u[a]).join('.'),pb.map(b=>v[b]).join('.'),pa.map(a=>pb.reduce((s,b,k)=>s+((cross[a]>>b&1)<<k),0)).join('.')].join('!'))).sort()[0];if(base.has(canon))continue;base.add(canon);
for(let U of lists(C,u.map(pop),u))for(let V of lists(D,v.map(pop),v)){
let G=X.slice();for(let [id,m] of [...U,...V].entries()){let y=id<4?cross[id]<<22:ep.reduce((s,p,k)=>s+((cross[k]>>(id-4)&1)<<(18+k)),0);G.push(m|y);for(let a of idm(m))G[a]|=1<<(18+id)}
if(G.some((a,i)=>G.slice(0,i).some((b,j)=>pop(a&b)+(a>>j&1)>2)))continue;
// Optional 016 exterior height-two independence among already named H common sites.
let h2=[...C,...D].filter(i=>pop(X[i]&hh)==2);if(h2.some(i=>h2.some(j=>X[i]>>j&1)))continue;
sum++;let uk=[...U].sort((a,b)=>a-b),vk=[...V].sort((a,b)=>a-b),key=uk.join('.')+'|'+vk.join('.');
let pa=[0,1,2,3].sort((a,b)=>U[a]-U[b]),pb=[0,1,2,3].sort((a,b)=>V[a]-V[b]);let cm=pa.map(a=>pb.reduce((v,b,j)=>v+((cross[a]>>b&1)<<j),0));key+=';'+cm.join('.');if(!opts.has(key))opts.set(key,[uk,vk,cm]);
}}}
return [...opts.values()];}
function whole(X,hh,nb,ans,details=false){
let m=hh.length,lab=new Map(),S=[],inc=[],cset=[],maps=[],vlist=new Map();for(let j=0;j<m;j++){
let p=ans[j],jj=nb[j],d=jj.length,cmap=[];for(let s=0;s<2;s++)for(let a=0;a<4;a++){let label=a<d?(s?jj[a]+'+'+j:j+'+'+jj[a]):j+'.'+s+'.'+a,sign=s?-1:1,sig=a<d?(s?p.b:p.a)[a]:p.more[(s?4-d:0)+a-d];
if(!lab.has(label)){let id=S.length;lab.set(label,id);S.push(sig);inc.push(Array(m).fill(0));}
let k=lab.get(label);if(S[k]!=sig)throw 'unmatch';inc[k][j]=sign;cmap.push(k);}
maps.push(cmap);}
let z=S.length,unk=Array.from({length:z},()=>Array(z).fill(-1));for(let j=0;j<m;j++){
let v=maps[j],c=ans[j].c;for(let a=0;a<8;a++)for(let b=a;b<8;b++){let bit=a<4&&b>=4?c[a]>>(b-4)&1:0;let i=v[a],k=v[b];if(unk[i][k]>=0&&unk[i][k]!=bit)return false;unk[i][k]=unk[k][i]=bit;}}
let ways=unk.map(rr=>rr.reduce((s,x,j)=>s+((x==1)<<j),0)),incX=X.map((r,p)=>S.reduce((s,v,j)=>s+((v>>p&1)<<j),0));
for(let i=0;i<z;i++)for(let j=0;j<i;j++){let sw=pop(S[i]&S[j])+pop(ways[i]&ways[j]);if(sw>2-Number(unk[i][j]==1))return false;if(sw==2&&unk[i][j]<0)unk[i][j]=unk[j][i]=0}
for(let i=0;i<z;i++)for(let p=0;p<18;p++)if(pop(S[i]&X[p])+pop(ways[i]&incX[p])>2-(S[i]>>p&1))return false;
// Each nonzero z lives on complete q-field supports (and x's), so unknown outside every named core cannot affect their signed neighborhood equation.
for(let i=0;i<z;i++){let xxx=unk[i].map((s,k)=>s<0?k:-1).filter(k=>k>=0),z0=inc[i];let tgt=hh.map((h,j)=>-4*z0[j]-(pop(S[i]&h&511)-pop(S[i]&h&~511))-inc.reduce((v,r,k)=>v+(unk[i][k]==1?r[j]:0),0));
let sl=tgt.map(()=>[0,0]);for(let k of xxx)inc[k].forEach((v,j)=>{if(v)sl[j][+(v<0)]++});if(tgt.some((v,j)=>v>sl[j][0]||-v>sl[j][1]))return false;
}

let hsign=[];for(let i=0;i<m;i++)for(let j=0;j<i;j++){
let gx=X.map((_,p)=>(p<9?1:-1)*(1-(hh[i]>>p&1)-(hh[j]>>p&1))),gz=inc.map(v=>-v[i]-v[j]),g=[...gx,...gz];if(g.some(x=>Math.abs(x)>1))throw 'nonunit';hsign.push(g);
for(let s of [-1,1]){let xp=gx.reduce((v,t,p)=>v+(+(t==s)<<p),0),ze=gz.reduce((v,t,p)=>v+(+(t==s)<<p),0);
let ed2=X.reduce((v,a,p)=>v+(xp>>p&1)*pop(xp&a),0)+S.reduce((v,a,p)=>v+2*(ze>>p&1)*pop(xp&a),0)+ways.reduce((v,a,p)=>v+(ze>>p&1)*pop(ze&a),0);if(ed2>4)return false;}}
const all=(1<<z)-1,fx=[],fz=[];
for(let j=0;j<m;j++){let qx=X.map((_,p)=>(p<9?1:-1)*(hh[j]>>p&1)),ex=X.map((_,p)=>(p<9?1:-1)*(1-(hh[j]>>p&1))),tz=inc.map(v=>v[j]);fx.push(qx,ex);fz.push(tz,tz.map(t=>-t));}
for(let f of hsign){fx.push(f.slice(0,18));fz.push(f.slice(18));}
let wm=fx.map((g,t)=>[1,-1].map(s=>[g.reduce((v,g,i)=>v+(+(s==g)<<i),0),fz[t].reduce((v,g,i)=>v+(+(s==g)<<i),0)]));
let dom=[];
for(let i=0;i<z;i++){let unk1=unk[i].map((u,k)=>u<0?k:-1).filter(k=>k>=0);let arr=[];let row=ways[i],s=S[i],cs=unk1.map(k=>1<<k);let rem=unk1.reduce((a,k)=>a|1<<k,0);let prefix=wm.map(v=>v.map(([A,B])=>pop(A&s)+pop(B&row)));
function walk(k,extra,mask,rg){if(pop(extra)+pop(s)+pop(row)>14)return;
for(let j=0;j<wm.length;j++){let cp=prefix[j][0]+pop(extra&wm[j][0][1]),cn=prefix[j][1]+pop(extra&wm[j][1][1]),ep=pop(rg&wm[j][0][1]),en=pop(rg&wm[j][1][1]),sg=fz[j][i];
if(j<2*m&&sg){let dp=sg>0?0:4,dn=4-dp;if(cp>dp||cn>dn||cp+ep<dp||cn+en<dn)return;}
else {let d=-4*sg;if(cp-cn-en>d||cp-cn+ep<d)return;if(!sg&&Math.max(cp,cn)>(j>=2*m?4:j%2==0?2:3))return;if(sg&&Math.min(cp,cn)>2)return;}}
if(k==cs.length){for(let p=0;p<18;p++)if(pop(s&X[p])+pop(mask&incX[p])>2-(s>>p&1))return;for(let p=0;p<z;p++)if(p!=i&&pop(s&S[p])+pop(mask&ways[p])>2-(mask>>p&1))return;arr.push(mask);return;}
walk(k+1,extra,mask,rg^cs[k]);walk(k+1,extra|cs[k],mask|cs[k],rg^cs[k]);}
walk(0,0,row,rem);if(!arr.length)return false;dom.push(arr);}
function ac(D){while(true){let L=D.map(aa=>aa.reduce((v,r)=>v&r,all)),U=D.map(aa=>aa.reduce((v,r)=>v|r,0)),chg=false;
for(let i=0;i<z;i++){let lo=0,hi=0;for(let j=0;j<z;j++){lo|=(L[j]>>i&1)<<j;hi|=(U[j]>>i&1)<<j}
let n=D[i].filter(mask=>{if((mask&lo)!=lo||(mask&hi)!=mask)return false;
for(let k=0;k<z;k++)if(k!=i&&pop(S[i]&S[k])+pop(mask&L[k])>2-(mask>>k&1))return false;return true;});if(!n.length)return false;
if(n.length<D[i].length){D[i]=n;chg=true}}
if(!chg)return true;}}
return ac(dom)}
function star(fs,cs,CACHE,stop=true){
let X=fs.map(m=>m<<9);for(let k=0;k<9;k++)X.push(fs.reduce((u,v,j)=>u+((v>>k&1)<<j),0));
let m=cs.length,hh=cs.map(([a,b])=>a|b<<9),nb=hh.map((h,i)=>hh.map((b,j)=>j!=i&&pop(h&b)==4?j:-1).filter(j=>j>=0));
let domains=hh.map((h,i)=>{let key=[fs,...cs[i]].join(';');if(!CACHE.has(key))CACHE.set(key,local(X,h,cs[i][2]));
let opts=CACHE.get(key),targ=nb[i],d=targ.length,out=new Map();
for(let [up,dn,cm] of opts){let xx=[up,dn].map((us,s)=>{let seen=new Map();for(let pi of PS([0,1,2,3])){let p=pi.map(g=>us[g]);if(targ.some((j,k)=>{let t=p[k],P=hh[j]&511,B=hh[j]&~511;return s==0?((t&511&~P)||(t&B)):((t&P)||(t&(511<<9)&~B))}))continue;
let pj=pi.slice(0,d).concat(pi.slice(d).sort((a,b)=>us[a]-us[b]||a-b));let aa=pj.slice(0,d).map(a=>us[a]),ar=pj.slice(d).map(a=>us[a]),key=pj.join(',');seen.set(key,[aa,ar,pj]);}return [...seen.values()]});
for(let [a,A,pa] of xx[0])for(let [b,B,pb] of xx[1]){let c=pa.map(i=>pb.reduce((v,j,k)=>v+((cm[i]>>j&1)<<k),0));let key=[a,b,A,B,c].join(';');out.set(key,{a,b,more:[...A,...B],c});}
}return [...out.values()]});
let sz=domains.map(a=>a.length),ord=hh.map((h,i)=>i).sort((i,j)=>sz[i]-sz[j]);let ans=Array(m),nodes=0,sols=0;let L=X.map((a,i)=>X.map((b,j)=>2-(a>>j&1)-pop(a&b)));
function rec(k){if(k==m){if(!whole(X,hh,nb,ans))return false;sols++;return stop;}let i=ord[k];
for(let o of domains[i]){if(nb[i].some((j,t)=>ans[j]&&(o.a[t]!==ans[j].b[nb[j].indexOf(i)]||o.b[t]!==ans[j].a[nb[j].indexOf(i)])))continue;
ans[i]=o;let arr=[];for(let j=0;j<m;j++)if(ans[j]){arr.push(...ans[j].more);nb[j].forEach((l,t)=>{if(!ans[l]||l<j)arr.push(ans[j].a[t],ans[j].b[t]);})}
let used=Array.from({length:18},()=>Array(18).fill(0)),good=true;for(let mask of arr){let v=idm(mask);for(let a of v)for(let b of v)if(a<b&&++used[a][b]>L[a][b])good=false;}
nodes++;if(good&&rec(k+1))return true;ans[i]=null;}return false}
rec(0);return [sz,nodes,sols]}
const hard=[17,45,46,96,164,235,239,250,261,262,264,266],cc=new Map();for(let h of hard){let q=star(...D4[h],cc);console.log("four cores",h,JSON.stringify(q));if(q[2])throw "surviving core";}console.log("PASS all 12 hard four-cliques");
