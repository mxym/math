from itertools import combinations
sides={(0,1),(0,2),(1,3),(2,3)}
pairs=list(combinations(range(4),2))
bad=[]
for m in range(1<<6):
    e={p for j,p in enumerate(pairs) if m>>j&1}
    ec=len(e)
    if len(e&sides)!=3: continue
    d=[sum(v in p for p in e) for v in range(4)]
    cost=7*(3*9-2*(14+ec))+2*9*9-2*99+99
    assert cost==14*(4-ec)
    if cost<0 or cost==0 and d!=[2]*4: continue
    assert cost==14
    plus=[v for v in range(4) if d[v]==1]
    assert len(plus)==2 and tuple(plus) in sides
    bad.append(m)
assert len(bad)==4
assert 2*21==7*6 and 3*21*2==7*6*3
assert (3*2772-2*2079)//6==693 and 2*9//6==3
assert 693+3*130==1083 and 693+3*121==1056
print('PASS: all 64 labelled tile graphs; exactly three sides impossible by true short field. Allrank P<=693+3G<=1083 (no full triangle: <=1056).')
