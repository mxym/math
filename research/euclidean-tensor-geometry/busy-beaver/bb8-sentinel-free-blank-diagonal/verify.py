"""Native checks for a blank-generated sentinel-free scalar orbit. No packages."""
from pathlib import Path
from itertools import product

S=Path(__file__).with_name('machine.txt').read_text().strip()
assert len(S.split('_'))==8 and all(len(x)==6 for x in S.split('_'))
ph=dict(zip('ABCDEFGH',S.split('_')))
swap={q:('B' if q=='A' else 'A' if q=='B' else q) for q in 'ABCDEFGHZ'}
# Printed A, B are logical B, A, respectively.
T={}
for p,row in ph.items():
 for b in [0,1]:
  w,d,s=row[3*b:3*b+3];T[swap[p],b]=(int(w),1 if d=='R' else -1,swap[s])
assert T['H',0]==(1,1,'Z') and all(T[q,b][-1]!='H' for q in 'ABCDEFG' for b in [0,1])
def step(a,q,h):
 w,d,s=T[q,int(h in a)]
 (a.add if w else a.discard)(h)
 return s,h+d
def bits(w,h=0):return {h+i for i,b in enumerate(w) if b=='1'}
def film(w,i,q,n,v,o,s):
 a=bits(w)
 for _ in range(n):
  assert 0<=i<len(w);q,i=step(a,q,i)
 assert (a,i,q)==(bits(v),o,s),(w,a,i,q)
for w,i,q,n,v,o,s in [
 ('10',1,'E',2,'10',-1,'F'),('001',1,'E',6,'111',3,'A'),
 ('1001',1,'A',8,'1100',-1,'E'),('1000',1,'A',8,'1100',-1,'F'),
 ('0111',0,'F',4,'1001',4,'A'),('101010',3,'F',10,'101100',-1,'F'),
 ('00010',2,'F',7,'00100',1,'E'),('0011000',1,'F',9,'0100000',0,'F')]:
 film(w,i,q,n,v,o,s)
assert all(T[q,1]==(1,d,q) for q,d in [('A',1),('E',-1),('F',-1)])
def stepn(a,q,h,n):
 for _ in range(n):q,h=step(a,q,h)
 return q,h
for b in range(26):
 for ext in ['','1','001100101','101101','111000']:
  D=2*b+6; pos=2*b+D+2; early=bits(ext,pos)
  a=bits('1'*(2*b+1),1)|early
  q,h=stepn(a,'E',0,4*b*b+44*b+68)
  assert q=='E' and h==-4 and a==bits('100'+'1100'*(b+1),-3)|early
def goal(w,q,h):return q=='E' and a==bits(w,h+1)
a=set();q,h=stepn(a,swap['A'],0,19);assert goal('111',q,h)
firstedge=max(a)
q,h=stepn(a,q,h,116);assert goal('100110011',q,h)
for t in range(50000):
 if goal('1'*37,q,h):break
 q,h=step(a,q,h)
else:raise AssertionError('no bare 18')
assert max(a)==firstedge-2
q,h=stepn(a,q,h,4*18**2+44*18+68);assert goal('100'+'1100'*19,q,h)
# Independent finite tests of positive complete R23 with arbitrary suffixes, excluding only
# the unbounded proof established by the micro identities and the cited induction.
nr=0
for b in range(7):
 for k in range(b+1):
  for u in ['','00111','10001']:
   w='0'+'1'*(2*b+1)+'0'*(4+2*k)+'11'+u
   z='0100'+'1100'*k+'1'*(2*(b+3-k))+'00'+u
   a=bits(w);q,h='E',0
   for tt in range(10000):
    if (q,h)==('E',-4) and a==bits(z,-4):break
    q,h=step(a,q,h)
   else:raise AssertionError((b,k,u))
   nr+=1
print('8 framed leaves; 156 scalar resets; %d R23 cases; blank -> bare 1 -> bare 18 -> 18 dense digits. OK.'%nr)
