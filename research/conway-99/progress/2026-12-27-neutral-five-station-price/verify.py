"""Zhang, Yongxian. Check all labeled stars realizing the local bound."""
from itertools import combinations
from collections import Counter

tips=set(range(14))
zeros={0,2}  # two distinct common neighbors cannot be partners
tab=Counter()
for pos in combinations(sorted(tips-zeros),4):
    P=set(pos); T=P|{14}
    edges={(2*i,2*i+1) for i in range(7)}
    edges.update((i,14) for i in tips)
    E=sum(x in T and y in T for x,y in edges)
    t=E-4
    uv=[0 if i in zeros else (1 if i in P else -1) for i in range(14)]+[1]
    assert sum(uv[:14])==-4
    y=[3*int(i in T)-sum((x==i and z in T) or (z==i and x in T)
                         for x,z in edges)-uv[i] for i in T]
    add=21*len(T)+2*len(T)**2-14*E-14*sum(uv[i] for i in T)
    floor=55+sum(k*(k+1) for k in y)-add
    assert floor==36+10*t
    tab[t]+=1
assert set(tab)=={0,1,2} and sum(tab.values())==495
for n in range(16,27,2):
    c_min=4*n-39
    assert all(4*n-c-5<36 for c in range(c_min,4*n-18,2))
    assert 4*n-(c_min-2)-5==36
print("495 signed stars; neutral floors 36,46,56; cutoffs 65/57: PASS")
