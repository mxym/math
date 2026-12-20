"""Exact necessary endpoint sieve, n=1641 and V>0. Standard library."""
from collections import Counter
def scan():
    n=1641
    rows0,rows1,rows6,rows60,rows12,rows30=(Counter() for _ in range(6))
    equal=Counter()
    for g in range(49,61):
        delta=n+9*g-2079
        B=9*(2*n-2772-8*g)
        iso=max(i for i in range(100) if 3*i-2*(i//2)<=g)
        for v in range(6,(B-2*delta)//14+1):
            if v == 6:  # separately excluded by the six-V certificate
                continue
            U=delta+v
            for X in range(max(0,99-(3*delta+4*v)//3),100):
                y=99-X
                sig3=3*delta+4*v-3*y
                if sig3 in (0,1,2,3) and v < (18,19,17,15)[sig3]:
                    continue
                E=max(0,12*y-12*v-8*delta,8*y-12*v-4*delta)
                Z=min(delta,v+3*sig3//4)
                H0=B-12*v-2*U-(9*E+19*max(0,E-8*Z)+55)//56
                H1=min(H0,(42*B-168*delta-615*v+94*sig3)//42)
                for j in range(min(iso,2*U//9,X,sig3//18)+1):
                    for k in range(min(iso-j,X-j,(sig3-18*j)//2)+1):
                        for ell in range(min(2*g//3-j-k,X-j-k,(sig3-18*j-2*k)//6)+1):
                            raw=14*X-6*j-5*k-3*ell
                            if raw-4*X-2*iso>H0:
                                continue
                            for i in range(j+k,min(iso,X-ell)+1):
                                for s in range(ell,min(X-i,(2*g-4*i)//3)+1):
                                    if 7*i+5*s-3*((i+s-j)//2)>99:
                                        continue
                                    H=raw-6*i-4*s
                                    if H<=H0:
                                        rows0[g,v]+=1
                                    if H<=H1:
                                        if (g,v,sig3,y,k,i,H)==(58,7,34,82,17,17,51):
                                            continue  # separately excluded low-V7 row
                                        sl=4*(42*B-168*delta-615*v+94*sig3-42*H)
                                        rows1[g,v]+=1
                                        if not sl:
                                            equal[g,v,y,H,sig3]+=1
                                        if sl>=4*sig3:
                                            rows6[g,v]+=1
                                        if 7*sl>=40*sig3:
                                            rows60[g,v]+=1
                                        if sl>=8*sig3:
                                            rows12[g,v]+=1
                                        if sl>=20*sig3:
                                            rows30[g,v]+=1
    return rows1,rows6,rows60,rows12,rows30,equal

if __name__=='__main__':
    old,w6,strong,w12,w30,equal=scan()
    for name,rows,n,count in [('old',old,117,68555),('w=6',w6,115,66729),('w=60/7',strong,115,65807),('w=12',w12,115,64962),('w=30',w30,111,59681)]:
        assert (len(rows),sum(rows.values()))==(n,count), (name,len(rows),sum(rows.values()))
        print(name,len(rows),sum(rows.values()))
    assert set(w12)-set(w30)=={(55,19),(56,15),(56,24),(58,7)}
    assert min(v for g,v in w30)==11
    assert set(old)-set(strong)=={(57,10),(57,16)}
    assert sum(equal.values())==92 and len({x[:4] for x in equal})==14
    assert all(x[4]>0 for x in equal)
    print('205 zero slack:',len({x[:4] for x in equal}),sum(equal.values()),'all positive sigma')
