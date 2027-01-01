"""Small exact shape and inverse-tariff checks.  Zhang, Yongxian."""
from itertools import combinations
from fractions import Fraction as Q

def mat(E):
 return max((len(t) for h in range(len(E)+1) for t in combinations(E,h)
             if len(set(i for e in t for i in e))==2*h),default=0)
def shapes(n):
 P=list(combinations(range(n),2))
 for w in range(1<<len(P)):
  E=[p for i,p in enumerate(P) if w>>i&1]
  if any(sum(x in t and y in t for x,y in E)>2 for t in combinations(range(n),4)):continue
  if mat(E)>1:continue
  yield E
def comp(n,E):
 deg=[sum(i in e for e in E)for i in range(n)]
 return sum(d==0 for d in deg),sum(deg[i]==deg[j]==1 for i,j in E)
def check():
 assert 28+39-42==25<33 and 28+84+32-14*4-56==32<44
 assert 28+84+32-14*3-56==46 and (46-44)//2==1
 assert 21*7+2*7**2+4*36-4*(7*7+2*2*7)==81
 assert 39+36-2*(21+12)==9 and (21*4+32-42)+36-2*(28+16)==22
 assert (21*3+18-28)+36-2*(21+12)==23 and 23+23+2*(-14+2)==22
 assert 2*(2+1)-1>6-2
 A={0:[],1:[]};B={0:[],1:[]};ct=0
 for n in [4,5]:
  for E in shapes(n):
   m=mat(E);iso,eds=comp(n,E)
   if n==5:
    if len(E)==2:continue # 236 cannot have a separate edge and a P3
    A[m].append(Q(iso-1,1+eds))
   else:
    isolates={i for i in range(4)if all(i not in e for e in E)}
    for z in range(16):
     if z.bit_count()<2:continue
     lease=sum((1 if z>>i&1 else Q(1,2) for i in isolates),Q())
     B[m].append(lease/(1+eds));ct+=1
 assert [min(A[i])for i in (0,1)]==[4,1] and [min(B[i])for i in (0,1)]==[3,Q(1,2)]
 # Matching vs matching: the endpoints of any crossing exhibit a defective
 # source in BOTH directions; matching vs path: the two matching edges are
 # defective without regard to cross incidence.
 E=((0,1),(2,3));P=((0,1),(1,2))
 assert mat(P)==1 and mat(E)==2
 for cm in range(65536):
  if cm==0:continue
  badA=sum(any(cm&(1<<(4*i+j)) for i in e for j in range(4))for e in E)
  badB=sum(any(cm&(1<<(4*i+j)) for j in e for i in range(4))for e in E)
  assert badA+badB>=2
 assert 21*8-7*8==112 and 7*8==56 and 112+4*28-4*56==0
 assert 8*13==104 and 2*(8*7//2)-4==52
 print('PASS 5/4 anticomplement shapes; zero-cap signatures',ct,
       'tariffs 4,1,3,1/2; 65535 mixed-contact boards; 112 zero-norm identity')
if __name__=='__main__':check()
