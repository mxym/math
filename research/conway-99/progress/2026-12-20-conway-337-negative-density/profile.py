from itertools import combinations_with_replacement

def B(n,t):
    if t<0 or (n==0 and t): return 10**9
    if not n: return 0
    a,b=divmod(t,n)
    return n*a*a+(2*a+1)*b

def ok(r,e,x,y):
    z=x+y
    return x*x+y*y+B(r,2*e)+B(35-r,2*r+z-2*e)+B(62,12*r-2*z)<=12*r+2*r*r-2*e

def high(r,lo):
    return [(e,x,y) for e in range(lo,min(45,r*(r-1)//2)+1)
            for x,y in combinations_with_replacement(range(min(10,r)+1),2) if ok(r,e,x,y)]

t11=high(11,15); t12=high(12,17)
print('11 from 15:',t11); print('12 from 17:',t12)
assert set((e,x+y) for e,x,y in t11)=={(15,8),(15,9)}
assert [t for t in t11 if max(t[1:])<=4]==[(15,4,4)]
assert t12==[(17,4,6),(17,5,5)]
