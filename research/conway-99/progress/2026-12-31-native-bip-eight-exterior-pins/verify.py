from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations as C,combinations_with_replacement as CR
from hashlib import sha256
import sys
if not __debug__:raise SystemExit('required: assertions enabled')
src=Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).resolve().parents[1]/'2026-12-31-native-bip-eight-six-seventeen'/'core.py'
assert sha256(src.read_bytes()).hexdigest()=='f1a525d1976946ad6a6d2061c8a092ff9f8224cbc23534a663b282bd8a6b2b17'
ns={'__name__':'core'}
exec(compile(src.read_text(),str(src),'exec'),ns)
def scalar(Q,v):
 # simultaneous Schur elimination of G, v over Q; the norm available for X is 22
 m=[list(map(F,r))+[F(z)] for r,z in zip(Q,v)]+[list(map(F,v))+[F(22)]]
 for i in range(len(m)-1):
  a=m[i][i]
  assert a>=0
  if not a:
   assert all(not z for z in m[i][i:-1])
   if m[i][-1]:return False
   continue
  for j in range(i+1,len(m)):
   if not m[j][i]:continue
   f=m[j][i]/a
   for k in range(i+1,len(m)):m[j][k]-=f*m[i][k]
 return m[-1][-1]>=0
def phi(x):return [j for j in range(23) if x>>j&1]
def products(c):
 A=c[3];z=2
 Q=[[136,-80],[-80,136]]
 Q[0]+=([28]*3+[-8]*20);Q[1]+=([-8]*3+[28]*3+[-8]*17)
 Q+=[[Q[0][i+2],Q[1][i+2]]+[27*(i==j)+1-9*(r>>j&1) for j in range(23)] for i,r in enumerate(A)]
 return Q
def allowed(c):
 A=c[3];Q=products(c);ct=[0,0,0,0];both=[]
 for sg in range(2):
  L=7<<(3*sg);R=L^63
  for u in range(64):
   l=(u&L).bit_count();r=(u&R).bit_count()
   if l>1 or r==0 or (l,r)==(0,1):continue # singly pinned on the required side, no further test needed
   if any(A[i]&u for i in phi(u)):continue
   B=[i for i in range(6,23) if not A[i]&u]
   for E in C(B,4+l+r):
    w=u|sum(1<<i for i in E)
    if any(A[i]&w for i in E) or any((a&w).bit_count()>4 for a in A):continue
    if l==1 and any((A[i]&w).bit_count()!=4 for i in phi(R&~u)):continue
    ct[r==1]+=1
    v=([-20,16] if sg==0 else [16,-20])+[9*(w>>i&1)-2 for i in range(23)]
    if not scalar(Q,v):continue
    ct[2+(r==1)]+=1;assert (l,r)==(1,1)
    both.append((sg,w))
 return ct,both
def main():
 t=[0]*4;alive=0;tot=0;summary=[]
 for i,c in enumerate(ns['allcharts']()):
  if i not in [0,4,5,6,7,8,9,10]:continue
  cnt,p=allowed(c);t=[s+h for s,h in zip(t,cnt)];alive+=len(p);tot+=1;summary.append(len(p))
  assert len(p)<=2 and len({sg for sg,w in p})<=1
  for v in CR(p,3):
   # if three exterior labels had these core masks, each of the three
   # actual two-set intersections is 1 or 8, giving the following bound:
   b=sum(8-(w&z).bit_count() for (_,w),(_,z) in C(v,2))
   assert b<=8<3*14-30
 print('cores',tot,'integer/full Gram [multi, both;pass multi,both]',t,'both incidence patterns',summary)
 assert tot==8 and t[0]==4 and t[2]==0 and alive==9 and summary==[0,2,2,0,0,2,1,2]
 print('PASS: exactly one required pin for every exterior label; at most two doubly pinned labels in the whole family.')
if __name__=='__main__':main()
