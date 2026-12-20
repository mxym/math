def rows(strong):
    n=1632
    for g in range(232):
        d=n+9*g-2079
        C=9*(2*n-2772-8*g)
        if min(d,C)<0: continue
        for v in range(C//12+1):
            u=v+d
            H=C-12*v-2*u
            if H<0: continue
            y0=d+4*v//3
            def possible():
                for y in range(min(99,y0),-1,-1):
                    X=99-y
                    for T in range(min(X,2*g//3)+1):
                        for I in range(min(T,2*g-3*T)+1):
                            if 3*I-2*(I//2)>g: continue
                            h=13*X-6*T-5*I
                            if h>H: continue
                            N2=max(0,I+h-H)
                            if 18*N2>4*u: continue
                            if strong and y+3*N2>y0: continue
                            return True
                return False
            if possible(): yield g,v
if __name__=='__main__':
    before=list(rows(False))
    after=list(rows(True))
    assert len(before)==103 and len(after)==71
    for g in sorted({g for g,v in after}):
        print(g, [v for g0,v in after if g0==g])
