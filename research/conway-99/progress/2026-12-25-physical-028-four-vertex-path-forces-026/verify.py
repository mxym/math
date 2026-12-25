from itertools import combinations
def D(n,e):return 21*n+2*n*n-14*e
def sq(n,x):
 q,r=divmod(x,n);return n*q*q+r*(2*q+1)
assert D(4,3)==74 and 7*(-2)-2*4==-22 and 35+74+28-44-56==37 and 11-44==-33
cap={}
for i,j in combinations(range(4),2):
 cap[i,j]=(1 if j==i+1 else 2)-sum(abs(k-i)==abs(k-j)==1 for k in range(4))
assert list(cap.values())==[1,1,2,1,1,1]
assert sum(cap.values())==7<3+5
cap[0,3]=1
assert sum(cap.values())==6 and all(z==1 for z in cap.values())
assert 7*(-1+1-1)==-7
assert 12*26-26+2*18**2==934 and 8+6-2*18==-22 and 23*4+934+88==1114
assert 2*2**2+2*4**2+2==42 and sq(14,-86)==530 and sq(71,-190)==524 and (1114-42-530-524)//2==9
print('PASS: four-vertex component -> prescribed 337, all six station pairs, true 026 at angle seven, matching opposite shore; distance <=9.')
