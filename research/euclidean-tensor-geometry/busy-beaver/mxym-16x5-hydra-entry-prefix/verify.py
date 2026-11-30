"""Exact finite-prefix certificate. Python 3, no dependencies."""
from collections import Counter

TABLE = "1RI3RM1LE2RL0LK_1RZ1RB2LC4RP4RB_0LI4RC2RC3RC2RC_1LE1RD2RD3RD3LN_3LP1LE2LE3LE3RG_0LG1RF2RF3RF2RH_0RI0LH4LD3RI4LB_2LP1LH2LH3LH4RM_3RJ1RP0LP0LI3RC_4LL1RJ2RJ3RJ0RJ_2LL2RA2RK3RK4RK_2RO3RO2LL3LL4LL_3LL1LG2RM3RM4RM_1RB1LN2LN3LN1LO_1RB4RJ0RK1RM4LN_3LN3RO0RF0RD1LN"
T = {(chr(65+i),j): row[3*j:3*j+3] for i,row in enumerate(TABLE.split("_")) for j in range(5)}
NEW = {"A"+str(i) for i in range(5)} | {"B4","E4","G4","I1","I4","K1"}
def program(spec):
    c=Counter()
    for x in spec:
        u,r = x if isinstance(x,tuple) else (x,1)
        assert r>=0
        if r: c[u]+=r
    return c

def phase_A(n,k,m):
    assert n>=1 and k>=2 and m>=0
    c=program(["B3","P1","O1",("J1",k-2),("J2",m),"J4","J0","L0","O4",("N2",m+1),("N1",k-2),"N4","O3","M1","G1","H4","M0","L4","L1","O4","N3",("N1",n-1),"N0",("B1",n-1),"B3","P4","N4"])
    for j in range(2,n+2):
        s=m+1+j-2
        c+=program(["O1",("J1",j),"J3",("J1",k-1),("J2",s),"J4","J0","L0","O4",("N2",s+1),("N1",k-1),"N3",("N1",j),"N4"])
    c+=program(["O0",("B1",n+2)])
    return c

def copy(m):
    # O traverses m twos before the 4 and leaves m twos after it.
    # In sweep i, K and L each visit m-1-i left twos + one 4 + i right twos.
    return program([("O2",m),("K2",m*max(0,m-1)),("K4",m),("K0",m),("L2",m*max(0,m-1)),("L4",m),("L0",m)])

def phase_B(n,m):
    assert n>=0 and m>=0
    c=program(["B3","P1"]); c+=copy(m)
    c+=program(["O4",("N2",m),"N3","N4"])
    for j in range(1,n+1):
        s=m+(j-1)*(m+1)
        c+=program(["O1",("J1",j),"J3",("J2",s),"J4",("J2",m),"J0",("L2",m),"L0"])
        c+=copy(m); c+=program(["O4",("N2",s+m+1),"N3",("N1",j),"N4"])
    c+=program(["O0",("B1",n+1)])
    return c

def boot_or_macro(n=None,k=None,m=None):
    if n is None:
        t={};h=0;q='A';want=20253
        l,r='1'*141,'1'*45+'4'
    else:
        l='1'*n;r='1'*k+'2'*m+'4';h=0;q='B'
        t={i:int(x) for i,x in enumerate(l+'3'+r,-n)}
        if k>=2: l,r='1'*(n+3),'1'*(k-1)+'2'*(n+m+1)+'4'; expected=phase_A(n,k,m)
        else: l,r='1'*(n+2),'2'*((n+1)*(m+1)-1)+'4'+'2'*m; expected=phase_B(n,m)
        want=sum(expected.values())
    c=Counter()
    for _ in range(want):
        b=t.get(h,0);c[q+str(b)]+=1;w,ds,nxt=T[q,b]
        if w=='0': t.pop(h,None)
        else: t[h]=int(w)
        h+=1 if ds=='R' else -1;q=nxt
    assert q=='B' and t.get(h)==3
    assert t=={i:int(x) for i,x in enumerate(l+'3'+r,h-len(l))}
    if n is not None: assert c==expected and not(NEW & set(c)),(n,k,m,c-expected,expected-c)
    return c

if __name__=='__main__':
    boot_or_macro()
    count=0
    for n in range(1,8):
        for k in range(1,6):
            for m in range(7):
                boot_or_macro(n,k,m);count+=1
    for m in range(7): boot_or_macro(0,1,m);count+=1
    n,k,m=141,45,0; steps=20253; used=set()
    while k>1:
        c=phase_A(n,k,m);steps+=sum(c.values());used.update(c)
        n,k,m=n+3,k-1,n+m+1
    assert (n,k,m)==(273,1,9086)
    print('First intermediate:',(n,k,m), 'step',steps)
    c=phase_B(n,m);steps+=sum(c.values());used.update(c)
    assert (n+1)*(m+1)-1==2489837 and not(used&NEW)
    print('Final checkpoint: 1^275 [B3] 2^2489837 4 2^9086 at step',steps)
    print('Raw warm-start cross-checks:',count,'post-boot slots used:',sorted(used))
