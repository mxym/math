from math import comb
if not __debug__: raise RuntimeError('Enable assertions.')
assert 88-2*26<22*(26-24)
for f in (21,22):
    for i in (1,8):
        for x in range(4*i+1):
            assert 396-14*f-2*(88-2*f)+x==220-10*f+x
            if f==22 and i==1: assert 2*x+2*(24-f)>220-10*f+x
for a in range(5):
    for d in range(5):
        assert (a-2)*d<=2*(a-1)*(a-2)
        assert ((a-2)*d==2*(a-1)*(a-2)) == (a==2 or (a,d) in [(1,0),(3,4)])
def profiles():
    for m4 in range(10):
        for m3 in range(19):
            m2=2*comb(8,2)-6*m4-3*m3
            m1=14*8-4*m4-3*m3-2*m2
            m0=63-m4-m3-m2-m1
            if min(m0,m1,m2)>=0: yield (m0,m1,m2,m3,m4)
def greedy(m,b):
    total=0
    for a in range(4,-1,-1):
        d=min(4*m[a],b)
        b-=d;total+=d*a
    assert b==0
    return total
cases=list(profiles())
for f in (22,21):
    possible=set();gap=10**9
    for m in cases:
        for x in range(33):
            need=2*x+16*(24-f)
            cap=greedy(m,220-10*f+x)
            gap=min(gap,need-cap)
            if cap>=need: possible.add((x,m))
    if f==22:assert not possible and gap==4
    else:assert possible=={(x,(0,21,35,7,0))for x in range(18,33)} and gap==0
    print('f, profiles, minimum shortage, candidates',f,len(cases),gap,len(possible))
for j,f,c,t in [(1,25,8587546,1320),(2,21,22636349,3479)]:
    assert c==13929579*j-6954955+748548+29806*(54-f)
    assert 6508*(t-1)<c<=6508*t
print('PASS F<=25 or 21 with one or two native labels respectively')

