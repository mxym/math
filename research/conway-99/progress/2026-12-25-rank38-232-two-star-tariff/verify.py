"""Exact standard-library upper matching prices; Python 3.10+."""
from collections import Counter
from itertools import product
from functools import lru_cache

T=(1,1,2,2)
def maximum(child):
 H,epsilon=child
 a=2+len(H)
 # (four-cycle incidence mask, fixed sign or type, multiplicity).
 # Type 3 = forbidden, 2 = may select. Fixed signs at the actual two singles.
 cats=[(1,-1,1),(2,1,1),(0,3,a)]
 for j in H:cats.append(((1<<j)|(1<<((j+1)%4)),3,1))
 if epsilon:cats.append((3,3,1))
 ks=[2-(v<2)-sum(v in (j,(j+1)%4) for j in H)-epsilon*(v<2) for v in range(4)]
 if min(ks)<0:return {},0,0
 cats.extend((1<<v,2,k) for v,k in enumerate(ks) if k)
 cats.append((0,2,4+epsilon))
 assert sum(n for _,_,n in cats)==14
 cols=[];color=[]
 for i,(mask,typ,n) in enumerate(cats):
  cols.extend([(mask,typ)]*n);color.extend([i]*n)
 elig=[i for i,(m,t) in enumerate(cols) if t==2]
 choices=[([0,1] if cols[i][0] in (2,8) else [-1,0]) if cols[i][0] else [-1,0,1] for i in elig]
 trac=[];bins={}
 cp=[(m&5).bit_count() for m,_ in cols];cn=[(m&10).bit_count() for m,_ in cols]
 budgets=[0]*8
 for arr in product(*choices):
  s=[0]*14;s[0],s[1]=-1,1
  for i,k in zip(elig,arr):s[i]=k
  n=sum(t!=0 for t in s)
  if n not in (6,8) or sum(s):continue
  key=tuple(sum(s[i]!=0 and cols[i][0]==(1<<j) for i in elig) for j in range(4))+(n//2,)
  if any(x>y for x,y in zip(key,T)):continue
  rem=(7 if n==6 else 2)-sum(max(cp[i],cn[i]) for i in range(14) if s[i]==0)
  if rem<0:continue
  bit=1<<len(trac);bins[key]=bins.get(key,0)|bit;budgets[rem]|=bit;trac.append(s)
 allbits=(1<<len(trac))-1
 good={};inc={}
 for i in range(14):
  for j in range(i+1,14):
   keep=incb=0
   for ix,s in enumerate(trac):
    if s[i]*s[j]>0:continue
    bit=1<<ix;keep|=bit
    if s[i]==0 and max(cp[i]+(s[j]>0),cn[i]+(s[j]<0))>max(cp[i],cn[i]):incb|=bit
    if s[j]==0 and max(cp[j]+(s[i]>0),cn[j]+(s[i]<0))>max(cp[j],cn[j]):incb|=bit
   good[i,j]=keep;inc[i,j]=incb
 # Prefix of allowed excess-height bitsets for an exact incidence count k.
 allowed=[0]*8;v=0
 for k in range(7,-1,-1):v|=budgets[k];allowed[k]=v
 masks=[m for m,t,n in cats]
 lab=[[i for i,c in enumerate(color) if c==k] for k in range(len(cats))]
 def mats(n,i,base):
  while i<len(n) and not n[i]:i+=1
  if i==len(n):yield base;return
  lo=i if not base or base[-1][0]!=i else base[-1][1]
  n[i]-=1
  for j in range(lo,len(n)):
   if not n[j] or masks[i]&masks[j]:continue
   n[j]-=1
   yield from mats(n,i,base+[(i,j)])
   n[j]+=1
  n[i]+=1
 best={k:0 for k in bins};num=0
 for ms in mats([len(x) for x in lab],0,[]):
  inds=[0]*len(lab);ok=allbits;exact=[allbits]
  for i,j in ms:
   x=lab[i][inds[i]];inds[i]+=1;y=lab[j][inds[j]];inds[j]+=1
   a,b=sorted((x,y));ok&=good[a,b];chg=inc[a,b]
   if not ok:break
   exact=[(bits&~chg)|((exact[k-1]&chg) if k else 0) for k,bits in enumerate(exact+[0])]
  if ok:
   byheight=0
   for k,bits in enumerate(exact):byheight|=bits&allowed[k]
   ok&=byheight
   for key,bits in bins.items():best[key]=max(best[key],(ok&bits).bit_count())
  num+=1
 return best,num,len(trac)
@lru_cache(None)
def local(H,e):return maximum((H,e))
def run():
 out={};all3={};opt=0
 for assignment in product(range(3),repeat=3):
  for e in [(0,0),(1,0),(0,1)]:
   H=[tuple(i+1 for i,z in enumerate(assignment) if z==a) for a in [0,1]]
   pp=[local(h,j) for h,j in zip(H,e)]
   if not all(row[1] for row in pp):continue
   x,y=pp[0][0],pp[1][0]
   total=small=0
   for z in product(*(range(t+1) for t in T)):
    zz=tuple(t-u for t,u in zip(T,z))
    x3,x4=[x.get(z+(h,),0) for h in (3,4)]
    y3,y4=[y.get(zz+(h,),0) for h in (3,4)]
    total+=min(x3+x4,y3+y4,x3+y3);small+=min(x3,y3)
   opt+=1; key=tuple(sorted((2+len(H[0]),2+len(H[1]))))
   out[key]=max(out.get(key,0),total);all3[key]=max(all3.get(key,0),small)
 expect={(2,2):156,(2,3):69,(2,4):17,(2,5):1,(3,3):26,(3,4):5}
 assert out==expect,out
 assert all3=={(2,2):90,(2,3):26,(2,4):4,(2,5):0,(3,3):14,(3,4):1}
 assert 3*311==933 and 5*933==4665
 print('PASS complete integer two-star tariff',out,'3+3',all3,'allocations',opt)
if __name__=='__main__':run()
