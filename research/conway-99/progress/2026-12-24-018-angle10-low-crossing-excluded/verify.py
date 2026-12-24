# Standard-library proof replay; Node.js supplies the exhaustive labeled-core generator.
import sys,json,zlib,base64,subprocess
from pathlib import Path
def prop(cols,rhs,L):
 n=len(cols); by=[[]for _ in rhs]
 for j,rows in enumerate(cols):
  for i in rows:by[i].append(j)
 lo=[0]*n;hi=[min(rhs[i]for i in rows)for rows in cols]
 for _ in range(60):
  ch=False
  for i,js in enumerate(by):
   mn=sum(lo[j]for j in js);mx=sum(hi[j]for j in js)
   if mn>rhs[i]or(i<L and mx<rhs[i]):return None
   for j in js:
    a=max(lo[j],rhs[i]-mx+hi[j])if i<L else lo[j];b=min(hi[j],rhs[i]-mn+lo[j])
    if a>b:return None
    if a>lo[j]or b<hi[j]:lo[j]=a;hi[j]=b;ch=True
  if not ch:break
 return [cols[j]for j in range(n) if hi[j]>lo[j]],[rhs[i]-sum(lo[j]for j in js)for i,js in enumerate(by)],[hi[j]-lo[j]for j in range(n)if hi[j]>lo[j]]
def gf2(cols,rhs,L):
 base={}
 for rows in cols:
  a=sum(1<<i for i in rows if i<L)
  while a:
   k=a.bit_length();b=base.get(k)
   if b is None:base[k]=a;break
   a^=b
 a=sum((rhs[i]%2)<<i for i in range(L))
 while a:
  b=base.get(a.bit_length())
  if b is None:return False
  a^=b
 return True
def bounds1(cols,rhs,L):
 n=len(cols);by=[[]for _ in rhs]
 for j,rows in enumerate(cols):
  for i in rows:by[i].append(j)
 lo=[0]*n;hi=[min(rhs[i]for i in ar)for ar in cols]
 for _ in range(60):
  ch=False
  for i,js in enumerate(by):
   mn=sum(lo[j]for j in js);mx=sum(hi[j]for j in js)
   if mn>rhs[i]or(i<L and mx<rhs[i]):return None
   for j in js:
    a=max(lo[j],rhs[i]-mx+hi[j])if i<L else lo[j];b=min(hi[j],rhs[i]-mn+lo[j])
    if a>b:return None
    if a>lo[j]or b<hi[j]:lo[j]=a;hi[j]=b;ch=True
  if not ch:break
 return lo,hi,by
def pivot(z):
 cs=z['cols'];d=z['d'];L=z['l'];M=z['masks']
 lo,hi,by=bounds1(cs,d,L);fix=[(m.bit_count(),i,m)for i,m in enumerate(M)if lo[i]]
 if fix:return [max(fix)[2]]
 choices=[]
 for i,js in enumerate(by[:L]):
  if not d[i]:continue
  ar=[j for j in js if hi[j]]
  if not ar:raise Exception()
  choices.append((len(ar),-min(M[j].bit_count()for j in ar),-sum(M[j].bit_count()for j in ar),i,ar))
 return [M[j]for j in min(choices)[-1]]
from itertools import combinations,permutations
from collections import Counter
M=[53,77,83,106,154,166,169,212];R=[sum((m>>i&1)<<j for j,m in enumerate(M))for i in range(8)]
D=lambda S:[(1<<i)|(1<<j)for i,j in combinations(range(8),2)if (S[i]&S[j]).bit_count()==1]
P,N=D(R),D(M);ok=lambda p,n:all((not(p>>i&1))or (r&n).bit_count()<=1 for i,r in enumerate(R)) and all((not(n>>j&1))or (m&p).bit_count()<=1 for j,m in enumerate(M))
cand=[[i for i,n in enumerate(N)if ok(p,n)]for p in P];pass
h=Counter();vv=[]
for pi in permutations(range(8)):
 if any(j not in ca for j,ca in zip(pi,cand)):continue
 pt=[(p,N[j])for p,j in zip(P,pi)];u=[2-(R[i]>>j&1)-sum((p>>i&1)*(n>>j&1)for p,n in pt)for i in range(8)for j in range(8)]
 if min(u)<0:continue
 vv.append([p+(n<<8)for p,n in pt]);h[tuple(Counter(u)[j]for j in range(3))]+=1
assert len(vv)==1820

