"""Integer replay of all marked 018 support types and physical P4 footprints."""
from pathlib import Path
import json,itertools as I,collections as C,sys,subprocess,tempfile
here=Path(__file__).resolve().parent
if '--catalogue' in sys.argv:
 with tempfile.TemporaryDirectory() as t:
  subprocess.run(['node',str(here/'cat18.cjs')],cwd=t,check=True)
  assert (Path(t)/'core18.json').read_bytes()==(here/'core18.json').read_bytes()
S=json.loads((here/'core18.json').read_text())
assert len(S)==26 and len(set(map(tuple,S)))==26
ans=[C.Counter() for _ in range(4)]
for A in S:
 B=[sum((r>>j&1)<<i for i,r in enumerate(A)) for j in range(9)]
 assert all(m.bit_count()==4 for m in A+B)
 assert all((r&s).bit_count()<=2 for V in [A,B]for r,s in I.combinations(V,2))
 for t in [1,2,3]:
  for P in I.combinations(range(9),t):
   q=[j for j in range(9) if all((A[i]>>j&1)==0 for i in P)]
   for Q in I.combinations(q,t):
    num=sum((A[i]&r).bit_count() for i in P for j in Q for r in A if r>>j&1)
    ans[t][num]+=1
for t,(n,lo,hi) in enumerate([(1170,4,8),(1905,19,25),(18,48,48)],1):
 assert (sum(ans[t].values()),min(ans[t]),max(ans[t]))==(n,lo,hi)
 print('C-shore size',t,sorted(ans[t].items()))
assert [0,4,19,48]==[3*(t-1)+4*(3*t-2)+11*(t==0)+14*(t==3) for t in range(4)]
assert 3*1182+4*5546==25730 and 154*9+231*16==5082 and 25730-5*5082==320
A=[[int(abs(i-j)==1) for i in range(4)]for j in range(4)]
def min2(n,s):
 if n==0:return 0 if s==0 else 10**12
 q,r=divmod(s,n);return (n-r)*q*q+r*(q+1)**2
def masses(d,m):
 for x in range(m*d[5]+1):
  for y in range(m*d[10]+1):
   z=[(1,3*m-x),(4,2*m-x),(5,x),(2,2*m-y),(8,3*m-y),(10,y),(0,y-x)]
   yield 4*m*m+sum(min2(d[k],s)for k,s in z),x,y
for a,b in I.product(range(2),repeat=2):
 d={11:a,13:b}
 for i,j in I.combinations(range(4),2):
  k=1<<i|1<<j
  d[k]=2-A[i][j]-sum(A[i][z]*A[j][z]for z in range(4))-sum(d[t]for t in (11,13)if t&k==k)
 for i in range(4):d[1<<i]=14-sum(A[i])-sum(n for k,n in d.items()if k&(1<<i))
 d[0]=95-sum(d.values())
 assert min(d.values())>=0
 l6=list(masses(d,6)); l7=list(masses(d,7))
 assert min(l6)[0]==(234 if (a,b)==(0,0)else 240)
 assert min(l7)[0] in [316,322,324]
 if (a,b)==(0,0):
  assert [z for z in l6 if z[0]<=234]==[(234,3,3)]
  assert all(d[k]==9 for k in [1,2,4,8])and d[5]==d[10]==1
  assert max(2*(3-e)+(2-e)+3*e for e in (0,1))==8
  assert 6*4+2*8<18+7+4*4
 print('triple masks',a,b,'masses6/7',min(l6)[0],min(l7)[0])
assert 7*(14+4*7)+3*6<316
# For m>=8 the real projection dominates the baseline with 2(m-5) high pairs.
# 26m^2-286m+660>0 at 8 and increases thereafter.
assert 26*64-286*8+660>0 and 2*26*8-286>0
sg=(1,-1,1,-1)
ds=[3*sg[i]-sum(A[i][j]*sg[j] for j in range(4)) for i in range(4)]
assert ds==[4,-5,5,-4] and 7*sum(a*b for a,b in zip(sg,ds))==126
assert 7*sum(a*a for a in sg)==28 and 170-2*5*28+126==16
assert 5*18+2*(9*4+3)-2*5*28+126==14 and 18+4*4-28==6 and 18+14-2*6==20
assert 25730-4*5082==5402
print('PASS: 5082 paths, >=25730 incidences, five force a +7 pair, >=5402 (path, acute-7 pair) flags.')
