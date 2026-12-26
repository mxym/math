from itertools import combinations_with_replacement
J=[i for i in range(-10,11)if abs(i)!=9];seen={}
for row in combinations_with_replacement(J,3):
 a,b,c=row
 if a+b+c!=-19 or max(abs(18+v+w) for v,w in [(a,b),(b,c),(a,c)])>8:continue
 p=[18+a+b,18+a+c,18+b+c]
 assert all(16-p[i]-p[j]+t==-1 for i,j,t in [(0,1,a),(0,2,b),(1,2,c)])
 seen[row]=tuple(sorted(34-2*h for h in p))
assert seen=={(-8,-8,-3):(20,20,30),(-8,-7,-4):(20,22,28),(-8,-6,-5):(20,24,26),(-7,-7,-5):(22,22,26),(-7,-6,-6):(22,24,24)}
for costs in seen.values():
 assert sum(costs)==70 and min(costs)>=20
print('PASS all signed triples, five norm rows, all fifteen dot-minus-one relations')
for st,expected in [(36,[(8,10)]),(38,[]),(40,[(10,10)])]:
 pairs=[(i,j)for i,j in combinations_with_replacement(J,2)if 2*(i+j)==st]
 assert pairs==expected
print('PASS endpoint spectra for combined costs 36, 38, 40')
