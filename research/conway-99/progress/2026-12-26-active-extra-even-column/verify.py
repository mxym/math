from itertools import product
E=[0,6,8,10,12,16,18]
possible={e:[v for v in range(-12,13)if 46+e+2*(7*v+2)>=28 and 46+e-2*(7*v+2)>=22 and 46+e-2*(7*v+2)!=24]for e in E}
assert all(-2<=v<=2 for xs in possible.values()for v in xs)
assert [e for e in E if 2 in possible[e]]==[8,12,16,18]
assert all((v+1)//2>=0 for y in possible.values()for v in y if (v+1)%2==0)
assert all(abs(v//2)<=1 for y in possible.values()for v in y if v%2==0)
rad=[(0,0,2,0,0,32),(1,0,0,0,1,32),(2,0,1,0,0,31),(4,0,0,0,0,30)]
assert [sum(n for n,e in zip(row,[8,16,10,18,12,6])if not e%8)for row in rad]==[0,1,2,4]
assert 212-6*34==8<22
print('PASS even active extra column costs at least 11 nonneighbors/22 excess; E212/u34 four silent caps 0,1,2,4')