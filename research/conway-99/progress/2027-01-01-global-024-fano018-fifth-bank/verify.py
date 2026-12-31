# Integer-only collision table, separating input geometric theorems from arithmetic.
from itertools import product
from collections import Counter
cc=(-4,-2,-1,0,1,2,4)
assert 14+18-2*4==24 and 14-4==10 and 24+23-28<21
def classify(v,c):
 n=24+2*14-2*(10+v)+2*c
 a=10-14-c;b=v-14-c
 assert n>0
 if n<14:return 'below'
 if n==14 and (abs(a)==5 or abs(b)==5):return 'Fano/Fano five'
 if n==16 and (abs(a)==6 or abs(b)==6):return 'Fano/016 six'
 if n==18 and (abs(a)==8 or abs(b)==8):return 'Fano/018 eight'
 assert (n,v,c,a,b)==(20,10,4,-8,-8)
 assert 14+20-2*8==18 and 14-8==6
 return 'two owners of one 020'
a=Counter(classify(10,c)for c in cc);b=Counter(classify(11,c)for c in cc)
assert a=={'below':4,'Fano/Fano five':1,'Fano/016 six':1,'two owners of one 020':1}
assert b=={'below':5,'Fano/Fano five':1,'Fano/018 eight':1}
assert 10 not in {abs(x-y)for x,y in product(range(-4,5),repeat=2)}
assert 10!=12
print('PASS 7 same-bank and 7 cross-bank signatures; all five genuine 024 banks are disjoint.')
