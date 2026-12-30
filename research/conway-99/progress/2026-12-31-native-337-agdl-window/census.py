from itertools import combinations
from collections import Counter,defaultdict
L='acdgkluvw'
def hits(s,g):return bool(set(s)&set(g))
def reason(s,b):
 if 'd'in s and'u'not in s:return '016 entails 127'
 if not hits(s,'klw'):return '020/024/230 disjunction'
 if not b and s=='kuv':return 'kuv native frame'
 if not b and s in ('agl','gkv','gku'):return 'three five-support prices'
 if not hits(s,'aculw'):return '020/125/127/226/230 disjunction'
 if not b and not hits(s,'aclw'):return 'no four -> positive 337'
 return 'unexcluded'
tot=Counter();remaining={};rejected=defaultdict(list)
for b in (0,1):
 raw=[];stay=[]
 for mask in range(512):
  s=''.join(x for i,x in enumerate(L)if mask>>i&1)
  if len(s)+2+b!=5 or not(hits(s,'ak')and hits(s,'gluw')):continue
  if not b and not hits(s,'klw'):continue
  raw.append(s);r=reason(s,b);tot[b,r]+=1
  if r=='unexcluded':stay.append(s)
  else:rejected[b,r].append(s)
 assert len(raw)==(8 if b else 33);remaining[b]=sorted(stay)
expected={0:'acl acw agk agw akl aku akw alu alv alw auw avw cgk ckl cku ckw gkl gkw klu klv klw kuw kvw'.split(),1:'al aw kl ku kw'.split()}
assert remaining==expected
for k,v in sorted(rejected.items()):print(k,' '.join(sorted(v)))
print('PASS B0/B+ baseline 33+8, excluded 10+3, remaining',len(remaining[0]),len(remaining[1]),remaining)

