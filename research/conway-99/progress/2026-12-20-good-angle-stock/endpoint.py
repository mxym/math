"""Exact necessary endpoint sieve, n=1641 and V>0. Standard library."""
from collections import Counter
def scan():
    n=1641
    base,plain,heavy,small,final,extra,done,stock,charge300,charge0,bonus,joint,full=(Counter() for _ in range(13))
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
                                    if H<=H1:
                                        if (g,v,sig3,y,k,i,H)==(58,7,34,82,17,17,51):
                                            continue  # separately excluded low-V7 row
                                        sl=4*(42*B-168*delta-615*v+94*sig3-42*H)
                                        if sl<20*sig3 or (sl==20*sig3 and sig3%7):
                                            continue
                                        if sig3==0 and sl<19*v:
                                            continue
                                        base[g,v]+=1
                                        if sl>=540*(6*j+2*k+2*ell)-340*sig3:
                                            plain[g,v]+=1
                                        if sl<540*(12*j+2*k+4*ell)-340*sig3:
                                            continue
                                        heavy[g,v]+=1
                                        if sig3 in (1,2) and sl<19*v-36*sig3:
                                            continue
                                        small[g,v]+=1
                                        if (g,v,sig3,y,H,j,k,ell,i,s)==(54,25,4,80,148,0,2,0,18,0):
                                            continue
                                        final[g,v]+=1
                                        M=12*j+2*k+4*ell
                                        if sl<405*M-232*sig3:
                                            continue
                                        extra[g,v]+=1
                                        if sig3<=3 and M:
                                            continue
                                        done[g,v]+=1
                                        Zmax=delta-9*j-2*k-3*ell
                                        if Zmax<0:
                                            continue
                                        stock[g,v]+=1
                                        if sl>=228*v-456*Zmax-100*sig3:
                                            charge300[g,v]+=1
                                        if sl>=228*v-456*Zmax:
                                            charge0[g,v]+=1
                                        if sl>=228*v-384*Zmax:
                                            bonus[g,v]+=1
                                        if sl<228*v-360*Zmax or sl<32*v:
                                            continue
                                        joint[g,v]+=1
                                        M=12*j+2*k+4*ell
                                        if sl>=32*v+591*M-394*sig3:
                                            full[g,v]+=1
    return bonus,joint,full

if __name__=='__main__':
    old,joint,full=scan()
    for name,x,n,count in [('old',old,46,5767),('absolute blue price',joint,43,3348),('joint source price',full,39,2016)]:
        assert (len(x),sum(x.values()))==(n,count)
        print(name,len(x),sum(x.values()))
    assert sorted({g for g,v in full})==[51,52,53,54]
    assert [(min(v for a,v in full if a==g),max(v for a,v in full if a==g)) for g in range(51,55)]==[(39,47),(36,44),(30,40),(27,36)]
