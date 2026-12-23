# Exact certificate: no four-axis physical D4 with three doubles/axis and no 022.
# Standard-library Python only; all 17,745 original columns (a=0) checked.
from itertools import product,combinations,permutations
import json,zlib,base64
SMALL=json.loads(zlib.decompress(base64.b64decode('eJztVluuhCAM3QrxWxJAmJG7FeNKbmbvI8ErpQ9kkvm6wfRDKG2Ppwfwd7LTj9q8i7PSMUa3zGrTa3haNyvzbdP++ch5XSoBPDE43z203q2PnOZv6kpMh9otq6UeFAG9Gvrge4U6g6qSs7DZQo6ry4IpqKpSt3H3wJh8dHWqatYvdr6atdH4lZ9Y0gMZQ4ph9YkpK+k49tgYnwoJvFGSqg/AtHZzx7PDrCvlMB23/BEwfEcwTbpBgS5cHbljAK6Q8rSyw9Jllm48ditS6PoEkD1YVngMra0jXiJCt3oOsSu2QxykGQKrlWQBGUyEUFXYHUI9WWQEEO0X20S+QXVToYecGy0yMUgBNFE+2GyCLgqe60aS8eP80obH6wRuTo5PwafBgpvPKIoeuAh5RhXM8cjCJFiOP4f+O6K3REfaViohHIeAZYWL8kblyq0il9NH432f1eTSf5j1qSUmg9v6OzBs2LBhw4b1m/7smv9vtu+vNwzK2b8=')))
SYM=dict([(('A2', 0, 0), -773096), (('A2', 0, 1), -1519130), (('A2', 0, 3), -971564), (('A2', 0, 7), 1196412), (('A2', 0, 16), 675115), (('A2', 0, 17), 2585915), (('A2', 1, 1), 2158273), (('A2', 1, 2), 863992), (('A2', 1, 3), 107572), (('A2', 1, 7), -1079137), (('A2', 1, 16), -215145), (('A2', 1, 17), 1230551), (('A2', 1, 23), -1991784), (('A2', 3, 3), -1163926), (('A2', 3, 5), 1079137), (('A2', 3, 7), -107572), (('A2', 3, 16), -647141), (('A2', 3, 17), 2150736), (('A2', 3, 20), -1403560), (('A2', 3, 21), 619390), (('A2', 7, 11), 1294282), (('A2', 7, 16), -322717), (('A2', 7, 17), 2314501), (('A2', 7, 18), 107572), (('A2', 7, 19), -1122979), (('A2', 16, 16), 3414707), (('A2', 16, 17), 2085299), (('A2', 16, 19), -488189), (('A2', 17, 17), -2302150), (('A2', 17, 19), 976378), (('Ez', 0), 943941), (('Ez', 1), 1659021), (('Ez', 3), -1163926), (('Ez', 7), 499252), (('Ez', 16), 1619467), (('Ez', 17), 1578389), (('Nz',), 10), (('e', 0, 7), -5247645), (('e', 1, 6), -1282629), (('e', 1, 14), 6148782), (('e', 1, 17), 7111478), (('e', 3, 13), -337100), (('e', 3, 20), 5744596), (('e', 7, 17), -3916222), (('f', 1), 2877698), (('n', 0), 10), (('n', 1), -41185328), (('n', 3), 10), (('n', 7), -253501), (('n', 15), 10), (('n', 16), 10), (('n', 17), 10)])
def verify(a):
 V=list(product([-1,1],repeat=4))+[tuple(g*(i==j) for i in range(4)) for j in range(4) for g in (-2,2)]
 sizes=[[2+a,2-a,1+a,2-a,a][s.count(1)] for s in V[:16]]+[1,2]*4
 pairs=list(combinations(range(4),2));roots=[(i,j,h) for i,j in pairs for h in (1,-1)]
 R=[[ (v[i]+h*v[j])//2 for i,j,h in roots] for v in V]+[[0]*12]
 F=[]
 for i,j,k in combinations(range(4),3):
  for e,h in product([1,-1],repeat=2):F.append([roots.index((i,j,-e)),roots.index((j,k,-e*h)),roots.index((i,k,-h))])
 rows={}
 def addrow(k,b,up=False):rows[k]=(b,up)
 if a==0:
  addrow(('Nz',),63)
  for i in range(24):addrow(('Ez',i),0)
 for i in range(24):
  addrow(('n',i),sizes[i])
  for j in range(i,24):
   if i!=j:addrow(('e',i,j),0)
   addrow(('A2',i,j),12*sizes[i]*(i==j)+2*sizes[i]*sizes[j],a!=0)
 for i in range(12):addrow(('h',i),1,True)
 for i in range(16):addrow(('f',i),1,True)
 if a:
  ex,neg,prices=SMALL[str(a)]
  assert len(prices)==len(rows)
  price=dict(zip(rows,prices))
 else:
  ex,neg=17745,-9999090
  perm=[]
  for pp in permutations(range(4)):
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
   val=price['n',i]+((14-sum(c))*price['Ez',i] if a==0 else 0)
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
     for k,m in enumerate(ks):c[16+2*k+(s[k]==-1)]=m;c[opp^(8>>k)]=m+t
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
 if a==0:
  from collections import defaultdict
  support=[range(n+1) for n in sizes[:16]];right=defaultdict(list)
  def sums(z,offset):return tuple(sum(x*V[offset+j][k] for j,x in enumerate(z)) for k in range(4))
  for yy in product(*support[8:]):right[sums(yy,8)].append(yy)
  dsets=defaultdict(list)
  for d in product((0,1),repeat=8):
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
 print('fourfold overlap',a,'original columns',count,'minimum price',least,'<rhs',neg,flush=True)
for a in (1,2,0):verify(a)
print('PASS: no d=3 physical D4 without a true 022.')

