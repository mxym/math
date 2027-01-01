from itertools import combinations
from collections import Counter
BIT=int.bit_count
def loc(mask):return [i for i in range(mask.bit_length())if mask>>i&1]
U=(1<<18)-1;P=511;N=U^P
def board(A,h,c):
 f,g=c[:8],c[8:];B=list(A)+list(f)
 for x,m in enumerate(f,18):
  for v in loc(m):B[v]|=1<<x
 for i,z in enumerate(g,18):
  B[i]|=z<<22
  for j in loc(z):B[j+22]|=1<<i
 return B
def extend(B,v):return [m|(((v>>i)&1)<<len(B)) for i,m in enumerate(B)]+[v]
def signs(h):return (h&P)|(15<<18),(h&N)|(15<<22),(P^(h&P))|(15<<22),(N^(h&N))|(15<<18)
def flags(B,h,fs,pre=None):
 n=len(B);p,m,y,z=signs(h)
 need={0:99-n};s=0
 for i in range(n):
  need[1<<i]=14-BIT(B[i])
  for j in range(i):need[1<<i|1<<j]=2-((B[i]>>j)&1)-BIT(B[i]&B[j])
 if min(need.values())<0:return need,-1,[],{}
 hi=[i for i in range(n)if not(p|m)>>i&1 and BIT(B[i]&p)==2];hi=sum(1<<i for i in hi)
 tr=sum(not((y|z)>>i&1) and BIT(B[i]&y)==3 for i in range(n))
 if pre is None:pre=(f|(k<<18)for f in fs for k in range(256))
 else:pre=[v|(k<<(n-1))for v in pre for k in (0,1)]
 flags=[];trip=[]
 for v in pre:
  a=BIT(v&p);b=BIT(v&y)
  if a!=BIT(v&m) or a>2 or b!=BIT(v&z) or b>3 or (a==2 and (v&hi))or (b==3 and tr):continue
  if any(BIT(v&a)+(v>>j&1)>2 for j,a in enumerate(B)):continue
  st=loc(v)
  if any(not need[1<<i|1<<j]for i,j in combinations(st,2)):continue
  flags.append(v);trip.append(int(b==3))
 return need,1-tr,flags,dict(zip(flags,trip))
def price(B,h,fs,pr,pre=None):
 need,m3,vals,tr=flags(B,h,fs,pre);assert m3>=0
 val=0;ub=0
 for m,c in pr:
  if m==-1:assert c>=0;ub+=c*m3
  elif m.bit_count()==3:assert c>=0;ub+=c
  else:ub+=c*need[m]
 assert ub<0
 for v in vals:
  assert sum(c for m,c in pr if (m==-1 and tr[v])or(m>=0 and m&v==m))>=0
 return len(vals),len(pr),ub
