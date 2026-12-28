"""Exact finite same-triple ledgers, physical moment and stock normalization."""
from itertools import combinations,product
from collections import Counter
from math import comb
def mask(L):
    return sum(1<<k for k in L)
# Square order 0,1,2,3; A=01, G=23, and their caps=4,6.
sq=range(4); capE=10; E={8,9}
L=[list(range(11+10*i,21+10*i)) for i in sq]
B=[list(range(51+4*i,55+4*i)) for i in range(2)]
ES=[{9-i,capE}|set(B[i])|{L[k][2*i+t] for k in sq for t in range(2)} for i in range(2)]
RS=[{(i-1)%4,(i+1)%4,4+i,4+(i-1)%4}|set(L[i]) for i in sq]
assert all(len(T)==14 for T in ES+RS)
p0=mask(E|{0,1,6}); n0=mask({2,3,4,capE}|{x for r in L[:2] for x in r[:4]})
u0=mask(E|{2,3,4}); v0=mask({0,1,6,capE}|{x for r in L[2:] for x in r[:4]})
Bpool=[mask(z) for z in B]
EB=list(map(mask,ES)); RB=list(map(mask,RS))
def fields(choice,be):
    c=[1<<L[i][choice[i]] for i in sq]
    P=p0|c[2]|c[3]; U=u0|c[0]|c[1]
    N=n0|c[0]|c[1]|be[0]|be[1]
    V=v0|c[2]|c[3]|(Bpool[0]^be[0])|(Bpool[1]^be[1])
    assert P.bit_count()==U.bit_count()==7 and N.bit_count()==V.bit_count()==18
    assert not P&N and not U&V
    return P,N,U,V
P,N,U,V=fields((4,)*4,[mask(a[:2]) for a in B]); hist=Counter(); count=0
for c in product(range(4,10),repeat=4):
  for be in product(*[[mask(x) for x in combinations(z,2)] for z in B]):
    p,n,u,v=fields(c,be)
    assert not (P&n or p&N or U&v or u&V) # unit difference
    pos=(P&~p)|(n&~N); neg=(p&~P)|(N&~n)
    assert pos&neg==0 and pos.bit_count()==neg.bit_count()
    S=pos|neg; norm=S.bit_count();hist[norm]+=1
    if norm==14:
       assert any((z&pos).bit_count()>1 or (z&neg).bit_count()>1 for z in EB)
    if norm!=16: continue
    assert len({(z&pos).bit_count() for z in RB})==1 and (RB[0]&pos).bit_count()==1
    assert all((z&pos).bit_count()==(z&neg).bit_count()==2 for z in EB)
    assert all((z&neg).bit_count()==1 for z in RB)
    qe=0
    for P1,N1,P2,N2,A,G,al,ga in [(P,N,p,n,{0,1},{2,3},4,6),(U,V,u,v,{2,3},{0,1},6,4)]:
       cp=P1&P2;cn=N1&N2
       assert cp==mask(A|E|{ga})
       assert cn.bit_count()==12 and not cn&~(mask(G|{al})|EB[0]|EB[1])
       q_on_S=(P1|P2)&S
       assert q_on_S.bit_count()==4 and (q_on_S&pos).bit_count()==(q_on_S&neg).bit_count()==2
       assert not qe&q_on_S
       qe|=q_on_S
    count+=1
assert sum(hist.values())==6**6 and count==5**4
assert (21*16-7*64+2*16**2)//4==100
assert 7*(-4)+2*16==4
assert 21+100+4-99==26 and 23+26-28==21
assert (23*5+4*comb(5,2))+4*21-4*(5*9)==59
assert 59-14*2<33 and 36+4*100+2*(-7*8+2*2*16)-396==56
assert (56-2*26)//2==2
assert all((9-5*e<0) for e in range(2,29))
assert 20*2*2079==83160 and (-20+10)*3*2==-60 and 2*(20-2*10+5)==10
print("PASS",dict(sorted(hist.items())),"maximal pairs of normalized same-triple choices:",count,"signed 026 receipts per duplicate: 2")
