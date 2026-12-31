"""Exact local relaxation and two modulo-four station counts."""
from math import comb
if not __debug__:raise RuntimeError('enable assertions')
caps=(0,0,0,0,1,0,3,6,8,11,15,19,23,23,23)
def cells(limit=0):
    seen={}
    for k,n in enumerate(caps):
        for m in range(1,n+1):
            for j in range(max(0,k-7),k//2+1):
                if k==12 and j==6 and m>=21:continue
                top=min(comb(k,2)-j-m,84-2*m-comb(14-k,2)+7-k+j)
                if limit==2 or (limit==1 and k==12 and m>=21):
                    top=min(top,82-2*m)
                for s in range(m,top+1):
                    p=max(5*m*i-comb(i+1,2)*s for i in range(6))
                    if (m,k)==(23,12):p=max(p,125)
                    for x in range(p,p+4):
                        cost=19012*k+292*x-13133*m
                        ky=m,k%2,s%4,x%4
                        seen[ky]=min(seen.get(ky,(10**9,)),(cost,m,k,j,s,x))
    return sorted(seen.values())

V=cells()
assert V[0]==(-37415,23,12,5,37,125)
assert min(p for p,m,*_ in V if m%2==0)==-30706
assert cells(1)[0][0]==cells(2)[0][0]==-36247
assert min(p for p,m,*_ in cells(1) if m%2==0)==-29830
# At each neighbor of an empty star pay for the extra unused edges.
for k,n in enumerate(caps):
    for m in range(1,n+1):
        for j in range(max(0,k-7),k//2+1):
            if k==12 and j==6 and m>=21:continue
            s=min(comb(k,2)-j-m,84-2*m-comb(14-k,2)+7-k+j)
            if s<m:continue
            p=max(5*m*i-comb(i+1,2)*s for i in range(6))
            if (m,k)==(23,12):p=max(p,125)
            assert 19012*k+292*p-13133*m >= -37415+584*(12-k)+6417*(m%2==0)
one=-21*37415-77*36247+8*6417
many=-28*37415-69*36247
assert all(p+37415>=4500*(23-m)for p,m,k,j,s,x in V)
limit=-3560000
assert -99*37415+37*4500>limit

# Compare with 99 copies of the (23,12,37,125) default. For an
# improvement each nondefault contribution must fit within the cutoff.
ref=-99*37415+21*6117+9*592
opts=[]
for p,m,k,j,s,x in V[1:]:
    a=23-m
    e=int(m%2==0)
    if a+9-e>21:continue
    c=p+37415-6117*a-592*e
    assert c>=0
    if c<=limit-ref:opts.append((a,e,k%2,s-37,x-125,c))
print("retained local alternatives",len(opts))
# Unlimited extra placements are a relaxation: it is unnecessary to
# track how many default rows have been replaced.
dp={(0,0,0,0,0):0}
for a,e,b,t,y,c in opts:
    for _ in range(21//a if a else 3):
        nx=dp.copy()
        for (A,E,B,S,P),v in dp.items():
            if v+c>limit-ref or A+a+max(0,9-E-e)>21:continue
            key=(A+a,E+e,B^b,(S+t)%4,(P+y)%4)
            if v+c<nx.get(key,10**8):nx[key]=v+c
        if dp==nx:break
        dp=nx
# Both default sums have residue 3. Total replacements must add 1.
cases={E:ref+(E-9)*592+v for (A,E,B,S,P),v in dp.items()
       if A==21 and E>=9 and B==0 and S==P==1}
none=min(cases.values())
print('no empty star, retained cases below cutoff:', sorted((e,v) for e,v in cases.items() if v<=limit))
print('bounds (zero, one, multiple empty):',none,one,many)
assert (none,one,many)==(-3565304,-3525398,-3548663)
constant=1049215+900172+292*1386+min(none,one,many)//4
assert constant==1462773
print('PASS: constant',constant)

