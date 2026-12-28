from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from itertools import product,combinations
from fractions import Fraction as F
from functools import cache
from kernels import C,ker,gh,ho,gain,augment,solve
import json
J=json.loads(Path(__file__).with_name('prices.json').read_text())
def slotproof():
 q=[set((i,b)for i,b in zip(inds,ss))for inds in combinations(range(7),4)for ss in product(range(2),repeat=4)]
 def typ(A,B):return len(set(i for i,b in A)&set(i for i,b in B)),len(A&B)
 types=sorted(set(typ(q[0],z) for z in q));assert len(q)==560 and len(types)==14
 rep=[next(z for z in q if typ(q[0],z)==t)for t in types]
 pair=[[ (typ(q[0],z),typ(y,z)) for z in q] for y in rep]
 for d in range(5):
  for s in range(min(3,4-d)+1):
   t={t:ker(d,s,*t)/ker(d,s,4,4)for t in types}
   scale=sum(t[typ(q[0],z)]**2 for z in q);assert scale>0
   assert all(sum(t[a]*t[b]for a,b in pairs)==scale*t[typ(q[0],y)] for y,pairs in zip(rep,pair))
 return len(types)
def finiteproof():
 zs=[z for z in product(range(7),repeat=6) if sum(i*i for i in z)%7==5];assert len(zs)==16856
 def rr(x):
  op=tuple((-a)%7 for a in x)
  return [7 if z==x else 8 if z==op else sum(a*b for a,b in zip(x,z))%7 for z in zs]
 rx=rr(zs[0]);cts=[]
 for t in range(9):
  ry=rr(zs[rx.index(t)]);M=[[0]*9 for i in range(9)]
  for a,b in zip(rx,ry):M[a][b]+=1
  assert M==list(map(list,zip(*M)));cts.append(M)
 assert [cts[7][i][i]for i in range(9)]==[2450,2352,2400,2450,2450,2400,2352,1,1]
 V=[]
 for h in J['ray']:
  a=[sum(h[i]*h[j]*M[i][j] for i,j in product(range(9),repeat=2))for M in cts];assert a[7]>0
  V.append([F(y,a[7])for y in a])
 return V
def run():
 print('signed slot idempotents',slotproof());V=finiteproof()
 G,v=augment();g=solve(G,v);assert g==F(41759,4950)
 assert v==[F(x,49)for x in(60,-276,160,-24)]
 cp=g*F(45,42)
 @cache
 def val(tag,k,u,r,t):
  x=26-r-F(14*u+7*k,8);a=tag[0]
  if isinstance(a,int):return ker(tag[0],tag[1],k,u)/ker(tag[0],tag[1],4,4)*gh(tag[2],x)
  if a=='h3real':return (ho(3,22,22,22-r)-cp)/(22**3-cp)
  if a=='full':
   d,s,h=tag[1:];ch=gain(h)
   return ker(d,s,k,u)/ker(d,s,4,4)*(ho(h,22,22,22-r)-ch)/(22**h-ch)
  if a=='fin':return V[tag[1]][t]
  if a=='finorient':return V[tag[1]][t]*val((*tag[2:],0),k,u,r,t)
  if a=='finproj':return V[tag[1]][t]*val(tag[2:],k,u,r,t)
  raise ValueError(tag)
 specs={'R17':1865,'R18':706,'R19':297,'717':1761,'718':674,'719':295}
 bs={'bill444small':((32,),1,1755),'bill444':((32,),2,1749),'bill444abs':((32,),3,1747),'bill446':((31,32),3,1715),'bill446abs':((31,32),20,1640)}
 for key,pr in J['mu'].items():
  cut=int(key[1:])if key in specs else 17
  paid,W,ceil=bs.get(key,((),0,None));rows=[]
  for k in range(1,5):
   for u in range(k+1):
    for r in range(cut+1,33-u):
     if abs(26-r-F(14*u+7*k,8))>F(31,2):continue
     a=(26-r)%7
     for t in ([a]+([7]if a==5 else [8]if a==2 else [])) if key[0]!='R' else [a]:
      rows.append((r,sum(z*val(tuple(tag),k,u,r,t) for tag,z in pr)))
  assert pr and all(type(z)==int and z>0 and val(tuple(t),4,4,0,7)==1 for t,z in pr)
  margin=-max(z for r,z in rows if r not in paid);assert margin>0
  K=1+F(sum(z for tag,z in pr),margin)
  if not paid:assert K.numerator//K.denominator==specs[key]
  else:
   assert K<ceil and max(1+F(z,margin)for r,z in rows if r in paid)<=W
  print(key,'pair relations',len(rows),'diagonal <',K.numerator//K.denominator+1,'paid cap',W)
 assert set(J['mu'])==set(specs)|set(bs)
 print('PASS')
if __name__=='__main__':run()
