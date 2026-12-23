from collections import Counter
def census(k):
    events=[]
    for z in range(1,45):
        for e in range(-(-250//k), 3*z//2+1):
            if 2*e>=3*z:continue
            m=5+z
            for h in range(95,1276):
                D=8806-14*h
                if D<=0 or (D-8092)*z*z+9*D*(3*z-2*e)<0:continue
                if m>=50:continue # negative trace balance impossible
                # Trace and square trace of B on remaining (50-m) eigenvalues.
                n=51
                if (2*h*n*n-4*h*h-4*m*n*n)*(50-m)<(2*h+2*m*n)**2:continue
                # Trace-rank on the doubly centered indicator Gram. Degrees are integral.
                d,r=divmod(2*h,n);ds=(n-r)*d*d+r*(d+1)**2
                if (100*n+2*h)**2>(44-z)*((200+2*h)*n*n+8*h*n-2*n*ds+4*h*h):continue
                events.append((z,e,h))
    return events
for k in (15,10,9):
    out=census(k);print(k,len(out),sorted(set((z,e)for z,e,h in out)) if k<=10 else (min(x[0]for x in out),max(x[0]for x in out),max(x[1]for x in out)))
    assert len(out)=={15:6087,10:100,9:0}[k]
print('VERIFIED')
