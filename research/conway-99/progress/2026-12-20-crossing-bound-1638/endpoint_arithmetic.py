"""Integer outer-profile arithmetic for the strengthened Conway crossing bound."""
def rows(n):
    for g in range(232):
        delta=n+9*g-2079
        C=9*(2*n-2772-8*g)
        if min(delta,C)<0:
            continue
        iso=max(i for i in range(100) if 3*i-2*(i//2)<=g)
        for V in range(C//12+1):
            U=V+delta
            H=C-12*V-2*U
            if H<0:
                continue
            def possible():
                # j: isolated h=2; k: isolated h=3..7; ell: nonisolated h=7..9
                for j in range(min(iso,2*U//9)+1):
                    for k in range(iso-j+1):
                        for ell in range(2*g//3-j-k+1):
                            upper_y=min(99,(3*delta+4*V-18*j-2*k-6*ell)//3)
                            X=max(j+k+ell,99-upper_y)
                            if X>99:
                                continue
                            for T in range(j+k+ell,min(X,2*g//3)+1):
                                I=min(T-ell,iso,2*g-3*T)
                                if I<j+k:
                                    continue
                                h=14*(X-T)+10*(T-I-ell)+8*(I-j-k)+2*j+3*k+7*ell
                                if h<=H:
                                    return True
                return False
            if possible():
                yield g,V

if __name__=='__main__':
    assert not list(rows(1635))
    print('No arithmetic outer profiles at n=1635.')
