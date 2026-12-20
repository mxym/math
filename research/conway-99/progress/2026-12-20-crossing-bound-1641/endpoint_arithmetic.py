"""Integer arithmetic for the penultimate and final n=1638 endpoint exclusions."""
def possible(g,V):
    n=1638
    delta=n+9*g-2079
    U=V+delta
    B=9*(2*n-2772-8*g)
    cap=B-12*V-2*U
    iso=max(i for i in range(100) if 3*i-2*(i//2)<=g)
    for j in range(min(iso,2*U//9)+1):
        for k in range(iso-j+1):
            for ell in range(2*g//3-j-k+1):
                y0=min(99,delta+(4*V-18*j-2*k-6*ell)//3)
                for X in range(max(j+k+ell,99-y0),100):
                    y=99-X
                    E=max(0,12*y-12*V-8*delta)
                    raw=14*X-6*j-5*k-3*ell
                    if 56*(raw-4*X-2*iso)+9*E>56*cap:
                        break
                    for i in range(j+k,min(iso,X-ell)+1):
                        for s in range(ell,min(X-i,(2*g-4*i)//3)+1):
                            if 7*i+5*s-3*((i+s-j)//2)>99:
                                continue
                            H=raw-6*i-4*s
                            if 56*H+9*E<=56*cap:
                                yield (g,V,y,X,i,s,j,k,ell,H)

if __name__=='__main__':
    previous=[(56,14),(57,6),(57,7),(57,8),(58,0),(58,1),(58,2),(58,3)]
    after=[x for pair in previous for x in possible(*pair)]
    assert after==[(58,0,81,18,18,0,0,0,0,144)],after
    assert 14*144+41*81>14*360
    print('n=1638: the last arithmetic profile contradicts the saturated corner bound.')
