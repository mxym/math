from itertools import product,combinations
P=['f1','f2','m','v','w']; ordinary=set(P[2:])
for e,w_H,Hadj in product(range(3),(1,2),range(2)):
 assert (12+8+8)-(8-e)==20+e
 remaining_pair_slots=2*len(list(combinations(ordinary,2)))-(4-e)
 assert 20+e-remaining_pair_slots==18
 positives_Z1=2*33-(2*28+w_H)
 d1_budget=sum(t-2 for t in (4,3,3))+Hadj
 assert positives_Z1>=8>5>=d1_budget
print('PASS: all 18 positive zero sites forced covered; at least eight positive height-one sites but at most five incidences.')
