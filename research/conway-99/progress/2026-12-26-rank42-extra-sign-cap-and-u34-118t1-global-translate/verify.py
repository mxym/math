from itertools import product
seen=set()
for states in product((0,1,2),repeat=7):
 d=sum(states); t=states.count(2); oo=states.count(0)
 assert oo==7-d+t
 if oo<=1:seen.add((d-t,oo))
assert seen=={(6,1),(7,0)}
# Outer six unique and fixed: only s_i=1, s_x=-1, A_ip, A_px remain.
assert all(not (s_x==-xp and s_x==-1 and s_p==1+xp-ip
                and s_p in(-1,0,1) and (s_p!=1 or ip==0))
           for xp,ip in product((0,1),repeat=2) for s_x,s_p in product((-1,0,1),repeat=2))
assert [(d,a)for d in(5,8)for a in(0,1)if abs(d-7+a)<=1]==[(5,1),(8,0)]
print('PASS seven-pair identity, both extreme-p exceptions excluded; inner-5 adjacent, inner-8 nonadjacent')