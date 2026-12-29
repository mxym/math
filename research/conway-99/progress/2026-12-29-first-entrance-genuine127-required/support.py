from itertools import product
from collections import Counter
ids='dlkgaucvw'; clauses=('ak','cu','lw','dgu','gku','glu','guw','kuw','acdg','acgl','adgw')
before=[];after=[]
for bits in product((0,1),repeat=9):
 p=frozenset(x for x,k in zip(ids,bits)if k)
 if not all(p.intersection(c)for c in clauses):continue
 if p<=set('lau') or p<=set('auvw') or not p.intersection('gacvw') or 'd'in p and 'u'not in p:continue
 if 'u'not in p and not set('akg')<=p:continue
 if not p.intersection('dkgwc') or not p.intersection('gwac'):continue
 if 'u'not in p and not set('lw')<=p:continue
 before.append(p)
 if 'u'in p:after.append(p)
assert len(before)==130 and set(before)-set(after)=={frozenset('lkgacw'),frozenset('lkgacvw')}
assert Counter(2+len(p)for p in after)=={6:12,7:37,8:44,9:26,10:8,11:1}
print('no127 -> contradiction: 130 - 2 =',len(after),'; six through eleven: 12 37 44 26 8 1')
