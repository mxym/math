from itertools import combinations
words=[(1,)+tuple(1-2*((bits>>i)&1) for i in range(5)) for bits in range(32) if bits.bit_count()%2==0]
assert len(words)==16
bad=set()
for I in combinations(range(16),4):
    for pos in combinations(I,2):
        if all(sum((1 if i in pos else -1)*words[i][j] for i in I)==0 for j in range(6)):
            bad.add(I);break
assert len(bad)==60
counts=[]
for n in range(4,9):
    counts.append(sum(not any(x in bad for x in combinations(I,4)) for I in combinations(range(16),n)))
print(len(bad), counts)
assert counts[-1]==0
