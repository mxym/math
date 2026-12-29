from itertools import product,combinations
rows=[]
for t in range(7,13):
 s=18+t;n=82-2*s
 assert 2*t+23-28<21 and 69-2*s<21
 if t==8:k='absent016'
 elif n==24:k='empty224'
 elif s>=28:k='unique'
 elif s==27:k='two_or_no228'
 elif s==25:k='two_Fano'
 else:assert False
 rows.append((t,s,n,k))
assert rows==[(7,25,32,'two_Fano'),(8,26,30,'absent016'),(9,27,28,'two_or_no228'),(10,28,26,'unique'),(11,29,24,'empty224'),(12,30,22,'unique')]
assert 28+23-2*(14+4)<21 and 28+23+2*(-14+4)<33
assert 6*5//2-3==12<15 and 23-8==15
assert (18-18-18)//2==-9
C=set(product((-1,1),repeat=2))
for orientation in ((1,1),(1,-1),(-1,1),(-1,-1)):
 V={(i*orientation[0],j*orientation[1]) for i,j in C}
 assert V==C
 parallel=[frozenset((x,y))for x,y in combinations(V,2) if x[1]==y[1]]
 assert len(parallel)==2 and len(list(combinations(parallel,2)))==1
print('PASS',rows,'; all four orientations each give one unordered pair of parallel uses')
