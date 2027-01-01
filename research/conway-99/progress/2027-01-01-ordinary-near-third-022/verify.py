from itertools import product
from collections import Counter
D=(-4,-2,-1,0,1,2,4)
mixed=(-4,-3,-2,-1,0,1,2,3,4)
assert [x for x in D if x-5 in mixed]==[1,2,4]
assert [(a,b)for a,b in product((0,1,2,4),repeat=2)if a+b==3]==[(1,2),(2,1)]
tab=[]
for a,b,i,j in product(mixed,mixed,(0,1,2,4),(0,1,2,4)):
 if a+b==5 and i+j==3 and a+i in D and b+j in D:tab.append((a,b,i,j))
assert tab==[(2,3,2,1),(3,2,1,2)]
Us=[]
for a,b,c,d in product((0,1,2,4),repeat=4):
 if a+b!=3 or c+d!=4 or max(a+c,b+d)>4:continue
 Us.append((a,b,c,d))
assert sorted(Us)==[(1,2,2,2),(2,1,2,2)]
assert all(sorted((a+b,c+d,a+c,b+d))==[3,3,4,4]for a,b,c,d in Us)
print('Mixed products 1,2,4; surviving heavy-contact table',tab,'and U7 rows',Us,'PASS')

