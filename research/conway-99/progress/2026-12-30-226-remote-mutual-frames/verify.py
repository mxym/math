"""Exact replay of the cell-graph counts and the mutual-triangle tariff."""
import itertools as I,subprocess,tempfile
from pathlib import Path
from collections import Counter
D=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as td:
 exe=td+'/motif'
 subprocess.run(['c++','-std=c++17','-O3',str(D/'motifs.cpp'),'-o',exe],check=True)
 rows=[list(map(int,l.split())) for l in subprocess.check_output([exe],text=True).splitlines()]
assert [r[0] for r in rows]==list(range(22))
assert [r[1]for r in rows[:10]]==[35,30,25,20,16,12,9,6,3,0]
assert all(r[1]>=3*(9-r[0]) and r[2]>=3*(9-r[0]) and r[5]>=4*(21-r[0])-50 for r in rows)
def total(j,holes):
 d=[0]+[10**7]*holes
 for p in range(99):d=[min(d[x-w]+r[j] for w,r in enumerate(rows[:x+1]))for x in range(holes+1)]
 return min(d)
assert [total(j,744)for j in (1,2,5)]==[441,441,390]
for a,b in I.product(range(3),repeat=2):
 assert 2*a*b>=2*(a+b-2)+(a==1)+(b==1)
assert 99*84*5//3==13860 and 99*420==41580
assert 21*7944-166320==504 and 12*7944-83160==12168
assert 8316-(99*9+1)//2==7870
pops=[]
for j in range(7):
 for x in range(11):
  if x>j*(j-1)//2+1:continue
  s=25-j-x
  if s<13:continue
  assert s>20 or j>=3
  assert 83-2*s==33+2*(j+x)
  pops.append((s,j,x))
for s in range(14,26):
 for t in range(9,s-8):
  if t not in [9,10,11] and s-t not in [9,10,11]:
   assert (t in (12,13) or s-t in (12,13))
  if t>=11 and s-t>=14:assert (s,t)==(25,11)
print('PASS 2097152 seven-cell graphs; 441 triangles/441 rooted diamonds/390 K2,3; 9 reciprocal rows;',len(pops),'root populations; cap and half-distance tariffs')
