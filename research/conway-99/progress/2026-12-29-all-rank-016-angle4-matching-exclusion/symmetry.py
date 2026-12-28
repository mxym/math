"""Certified transports only: both ordinary nuclei, optional common sign, and the identical marked matching."""
from pathlib import Path
import itertools,runpy,functools
P=runpy.run_path(str(Path(__file__).resolve().with_name('iso.py')));root=P['root'];elig=P['elig'];A=P['A'];du=P['du'];au=P['au']
def incid(o):
 z=4;d=[]
 for i in range(16):
  if i in o:d.append(o.index(i))
  else:d.append(z);z+=1
 return d
@functools.lru_cache(None)
def perms(k,j):
 a,b=elig(k)[j];sh=[root(k)[a],root(k)[b]];bs=[incid(t)for t in sh];bs[1]=[i+12 if i>=4 else i for i in bs[1]];result=set()
 for pi in itertools.permutations(range(4)):
  sg=pi[0]>=2
  if any((pi[s]>=2)!=(sg^(s>=2))for s in range(4)):continue
  for sw in (0,1):
   opts=[]
   for x in range(2):
    y=x^sw;l=[]
    for al in au():
     m=tuple(du[t]for t in al)if sg else al
     if all(m[sh[x][t]]==sh[y][pi[t]]for t in range(4)):l.append(m)
    opts.append(l)
   for m,n in itertools.product(*opts):
    f=[None]*28
    for x,t in enumerate((m,n)):
     for z,idx in enumerate(bs[x]):
      to=bs[x^sw][t[z]];assert f[idx]in(None,to);f[idx]=to
    assert sorted(f)==list(range(28))
    for x in range(2):
     for s,t in itertools.combinations(range(16),2):
      m0=(m,n)[x];assert ((A[s]>>t)&1)==((A[m0[s]]>>m0[t])&1)
    result.add(tuple(f))
 assert tuple(range(28))in result;return sorted(result)
def groups(lines):
 D={};kin=[]
 for j,row in enumerate(lines):
  s=row.split();k,id=map(int,s[1:3]);G=tuple(map(int,s[3:]));assert (k,id,G)not in D;D[k,id,G]=j;kin.append((k,id,G))
 res={}
 for j,(k,id,G)in enumerate(kin):
  if j in res:continue
  orb={j}
  for f in perms(k,id):
   g=[0]*28
   for i,m in enumerate(G):
    v=0
    while m:x=m&-m;m-=x;v|=1<<f[x.bit_length()-1]
    g[f[i]]=v
   n=D.get((k,id,tuple(g)))
   if n is not None:orb.add(n)
  assert j==min(orb) and all(n not in res for n in orb)
  for n in orb:res[n]=j
 assert len(res)==len(lines);return res
if __name__=='__main__':
 import sys,collections
 R=groups(open(sys.argv[1]).read().splitlines());print('literal',len(R),'representatives',len(set(R.values())),'sizes',collections.Counter(collections.Counter(R.values()).values()))
