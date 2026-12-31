"""Four-dimensional check of orthogonal pairs, using the physical seven-split bound."""
from itertools import product
def dot(x,y):
    return (sum(a*b for a,b in zip(x,y))+2*x[-1]*y[-1])%7
A=[x for x in product(range(7),repeat=4) if dot(x,x)==1 and x<tuple(-a%7 for a in x) and x[0] in(0,2,5)]
compat=[sum(1<<j for j,y in enumerate(A)if dot(x,y) in(0,2,5))for x in A]
orth=[sum(1<<j for j,y in enumerate(A)if dot(x,y)==0)for x in A]
maxima=[0]*8
cnt=[0]*8
def go(n,candidate,selected,O):
    maxima[n]=max(maxima[n],O);cnt[n]+=1
    if n==7:return
    while candidate:
        b=candidate&-candidate;i=b.bit_length()-1;candidate-=b
        go(n+1,candidate&compat[i],selected|b,O+int(A[i][0]==0)+(selected&orth[i]).bit_count())
go(1,(1<<len(A))-1,0,0)
assert len(A)==84 and maxima==[0,0,1,3,4,6,7,6]
assert cnt==[0,1,84,1722,10948,21483,13944,3920]
print('PASS: nonnative 028, orthogonal pair maxima',maxima)
