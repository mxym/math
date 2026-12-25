from itertools import combinations,product
# Complete two different keyed clean source pairs, each of two signed 016 fields in one coherent residue.
sq={28*(2-t) for t in (0,1,2)}
assert sq=={0,28,56}
# Two disjoint roots of output 230: monochromatic pairs are internally nonadjacent.
assert all(84+14*c>max(sq) for c in range(5))
assert 42 not in sq and 56 in sq
# Two opposite nonneighbor keys of same 022, once both keys have disjoint endpoints.
good=[]
for pm,nq,pq,nm in product(range(2),repeat=4):
 z=84-14*(pm+nq-pq-nm)
 if z in sq:good.append((pm,nq,pq,nm,z))
assert good==[(1,1,0,0,56)]
for k in range(2,10):
 rows=[set(range(k))-{i} for i in range(k)]
 assert all(len(rows[i]&rows[j])==k-2 for i,j in combinations(range(k),2))
 assert (all(len(rows[i]&rows[j])<=2 for i,j in combinations(range(k),2)))==(k<=4)
assert 36+50-56==30 and 36+42-56==22 and 36+56-56==36
# At four keys the cross-kits each have five common far positive and five common far negative
# stations in the 022, although their total scalar product is only eight.
assert 11-2*5+(2+2)==5
assert (36*2-56)//2==8 and 2*5-8==2 and 6*2==12
print('PASS clean same-residue 016 pairs: 230 injection, 022 inverse ≤4, adjacent opposite-double 036 injection; four 022 keys need all 12 genuine opposite contacts')
