from itertools import *
from collections import Counter,defaultdict
def pc(x):return x.bit_count()
def po(x):return [i for i in range(x.bit_length()) if x>>i&1]
def bits(it):return sum(1<<i for i in it)
def gen(k=2):
 if k==2:
  ws=sorted(list(range(16))*2)
  old=[(i,e) for i in range(4) for e in [-1,1]]
 elif k==3:
  ws=sorted(list(range(16))+[w for w in range(16) if pc(w)!=1])
  old=[(i,e) for i in range(4) for e in [-1,-1,1]]
 assert len(ws)+len(old)==40
 V=[tuple(2*((w>>i)&1)-1 for i in range(4)) for w in ws]+[tuple(2*s if i==j else 0 for i in range(4)) for j,s in old]
 dot=lambda s,t:sum(x*y for x,y in zip(V[s],V[t]))
 O=[]
 for s in range(40):
  neigh=[t for t in range(40) if dot(s,t)<0]
  chooser=[]
  # group types first for manual speed (degree may >14)
  ty=defaultdict(list)
  for t in neigh:ty[V[t]].append(t)
  T=list(ty)
  for n in product(*(range(len(ty[t])+1) for t in T)):
   if sum(n)>14:continue
   if any(sum(t[i]*a for t,a in zip(T,n))!=-4*V[s][i] for i in range(4)):continue
   # group of size 2 must see its opposite site to avoid genuine026
   if k==2 and s>=len(ws) and not any(a and dot(s,ty[t][0])==-4 for a,t in zip(n,T)):continue
   for v in product(*(combinations(ty[t],a) for t,a in zip(T,n))):
    u=bits(chain.from_iterable(v));chooser.append(u)
  O.append(sorted(chooser))
 return V,O,ws
