from pathlib import Path
from itertools import combinations
import json,hashlib,base64,gzip,importlib.util,sys
P=Path(__file__).resolve().parent
def module(n,f):
 s=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def gcov(H,B,U,cuts,proof):
 # Principal block on any actual Hoffman set: K|C=27I+J. Multiplying its Schur bound by 27 gives 27H+H_a H_a^T.
 n=len(H);I=[j for j,v in enumerate(U)if v];Y=[[9*((B[j]>>i)&1)-2 for i in range(n)]for j in I]
 eq=[];ineq=[]
 for k in range(4):
  for S in combinations(range(n),k):
   m=sum(1<<j for j in S)
   if k==3:
    all8=all(H[i][j]==4 for i,j in combinations(S,2));ineq.append((0,m,1,4 if all8 else 1))
    if all8:ineq.append((0,m,-1,-3))
   else:eq.append((0,m,1,99 if not k else 22 if k==1 else 1 if H[S[0]][S[1]]==-5 else 8))
 rows=eq+[(t,m,-s,-v)for t,m,s,v in eq]+ineq+[(1,j,1,h)for j,h in enumerate(U)]
 for i,(a,z)in enumerate(cuts):
  assert 0<=a<n and len(z)==n and all(type(t)==int for t in z)
  rhs=27*sum(x*y*v for x,row in zip(z,H) for y,v in zip(z,row))+sum(x*y for x,y in zip(H[a],z))**2
  rows.append((2,i,1,rhs))
 val=[0]*len(I);tot=0;seen=set()
 for r,p in proof:
  assert type(r)==type(p)==int and r not in seen and 0<=r<len(rows) and p>0;seen.add(r)
  t,m,s,rhs=rows[r];tot+=rhs*p
  if t==2:
   a,z=cuts[m]
   for j,(ix,y)in enumerate(zip(I,Y)):
    if B[ix]>>a&1:val[j]+=p*sum(xx*yy for xx,yy in zip(z,y))**2
  elif t==1:
   if m in I:val[I.index(m)]+=p
  else:
   for j,ix in enumerate(I):
    if B[ix]&m==m:val[j]+=p*s
 assert val and min(val)>=0 and tot<0
 return len(proof),-tot
def run(N,W):
 q=module('physical',N/'verify.py');au=module('labels',P/'labels.py')
 w=json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(P.glob('prices-*.b64')))));full={}
 for br in (12,14):
  v=json.loads((W/f'deep-left-{br}.json').read_text());assert len(v)==(8 if br==12 else 9)
  for s,m in v:assert s not in full;full[s]=(br,m)
 assert set(full)==set(w)
 for s,(br,m)in full.items():
  a,c=map(int,s.split());g=a<<64|c;B,L,U=map(list,zip(*(map(int,t.split(':'))for t in m.split())))
  kind,k,p=w[s];A=q.props(g,B,15);assert A[1]==B;A[2][:]=U;U=A[2];stats=[]
  if kind=='cov':
   stats.append(gcov(A[0],B,U,k,p))
  else:
   orbits={}
   if kind=='orbit':
    perms=au.autom(g,15);bi={b:i for i,b in enumerate(B)}
    for j,b in enumerate(B):
     images={au.action(b,sig)for sig in perms}
     if any(bb not in bi for bb in images):U[j]=0
     orbits[j]=[bi[bb]for bb in images if bb in bi]
    for z in orbits.values():
     h=min(U[j]for j in z);l=max(L[j]for j in z)
     for j in z:U[j]=h;L[j]=l
   else:assert kind=='direct'
   for j,ww in k:
    assert 0<=j<len(B)and U[j]>0;stats.append(q.check(A,j,ww))
    for i in orbits.get(j,[j]):U[i]=0
   if p=='population':assert any(l>u for l,u in zip(L,U))
   else:stats.append(q.check(A,None,p))
  print('PASS',br,s,kind,'checks',len(stats),'terms',sum(t for t,gap in stats),'minimum positive gap',min((gap for t,gap in stats if gap>0),default=0),flush=True)
 print('PASS all 17; J>=15 implies total real centered native span >=13 in rank 38')
if __name__=='__main__':run(*(Path(f).resolve()for f in sys.argv[1:3]))
