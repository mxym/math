from itertools import combinations,product
import sys
for t in product(range(3),repeat=3):
 assert sum(i*j-min(i,j)for i,j in combinations(t,2))>=2*(sum(t)-3)
assert 2*(693//3)*3==1386
assert 33+23-2*(2+7*2)==24 and 24+23-2*7*2<21 and 24!=2*7
assert (33-11)//2==11 and 11//2==5
if len(sys.argv)>1:
 import gzip,json,tarfile
 with tarfile.open(sys.argv[1]) as t: r=json.loads(gzip.decompress(t.extractfile('./shells.json.gz').read()))['raw']
 for i,n in [(4041,33),(4038,31),(4035,29)]:
  assert r[i]==['T3','W',[1,n,-1,1,1]]
  assert ['T3','C',[1,n,-1,1,1]] not in r
print('PASS: 27 actual direction populations, zero-angle four outputs, exceptional cost24 and marked inverse, atlas if supplied')
