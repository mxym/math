#!/usr/bin/env python3
"""T=0: count forced 44-companions by true cut normal in H."""
from models import *
assert __debug__
Q=[v for v in Y if sum(v)==2]
def null(mat):
 m=[list(row)for row in mat];piv=[];d=0;n=len(m[0])
 for j in range(n):
  i=next((i for i in range(d,len(m))if m[i][j]),None)
  if i is None:continue
  m[d],m[i]=m[i],m[d];m[d]=list(scale(m[d][j],m[d]))
  for k,g in enumerate(m):
   if k!=d and g[j]:m[k]=[(x-z*g[j])%3 for x,z in zip(g,m[d])]
  piv.append(j);d+=1
 outputs=[]
 for j in range(n):
  if j in piv:continue
  v=[int(k==j)for k in range(n)]
  for k,p in enumerate(piv):v[p]=(-m[k][j])%3
  assert all(dot(u,v)==0 for u in mat)
  outputs.append(v)
 assert rank(mat)+len(outputs)==n and rank(outputs)==len(outputs)
 return outputs
def run(t):
 key,H,I,J,a,b,R,extra,section,w=action(t,True)
 basis=null([[mono(h,v)for v in Q]for h in w]);assert len(basis)==2
 print('GROUP',t,*key,'A',sms(a),'B',sms(b),'BASIS',*map(sms,basis),'R',*map(sms,R))
 points={P[i]for i in J};normals=set();minima=[]
 p0s=[]
 for label,(u,v)in zip('ab',[(1,0),(0,1)]):
  p0=next(p for p in product(range(3),repeat=6)if dot(p,a)==u and dot(p,b)==v and all(not dot(p,x)for x in section.values()))
  p0s.append(p0)
  rows=[]
  for s in Y:
   p=addr(p0,matmul(transpose(R),s))
   if norm(p)not in points:continue
   assert norm(p)not in normals and (dot(p,a),dot(p,b))==(u,v)
   normals.add(norm(p));rows.append((s,p))
  assert len(rows)==36
  print('SIDE',label,sms(p0),'FREQUENCY:NORMAL',*(sms(s)+':'+sms(p)for s,p in rows))
  linear=[[dot(s,l)for s,p in rows]for l in Y]
  minimum=[]
  for pair in product(range(3),repeat=2):
   q=[dot(c,pair)for c in transpose(basis)]
   ev=lambda s:sum(v*mono(s,m)for v,m in zip(q,Q))%3
   assert all(not ev(h)for h in w)
   qrow=[ev(s)for s,p in rows]
   options=[]
   for l,values in zip(Y,linear):
    cnt=counts([(i+j)%3 for i,j in zip(qrow,values)])
    options.extend((cnt[(1-c)%3],l,c)for c in range(3))
   assert len(options)==243
   if not any(q):
    n,l,c=min(z for z in options if any(z[1]))
    assert n==7
    assert [(v0,g)for v0,r,g in options if not any(r)]==[(0,0),(36,1),(0,2)]
    print('LINEAR-MIN',n,sms(l),c)
   best,l,c=min(options);minimum.append(best)
   hits=[sms(p)for s,p in rows if (ev(s)+dot(l,s)+c)%3==1]
   assert len(hits)==best
   hist=sorted(Counter(x for x,l,c in options).items())
   print('Q',sms(pair),sms(q),'MIN',best,'L',sms(l),'C',c,'HITS',*hits,'HIST',*hist)
  minima.append(minimum)
 assert normals==points and rank(R+p0s)==6
 both=[x+y for x,y in zip(*minima)]
 assert min(both[1:])==(6 if t in (7,8)else 8)
 print('BOTH',t,*both,'NONZERO-MIN',min(both[1:]))
if __name__=='__main__':
 n=sorted(set(tuple(sorted(v))for v in product(range(2,29,3),repeat=3)if sum(v)==72))
 assert n==[(20,26,26),(23,23,26)]
 print('PROFILE',n)
 print('Q-MONOMIALS',*map(sms,Q))
 for t in reps:run(t)
 print('DONE',len(reps),'ORIENTATIONS',2*len(reps),'ROWS',len(reps)*2*9*243)
