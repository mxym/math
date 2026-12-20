"""All ordinary d=2 plus d=1 component pairs (the components are distinguished by d)."""
from itertools import product
from collections import Counter
import sys
sys.path.insert(0,sys.argv[1])
from det import build,read,split
R=read();H=next(r for r in R if r[6]=='3')
def sign(z):return 1 if z=='+'else -1
ds={r[:4]:sign(split(build(H[8:],r[8:]))[2])for r in R if r[6]in('1','2')}
cs=Counter()
for a,b in product([r for r in R if r[6]=='2'],[r for r in R if r[6]=='1']):
 rk,d,z=split(build(a[8:],b[8:]));s=ds[a[:4]]*ds[b[:4]]
 assert rk==32 and sign(z)==s;cs[z]+=1
print('d=2 plus d=1, ordinary component pairs:',dict(cs))
assert cs=={'+':758,'-':446}
