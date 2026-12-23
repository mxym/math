# Exact certificate: no four-axis physical D4 with two doubles/axis and no 022.
# Standard-library Python only; all 21,371 original columns (a=0) checked.
from itertools import product,combinations,permutations
import json,zlib,base64
SMALL=json.loads(zlib.decompress(base64.b64decode('eJztWutu6ygQfpXq/I4l5sbAvkrVJ1ntu+9gYxuMIW5atdVpopEaE5j55psLJOXfP+6Gf/55eUXxt5cpppfQ7eUVbi/uJ8mEGFzAMJwkgTxz70MNQFwPiCsVCjthWswV76+IKMZSlcFlT9yyKIzRdSGKuBP84plwUSVkoLE0xBE8lbMJIvniGRjD8gw+YMcyrF4Tao/jyXBA7GHPxj1E1fmtsnCUgyeOMNgYYckCqKoYAvQi47xLtAaH47iIIOdEMcQ+YxAKjmJPL4fAUqo9sliRpV56FB4JE9/SqSQxnnCnwMcAgYEOPU7EOWPMFnL03EYWKigSIUirgjli6adEje6UX/IIzghEIO/HWZBmE7BScoA9YJVjJBh4JcgTrSEAshiUmJV8Pwh5DnmnPutnAS4CqOmBvQLsg1Z+mjJNSXnTbPkXUebsQkIamGsCvPuCrPF6v+ilTB0bgJOwFh4ygk9+B91BW3ACJt0xgOgFk4ohhrvxFGJJHFEgwjaPkmaJTizZASH6MuDWSUOXGosZxQ0UsUfZtE8E5syiy/qSVd36CcKStlEClh49sGuBd7NDkWDjWpKPmpz1VPlSLcQQ/PaEpEkLauo4u25y+5O5E70u6litGW3uWDKKcm2EHOhesLbSs2myUEelZp1hOeltE0ZDhdk4oyXGotCaSrW3gW2MrvLNXlXykO061YrFC+uZe4GC5QiVqQGWMa4Kj5XqruZ6sLI1sWIv4uZRK2vBzi56TfmmsNgSbL3z2F+/umzZTO9PNlHAFIo1kGvoZsNe07ZKMcyHCNvjfQ6PeIDU/te6WPN+joh3kFqZM42SVlndydvb7cWOdJSOdJSKbjnSOU1HOgnONqS7pV7kD6XNoNeCptRwPVBvxQTWvoVDzr9YTUZrunaaSLPs7CT7HgeWM87NuuY37v4KOwJFWvp3cnFJikHjnK0Ybdq2xy2Tk6pixE5FhxHveK25KZ046pPRBM5tUNYh2+p8vcPhEpLsRiao9IKNzBTw1hudZ3UcIHcE5Cp1Nf4Mhme3S5VT6xfOPCzcZ+xneNfZbov5NDsPvD6cA1yhuAOSVjDuc0hCUDhM2KjzKdbhOJwtRVySqvCQl2zaLQ1xFPrKaDb0Vv75NjtKYmGuG75K7TpS1l7JdmV6qaL2g5LPatzb+e14Wl2xEJaFeDYDSDf2W2pPYE72BeI0s9sgn0Krzc8BaQPYhr2EXLQXjYFC3nCnsuRLuqYW2jTA9oCMU7AyXFbxuwp0pb9urseU6SbWOFRDwscVeiVpemavRBtwr5ohynX/sbE5K2AttY7Zx+QOwacQT+HWe3dNapnWH5GlT33kt6Jp7g+qC1BkOWzLJ1txO6dpafkLYZj31MtYrlfZfBzIh/8rVsaax2jbtehkO8eVq67jb1l9ZCQfNjkdNtN3uHToyUe214cT4ilfINb3q7P1r5Jvc/5Xs/6Up3yZQFNoV0b+Ajl2mHmLhpubt+jnDv2Up/ztMm2/oD7lt5Dyl7v3Y+XdtOf9GOYrN+lHj+X/M+nd+ZUb27BRqv+eliPtpx8R8qAAowFELG4uTChm/c6dnK4xEFYYDSgI5t/Yms+mdDOgukcjjkKI5wMEoYb5buQNgGa4QNtZMsTcwF+VbMgP1r8wDe4kwyUyCzZGpA05Lwns8NUMnxH4uXQ17HT4W+n69Jt1o7IdFOx5ed0vy1aGcRlFxNVxuSvpnxNKcnr9JH2sIqG64ncywhooYm2YuL7sUDweLKYrN90LcgM5Fm9Wc+rPAc27LNxhaMzZmK1BsD6C+AqwLuBr8C6mxiBBPtGvE2wCPuXDvXnskfPVvPXtFVNXbsJcGX/snhVbb0iu9f56l244Pv53t5WPVvPVF0j3epejVYzP3zqe8gNlouX13TieclcmWF7fjeNJwe9zpoT6ubA/S9tBT0/t+fjb23//Azcg2DI=')))
SYM=dict([(('A2', 0, 0), -1604138), (('A2', 0, 1), -5967838), (('A2', 0, 3), -2820791), (('A2', 0, 7), 1910678), (('A2', 0, 8), 1751076), (('A2', 0, 9), 1648518), (('A2', 0, 11), 1994346), (('A2', 0, 15), 12753535), (('A2', 0, 17), 14391670), (('A2', 0, 18), -2127577), (('A2', 0, 19), 1479266), (('A2', 1, 1), -1953731), (('A2', 1, 2), 567662), (('A2', 1, 3), -3417800), (('A2', 1, 7), 1915187), (('A2', 1, 8), -923105), (('A2', 1, 9), -6196420), (('A2', 1, 10), 5252698), (('A2', 1, 11), 543802), (('A2', 1, 15), 7146854), (('A2', 1, 17), 9186030), (('A2', 1, 18), -1832122), (('A2', 1, 19), 3112676), (('A2', 1, 23), -2291911), (('A2', 3, 3), 2415546), (('A2', 3, 5), -2694405), (('A2', 3, 7), -2244175), (('A2', 3, 8), 566585), (('A2', 3, 9), 2230133), (('A2', 3, 11), 6196420), (('A2', 3, 12), 8274663), (('A2', 3, 13), 248031), (('A2', 3, 15), 3897249), (('A2', 3, 17), 10501337), (('A2', 3, 18), 1587131), (('A2', 3, 20), -1985334), (('A2', 7, 9), 4787074), (('A2', 7, 15), -3661754), (('A2', 7, 17), 5450971), (('A2', 7, 18), 1464957), (('A2', 7, 19), -1521426), (('A2', 8, 8), 1389652), (('A2', 8, 9), -3109484), (('A2', 8, 11), -992082), (('A2', 8, 17), -1229343), (('A2', 8, 18), 1204716), (('A2', 8, 19), -1148247), (('A2', 9, 9), -4384735), (('A2', 9, 10), 959115), (('A2', 9, 11), -2082929), (('A2', 9, 17), -9146987), (('A2', 9, 18), -1021838), (('A2', 9, 19), 5732147), (('A2', 9, 22), 3437014), (('A2', 9, 23), -2299170), (('A2', 11, 11), 5114199), (('A2', 11, 13), -1655266), (('A2', 11, 15), -3173362), (('A2', 11, 17), -3591606), (('A2', 11, 18), 4281233), (('A2', 11, 19), -1989322), (('A2', 11, 20), -3252834), (('A2', 11, 21), 1972280), (('A2', 15, 15), -4843923), (('A2', 15, 17), -13922169), (('A2', 15, 18), 4955111), (('A2', 15, 19), -1581824), (('A2', 17, 17), -10307588), (('A2', 17, 18), 3084604), (('A2', 17, 19), 345151), (('A2', 18, 18), -1199942), (('A2', 18, 19), 832720), (('A2', 18, 21), 2418398), (('A2', 19, 19), 722474), (('A2', 19, 21), 2235442), (('Ez', 0), 3498037), (('Ez', 1), 1296932), (('Ez', 3), 2201105), (('Ez', 8), 1389652), (('Ez', 9), 6829344), (('Ez', 11), 1863536), (('Ez', 15), 5532412), (('Ez', 17), 9068531), (('Ez', 19), 3080228), (('Nz',), 2724983), (('e', 0, 11), -8674171), (('e', 0, 19), -2442697), (('e', 1, 10), -721603), (('e', 1, 14), -8460261), (('e', 3, 12), 5884448), (('e', 3, 13), -4348320), (('e', 3, 17), 621097), (('e', 3, 19), -43002), (('e', 7, 8), -1830048), (('e', 7, 9), 1150452), (('e', 7, 18), -272457), (('e', 8, 19), -1617747), (('e', 9, 22), -2498676), (('e', 11, 20), -2072787), (('e', 15, 18), -2983691), (('f', 12), 7680596), (('f', 13), 7680596), (('n', 0), 7), (('n', 1), -24791422), (('n', 3), 7), (('n', 7), 7), (('n', 8), 7), (('n', 9), -53746453), (('n', 11), 7), (('n', 15), 7), (('n', 16), 7), (('n', 17), 7), (('n', 18), 7), (('n', 19), 7)])
def verify(m,a):
 full=(m,a)==(1,2)
 V=list(product([-1,1],repeat=4))+[tuple(g*(i==j) for i in range(4)) for j in range(4) for g in (-2,2)]
 ds=[(0,2)]*m+[(1,1)]*(4-m);ns=[14-(y-x) for x,y in ds];pos={():28}
 for i in range(4):pos[i,]=ns[i]
 for i,j in combinations(range(4),2):pos[i,j]=(ns[i]+ns[j])//2-7
 for k in combinations(range(4),3):pos[k]=3 if m and 0 in k else 4
 pos[0,1,2,3]=a
 sizes=[sum((-1)**(len(C)-len(J))*c for C,c in pos.items() if set(J).issubset(C)) for s in V[:16] for J in [tuple(j for j,x in enumerate(s) if x==1)]]+[x for pair in ds for x in pair]
 if min(sizes)<0:return
 pairs=list(combinations(range(4),2));roots=[(i,j,h) for i,j in pairs for h in (1,-1)]
 R=[[ (v[i]+h*v[j])//2 for i,j,h in roots] for v in V]+[[0]*12]
 F=[]
 for i,j,k in combinations(range(4),3):
  for e,h in product([1,-1],repeat=2):F.append([roots.index((i,j,-e)),roots.index((j,k,-e*h)),roots.index((i,k,-h))])
 rows={}
 def addrow(k,b,up=False):rows[k]=(b,up)
 if full:
  addrow(('Nz',),63)
  for i in range(24):addrow(('Ez',i),0)
 for i in range(24):
  addrow(('n',i),sizes[i])
  for j in range(i,24):
   if i!=j:addrow(('e',i,j),0)
   addrow(('A2',i,j),12*sizes[i]*(i==j)+2*sizes[i]*sizes[j],not full)
 for i in range(12):addrow(('h',i),1,True)
 for i in range(16):addrow(('f',i),1,True)
 if not full:
  ex,neg,prices=SMALL["%s,%s"%(m,a)]
  assert len(prices)==len(rows)
  price=dict(zip(rows,prices))
 else:
  ex,neg=21371,-9999283
  perm=[]
  for pp in permutations(range(4)):
   if pp[0]!=0:continue
   vv=[V.index(tuple(x[pp[j]] for j in range(4))) for x in V]
   rr=[roots.index((*sorted((pp.index(i),pp.index(j))),h)) for i,j,h in roots]
   ff=[next(j for j,face in enumerate(F) if set(face)=={rr[k] for k in f}) for f in F];perm.append((vv,rr,ff))
  def mult(key):
   kind=key[0];orbit=[]
   for vv,rr,ff in perm:
    if kind=='Nz':orbit.append((key,1))
    elif kind in ('n','Ez'):orbit.append(((kind,vv[key[1]]),1))
    elif kind in ('h','f'):orbit.append(((kind,(rr if kind=='h' else ff)[key[1]]),1))
    else:
     i,j=vv[key[1]],vv[key[2]];orbit.append(((kind,min(i,j),max(i,j)),1 if kind!='e' or i<=j else -1))
   mk=min(k for k,u in orbit);sg={u for k,u in orbit if k==mk};return 0 if len(sg)!=1 else sg.pop()*SYM.get(mk,0)
  price={k:mult(k) for k in rows}
 assert all(not up or price[k]>=0 for k,(rhs,up) in rows.items())
 assert sum(rhs*price[k] for k,(rhs,up) in rows.items())==neg<0
 nonlocaldata=[0,None]
 P=[[i for i in range(24) if R[i][j]==1] for j in range(12)];M=[[i for i in range(24) if R[i][j]==-1] for j in range(12)]
 def check(i,c):
  if sum(c)>14:return
  pos=[sum(c[k] for k in j) for j in P];minus=[sum(c[k] for k in j) for j in M]
  for r,p,m in zip(R[i],pos,minus):
   if (r==0 and (p!=m or p>3)) or (r==1 and (p or m!=4)) or (r==-1 and (m or p!=4)):return
  known=[j for j in range(24) if c[j]]
  if i==24:val=price['Nz',]-sum(c[j]*price['Ez',j] for j in known)
  else:
   val=price['n',i]+((14-sum(c))*price['Ez',i] if full else 0)
   for j in known:
    if j!=i:val+=(1 if i<j else -1)*c[j]*price['e',min(i,j),max(i,j)]
    if i<=j:val+=c[j]*price['A2',i,j]
  for jj,j in enumerate(known):
   for k in known[jj:]:val+=c[j]*c[k]*price['A2',j,k]
  for l,(r,p) in enumerate(zip(R[i],pos)):
   if not r and p==3:val+=price['h',l]
  for j,face in enumerate(F):
   z=[l for l in face if R[i][l]==0]
   if len(z)==1 and pos[z[0]]==0:val+=price['f',j]
  assert val>=0,(a,i,c,val)
  nonlocaldata[0]+=1;nonlocaldata[1]=val if nonlocaldata[1] is None else min(val,nonlocaldata[1])
 for i,s in enumerate(V):
  if sizes[i]==0:continue
  if i<16:
   opp=15-i
   for ks in product(*[range(1+sizes[16+2*k+(s[k]==-1)]) for k in range(4)]):
    for t in range(-2,4):
     c=[0]*24
     for k,kk in enumerate(ks):c[16+2*k+(s[k]==-1)]=kk;c[opp^(8>>k)]=kk+t
     c[opp]=4-sum(ks)-2*t
     if all(0<=v<=s0 for v,s0 in zip(c,sizes)):check(i,c)
  else:
   k=(i-16)//2;buddy=i^1;dd=sizes[buddy];num=8-2*dd
   osi=[j for j,z in enumerate(V[:16]) if z[k]*s[k]<0]
   def fill(j,r,c):
    if j==len(osi):
     if r==0:check(i,c)
     return
    h=osi[j]
    for x in range(min(r,sizes[h])+1):c[h]=x;fill(j+1,r-x,c)
    c[h]=0
   c=[0]*24;c[buddy]=dd;fill(0,num,c)
 if full:
  from collections import defaultdict
  support=[range(n+1) for n in sizes[:16]];right=defaultdict(list)
  def sums(z,offset):return tuple(sum(x*V[offset+j][k] for j,x in enumerate(z)) for k in range(4))
  for yy in product(*support[8:]):right[sums(yy,8)].append(yy)
  dsets=defaultdict(list)
  for d in product(*[range(min(1,sizes[j])+1) for j in range(16,24)]):
   dsets[tuple(-2*(d[2*k+1]-d[2*k]) for k in range(4))].append(d)
  for xx in product(*support[:8]):
   aa=sums(xx,0)
   for target,ds in dsets.items():
    rem=tuple(v-z for v,z in zip(target,aa))
    for yy in right.get(rem,[]):
     occ=xx+yy
     if sum(occ)>14:continue
     # Safe speed check: the positive neighbors on the odd stations alone already contribute to height.
     if any(sum(occ[j] for j in ps if j<16)>3 for ps in P):continue
     for d in ds:
      if sum(occ)+sum(d)<=14:check(24,occ+d)
 count,least=nonlocaldata;assert count==ex
 print('mono and fourfold overlap',m,a,'original columns',count,'minimum price',least,'<rhs',neg,flush=True)
for m in (0,1):
 for a in range(5):verify(m,a)
print('PASS: no d=2 physical D4 without a true 022.')