from itertools import *
from collections import Counter,defaultdict,deque
from fractions import Fraction
from math import comb
def fam(f):
 V=list(product([-1,1],repeat=4))+[tuple(2*s if i==j else 0 for i in range(4)) for j in range(4) for s in [-1,1]]
 ix={v:i for i,v in enumerate(V)}
 if f==442:m=[(2 if i<16 else 1) for i in range(24)]
 else:m=[2-int(sum(x==1 for x in v)==1) if i<16 else 2-int(2 in v) for i,v in enumerate(V)]
 # word count deficiency = 1 if exactly one plus. old +double once.
 def matperm(M,c):return tuple(ix[tuple(sum(x*y for x,y in zip(row,v))//c for row in M)] for v in V)
 Gs=[tuple(ix[tuple(-x if j==0 else x for j,x in enumerate(v))] for v in V)]
 for i in range(3):
  ls=list(range(4));ls[i],ls[i+1]=ls[i+1],ls[i];Gs.append(tuple(ix[tuple(v[k] for k in ls)] for v in V))
 Gs.append(matperm([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]],2))
 G={tuple(range(24))};Q=list(G)
 while Q:
  a=Q.pop()
  for g in Gs:
   t=tuple(g[x] for x in a)
   if t not in G:G.add(t);Q.append(t)
 D=[g for g in G if all(m[g[x]]==m[x] for x in range(24))];assert len(G)==1152
 neg=[ix[tuple(-a for a in v)] for v in V]
 dot=lambda a,b:sum(x*y for x,y in zip(V[a],V[b]))
 return V,m,D,neg,dot
def full(k):
 # actual fixed 40 word multiset, independent of coordinate ordering in fam().
 V,O,ws=gen(k)
 neg=lambda t:tuple(-x for x in t)
 dot=lambda u,v:sum(a*b for a,b in zip(u,v))
 for i in range(40):
  groups=Counter(V);a=V[i]
  choose=[]
  for mask in O[i]:
   n=Counter(V[j] for j in po(mask));op=n[neg(a)]
   if groups[a]+groups[neg(a)]==3 and groups[a]==1 and op==1:continue
   match=sum(min(h,n[tuple(-aa-rr for aa,rr in zip(a,r))]) for r,h in n.items() if r!=neg(a))//2
   if pc(mask)-match>7:continue
   choose.append(mask)
  O[i]=choose
 def equiv(i):
  X=V[i];return (mGroup[X],mGroup[neg(X)],tuple(sorted(X)))
 mGroup=Counter(V)
 # exact G and row orbit: choose one p per type class, then quotient r/t choices fixing p.
 W,ms,G,negs,dt=fam(442 if k==2 else 334);ix={x:i for i,x in enumerate(W)}
 from collections import defaultdict
 bins=defaultdict(list)
 for i,x in enumerate(V):bins[x].append(i)
 desc=[]
 for p in range(40):
  if p!=bins[V[p]][0] or ix[V[p]]!=min(g[ix[V[p]]] for g in G):continue
  if mGroup[neg(V[p])]<2:continue
  old=V[p];F=[v for v in W if v>neg(v) and v not in (old,neg(old)) and dot(old,v)==0]
  assert len(F)==3
  Gp=[g for g in G if g[ix[old]]==ix[old]]
  Qseen=set();Rseen=set()
  for mask in O[p]:
   uu=po(mask);R=tuple(j for j in uu if V[j]!=neg(old))
   if len(R)!=4:continue
   fp=[ix[V[j]] for j in R]
   if len(set(fp))!=4:continue
   parts=tuple((j,h,tuple(t for t in R if dot(V[t],v)*h>0)) for j,v in enumerate(F) for h in (-1,1))
   if len(set(tuple(tset) for j,h,tset in parts))!=6:continue
   assert all(len(tset)==2 for j,h,tset in parts)
   if any(r in Rseen for r in [tuple(sorted(fp))]):continue
   for g in Gp:Rseen.add(tuple(sorted(g[a] for a in fp)))
   # By twin permutation, for each target label of double group there is one possible tip up to site swaps
   tip=[bins[tuple(-h*x for x in F[j])][0] for j,h,tset in parts]
   must={p:mask}; never={}
   for t in R:must[t]=bits([p]+[b for b,(_,h,tset) in zip(tip,parts) if t in tset])
   for b,(j,h,tset) in zip(tip,parts):must[b]=bits(tset);never[b]=bits(set(R)-set(tset))
   ns=[]
   for i in range(40):
    raw=[m for m in O[i] if (m&must.get(i,0))==must.get(i,0) and not (m&never.get(i,0))]
    if i==p:raw=[mask]
    if i!=p:raw=[m for m in raw if ((m>>p)&1)==((mask>>i)&1) and pc(m&mask)<=2-((m>>p)&1)]
    ns.append(raw)
   print('case',k,p,[V[t] for t in R], 'R opts',[len(ns[t]) for t in R],'tip',[len(ns[t]) for t in tip],flush=True)
   desc.append((p,R,tip,ns,must,never))
 return V,O,desc
def thick(k,V,case):
 p,R,tip,ns,mu,ne=case;W,m,G,neg,dt=fam(442 if k==2 else 334)
 ix={v:i for i,v in enumerate(W)};rl=[ix[V[t]] for t in R];ap=ix[V[p]]
 Q=[g for g in G if g[ap]==ap and set(g[j] for j in rl)==set(rl)]
 roles=['f']*40
 for j in po(ns[p][0]):roles[j]='n'
 for j in R:roles[j]='r'
 for j in tip:roles[j]='t'
 roles[p]='p'
 key=[(ix[v],roles[j]) for j,v in enumerate(V)]
 cells=sorted(set(key))
 loc=[[i for i in range(40) if key[i]==a] for a in cells]
 # fill histogram of all noncore sites adjacent to ONE R, a required common p and UNIQUE tips 
 fixed=bits([p]+tip)
 assert all(len({z&fixed for z in ns[i]})==1 for i in R)
 catalog=[]
 for i in R:
  ds={}
  for z in ns[i]:
   t=z&~fixed;cap=tuple(sum((t>>j)&1 for j in row) for row in loc)
   ds[cap]=1
  catalog.append(list(ds))
 G1=[]
 for g in Q:
  a=[cells.index((g[v],r)) for v,r in cells]
  b=[rl.index(g[j]) for j in rl]
  G1.append((tuple(a),tuple(b)))
 seen=set();branches=[];nvalid=0
 for slots in product(*catalog):
  if any(sum(row)>len(loc[i]) for i,row in enumerate(zip(*slots))):continue
  nvalid+=1;pattern=tuple(bytes(r) for r in slots)
  if pattern in seen:continue
  for to,sh in G1:
   tr=[bytearray(len(cells)) for i in range(4)]
   for i in range(4):
    for t,h in enumerate(slots[i]):
     if h:tr[sh[i]][to[t]]=h
   seen.add(tuple(map(bytes,tr)))
  occ=[0]*len(loc); ZZ=[]
  for i,r in enumerate(R):
   z=ns[r][0]&fixed
   for j,h in enumerate(slots[i]):
    z|=bits(loc[j][occ[j]:occ[j]+h]);occ[j]+=h
   assert z in ns[r],(key,r,z)
   ZZ.append(z)
  branches.append(ZZ)
 print('thick',k,p,R,'local',list(map(len,catalog)),'valid',nvalid,'orbits',len(branches),flush=True)
 return branches

SOLVE="const fs=require('fs'),dt=JSON.parse(fs.readFileSync(0,'utf8')),pcc=new Uint8Array(1<<20);for(let i=1;i<pcc.length;i++)pcc[i]=pcc[i>>1]+(i&1);const n=40,F=(1<<20)-1,bit=(i)=>(1<<(i%20));let TT=Date.now(),grand=0,controls=0;\nfor(const row of dt){\n const {k,j,p,R,V,N,B}=row,all=N.map(os=>os.map(q=>{let a=q%1048576,b=Math.floor(q/1048576),u=[];for(let i=0;i<n;i++)if((i<20?a:b)&bit(i))u.push(i);return [a,b,u,q]})); const state0=all.map(os=>os.map((v,i)=>i));\n const groups=[];{let ss=new Set();for(let i=0;i<n;i++)if(!ss.has(i)){let v=V[i];let A=[],B=[];for(let j=0;j<n;j++)if(V[j].every((x,l)=>x===v[l]))A.push(j);else if(V[j].every((x,l)=>x===-v[l]))B.push(j);for(let t of [...A,...B])ss.add(t);let ids=[...A,...B],forms=[];for(let m=0;m<1<<(A.length*B.length);m++){\n let e=pcc[m],d=ids.length;if(d===2&&e!=1||d===3&&e!=0&&e!=2||d===4&&![1,2,4].includes(e))continue;\n const x=ids.map(()=>[0,0]);for(let z=0;z<A.length*B.length;z++)if((m>>z)&1){let ai=Math.floor(z/B.length),bi=A.length+(z%B.length),u=ids[ai],v=ids[bi];x[ai][v>=20?1:0]|=bit(v);x[bi][u>=20?1:0]|=bit(u)}\n if(d===4&&e===2&&!x.some(s=>pcc[s[0]]+pcc[s[1]]===2))continue;\n forms.push(x)}\n let mask=[0,0];for(let t of ids)mask[t>=20?1:0]|=bit(t);\n groups.push([ids,forms,mask])}}\n function prop(S){\n for(let it=0;it<35;it++){\n const L=[new Int32Array(n),new Int32Array(n)],U=[new Int32Array(n),new Int32Array(n)],Bad=[new Int32Array(n),new Int32Array(n)],C=Array.from({length:n},()=>new Int8Array(n));\n for(let i=0;i<n;i++){if(S[i].length===0)return false;let a=F,b=F,c=0,d=0;for(let h of S[i]){let [u,v]=all[i][h];a&=u;b&=v;c|=u;d|=v}L[0][i]=a;L[1][i]=b;U[0][i]=c;U[1][i]=d}\n for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){const ti=i>=20?1:0,tj=j>=20?1:0;if((L[tj][i]&bit(j))||(L[ti][j]&bit(i))){L[tj][i]|=bit(j);L[ti][j]|=bit(i)}}\n for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let c=pcc[L[0][i]&L[0][j]]+pcc[L[1][i]&L[1][j]],a=(L[j>=20?1:0][i]&bit(j))?1:0;C[i][j]=C[j][i]=c;if(c+a>2)return false;if(c+a===2){Bad[j>=20?1:0][i]|=bit(j);Bad[i>=20?1:0][j]|=bit(i)}}\n let ch=0;\n for(let i=0;i<n;i++){let la=L[0][i],lb=L[1][i],ua=0,ub=0,ti=i>=20?1:0;for(let j=0;j<n;j++)if((U[ti][j]&bit(i))&&C[i][j]<2){if(j<20)ua|=bit(j);else ub|=bit(j)}\n let out=[];for(let h of S[i]){let [a,b,u]=all[i][h];if((a&la)!=la||(b&lb)!=lb||(a&~ua)||(b&~ub))continue;let ok=true;for(let j=0;j<n;j++)if(i!==j){let m=pcc[a&L[0][j]]+pcc[b&L[1][j]];if(m>2||(m==2&&((j<20?a:b)&bit(j)))){ok=false;break}}if(ok)for(let j of u){if(((j<20?la:lb)&bit(j)))continue;if((a&Bad[0][j])||(b&Bad[1][j])){ok=false;break}}if(ok)out.push(h)}if(!out.length)return false;ch+=S[i].length-out.length;S[i]=out}\n for(let [ids,forms,mask] of groups){let possible=[];for(let f of forms)if(ids.every((v,t)=>S[v].some(h=>((all[v][h][0]&mask[0])===f[t][0]&&(all[v][h][1]&mask[1])===f[t][1]))))possible.push(f);if(!possible.length)return false;\n ids.forEach((v,t)=>{let a=S[v].filter(h=>possible.some(f=>(all[v][h][0]&mask[0])===f[t][0]&&(all[v][h][1]&mask[1])===f[t][1]));ch+=S[v].length-a.length;S[v]=a})}\n // pairwise support on the smallest domains; exact enough to be useful\n for(let i=0;i<n;i++)if(S[i].length>1&&S[i].length<=12){for(let j=0;j<n;j++)if(i!==j&&S[j].length>1){const l=bit(j),r=bit(i),ti=i>=20?1:0,tj=j>=20?1:0;let a=S[j].filter(g=>{let v=all[j][g],b=(v[ti]&r)?1:0;return S[i].some(h=>{let u=all[i][h];return ((u[tj]&l)?1:0)==b&&pcc[u[0]&v[0]]+pcc[u[1]&v[1]]<=2-b})});if(!a.length)return false;ch+=S[j].length-a.length;S[j]=a}}\n if(!ch)return true\n }return true}\n let total=0,cut=0,none=0,hold=[],found=[];let limit=200000;\n for(let s=0;s<B.length;s++){\n let nodes=0,sol=null;let S=state0.map(v=>v.slice());R.forEach((v,h)=>{S[v]=[N[v].indexOf(B[s][h])];if(S[v][0]<0)throw 'binding'});\n function dfs(st){if(++nodes>limit)return -1;if(!prop(st))return 0;let h=-1,ls=10000;for(let i=0;i<n;i++)if(st[i].length>1&&st[i].length<ls){ls=st[i].length;h=i}if(h<0){sol=st.map((h,i)=>all[i][h[0]][3]);return 1}for(let t of st[h]){let g=st.slice();g[h]=[t];let v=dfs(g);if(v)return v}return 0}\n let w=dfs(S);total+=nodes;if(w===0){cut++;if(nodes===1)none++}else if(w===1)found.push([s,sol]);else hold.push(s);\n if((s+1)%20==0)console.log('partial',k,j,s+1,cut,none,hold.length,found.length,((Date.now()-TT)/1000).toFixed(1))\n }\n console.log('FINAL',k,j,B.length,'CLOSED',cut,'HOLD',hold.length,'SOL',found.length,'nodes',total);if(row.control===1){if(found.length!==1||hold.length)throw 'positive control lost';controls++}else if(row.control===-1){if(cut!==1||hold.length||found.length)throw 'negative control missed';controls++}else {if(cut!==B.length||hold.length||found.length)throw 'unclosed orbit';grand+=cut;}\n}if(grand!==249||controls!==4)throw 'coverage';console.log('PASS 7 rooted types, 249/249 four-singleton-neighborhood orbits, positive and negative controls at both packet types')"

import os,sys,json,shutil,subprocess,hashlib,contextlib
def main():
 rows=[];counts=[]
 for k in (2,3):
  V,O,C=full(k);assert len(C)=={2:2,3:5}[k]
  for j,c in enumerate(C):
   p,R,t,ns,mu,ne=c;B=thick(k,V,c);counts.append(len(B));rows.append(dict(k=k,j=j,p=p,R=R,V=V,N=ns,B=B))
  # Positive control for exact graph propagation/search only (not an SRG): a disjoint union
  # of complete bipartite graphs between opposite, equal-axis row classes; add decoy empty options.
  true=[bits(h for h,v in enumerate(V) if all(a==-b for a,b in zip(v,x))) for x in V]
  assert all(true)
  R=list(range(4));N=[[x,0] for x in true];rows.append(dict(k=k,j='control+',R=R,V=V,N=N,B=[[true[r] for r in R]],control=1))
  # Negative control: force two fixed distinct vertices to share three new neighbors.
  bad=true[:]
  for u in (0,1):
   for z in (5,6,7):
    bad[u]|=1<<z;bad[z]|=1<<u
  N=[[x] for x in bad];rows.append(dict(k=k,j='control-',R=R,V=V,N=N,B=[[bad[r] for r in R]],control=-1))
 assert counts==[43,6,70,7,21,10,92],counts
 payload=json.dumps(rows,separators=(',',':')).encode();print('bound input:',hashlib.sha256(payload).hexdigest(),flush=True)
 subprocess.run([shutil.which('node') or 'node','-e',SOLVE],input=payload,check=True)
if __name__=='__main__':main()
