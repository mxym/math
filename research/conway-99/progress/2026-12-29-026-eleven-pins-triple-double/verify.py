from itertools import combinations_with_replacement,product
assert __debug__
assert 330-2*231+26*9-2*28==46 and 46-22-22==2
n=0
for t in product(range(3),repeat=6):
 if sum(x*(x-1)for x in t)>2:continue
 a=[sum(t[2*i:2*i+2])for i in range(3)]
 cap=[]
 for j in (1,2):
  e=t[:2]+t[2*j:2*j+2]; k=6 if 0 in e or max(e)<=1 else 8
  cap.append(k-5-max(a[0],a[j]))
 if min(cap)<0:continue
 n+=1;assert a[0]+sum(cap)<4
per=[s for s in combinations_with_replacement([8,10,11,12,13],3)if sum(s)<=29 and s.count(8)<2]
assert per==[(8,10,10),(8,10,11)]
print('PASS: all six-site height assignments; ',n,' pass the individual bounds, none passes the central budget. No-018 residual distance multisets:',per)