sg=[(1<<i)|(1<<(8+j)) for i in range(8) for j in range(8)]
ss=sorted(set(v for vs in vv for v in vs)|set(sg)|{0});idx={v:i for i,v in enumerate(ss)}
tar=[]
for vs in vv:
 t=[0]*len(ss);t[idx[0]]=11
 for x in vs:t[idx[x]]=1
 for k,v in enumerate(sg):t[idx[v]]=2-(R[k//8]>>(k%8)&1)-sum(x&v==v for x in vs)
 tar.append(t)
def pats(z,X):
 YY=[0]*len(ss);hi=[0]*len(ss)
 for v in X[16:]:YY[idx[v&65535]]+=1
 for m,ar in zip(z['masks'],z['cols']):
  k=idx.get(m&65535);cap=1 if m.bit_count()>=3 else 73
  if k is not None:hi[k]+=min(cap,*(z['d'][r]for r in ar))
 for j,tt in enumerate(tar):
  T=[x-y for x,y in zip(tt,YY)]
  if all(0<=x<=b for x,b in zip(T,hi)):yield j,T
def specialize(z,T):
 nv=len(T);L=z['l'];cs=[];ms=[]
 for m,ar in zip(z['masks'],z['cols']):
  j=idx.get(m&65535)
  if j is not None and T[j]>0:
   cs.append([v+(nv if v>=L else 0)for v in ar]+[L+j]);ms.append(m)
 return dict(d=z['d'][:L]+T+z['d'][L:],l=L+nv,cols=cs,masks=ms)
def unzip(s):return json.loads(zlib.decompress(base64.b64decode(s,validate=True)))
def replay(i,path,tree,T=None):
 z=inst(i,path);stats['nodes']+=1
 if 'instant' in z:assert tree is None;stats['local']+=1;return
 if T is not None:
  if min(T)<0:assert tree is None;return
  z=specialize(z,T)
 p=prop(z['cols'],z['d'],z['l'])
 if p is None:assert tree is None;stats['int']+=1;return
 cs,rhs,hi=p;L=z['l']
 if not gf2(cs,rhs,L):assert tree is None;stats['mod2']+=1;return
 assert tree is not None,(i,path)
 tag,value=tree
 if tag=='p':
  y=[0]*len(rhs);seen=set()
  for j,v in value:
   assert type(j)==type(v)==int and 0<=j<len(y) and j not in seen
   seen.add(j);y[j]=v
  assert all(v>=0 for v in y[L:]) and all(sum(y[j]for j in c)>=0 for c in cs)
  assert sum(a*b for a,b in zip(y,rhs))<0;stats['integer prices']+=1;return
 assert tag=='b';need=pivot(z);assert need and need==[m for m,g in value];stats['covered branches']+=1
 for m,g in value:
  TT=None if T is None else list(T)
  if TT is not None:TT[idx[m&65535]]-=1
  replay(i,path+[m],g,TT)
def main(doc,cmd):
 global inst,stats
 P=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True,bufsize=1)
 def inst(i,pt):
  P.stdin.write(json.dumps([i,pt])+'\n');P.stdin.flush()
  return json.loads(P.stdout.readline())
 g=json.loads(P.stdout.readline());assert g['raw']=={'9':219,'10':7982,'11':29420,'12':41472}
 assert g['hist']=={'9':73,'10':1952,'11':7653,'12':2814} and g['total']==12492 and g['auts']==16
 stats=Counter();par={}
 for enc in doc['parent_groups']:
  d=unzip(enc);assert not (par.keys()&d.keys());par.update(d)
 h2=doc['by_height_two'];low={i for i,e in g['low']};assert len(low)==2025 and set(map(int,par.keys()|h2.keys()))<=low and not(par.keys()&h2.keys())
 for i,e in g['low']:
  k=str(i)
  if k not in h2:replay(i,[],par.get(k));continue
  T0=unzip(h2[k]);seen=set()
  for j,T in pats(inst(i,[]),inst(i,'X')):
   seen.add(str(j));replay(i,[],T0.get(str(j)),T)
  assert set(T0)<=seen
  print('actual matching',i,len(seen),flush=True)
 P.stdin.close();assert P.wait()==0;print('PASS 73 + 1952 colored cores',dict(stats),flush=True)

if __name__=='__main__':
 here=Path(__file__).resolve().parent
 doc={'parent_groups':[],'by_height_two':{}}
 for path in sorted(here.glob('prices-*.json')):
  pkg=json.loads(path.read_text());doc['parent_groups']+=pkg['parent_groups'];doc['by_height_two'].update(pkg['by_height_two'])
 main(doc,['node',str(here/'cores.cjs')])
