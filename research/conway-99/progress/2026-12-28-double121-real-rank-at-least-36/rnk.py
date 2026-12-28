def inertia(a):
    # Fraction-free symmetric elimination. Negative means the local PSD fails.
    n=len(a);r=0;den=1
    for i in range(n):
        h=next((k for k in range(i,n)if a[k][k]),-1)
        if h<0:return -1 if any(a[k][l]for k in range(i,n)for l in range(i,n))else r
        a[h],a[i]=a[i],a[h]
        for row in a:row[i],row[h]=row[h],row[i]
        piv=a[i][i]
        if piv*den<0:return -1
        for k in range(i+1,n):
            for l in range(i+1,n):
                x=a[k][l]*piv-a[k][i]*a[i][l];q,rem=divmod(x,den);assert rem==0;a[k][l]=q
        r+=1;den=piv
    return r
def sift(src,dst):
    from collections import Counter
    c=Counter()
    with open(src)as f,open(dst,'w')as o:
        for s in f:
            key,*a=map(int,s.split());prefix=[key,*a[:5]];v=a[5:];assert len(v)==64
            mat=[v[i*8:i*8+8]for i in range(8)];assert mat==list(map(list,zip(*mat)))
            h=inertia(mat);c[h]+=1
            if 0<=h<8:print(*prefix,h,file=o)
    assert {k:v for k,v in c.items()if k<8}=={-1:1227,4:1,5:22,6:708,7:6179};print('Real compressed rank/inertia',dict(sorted(c.items())),flush=True)
