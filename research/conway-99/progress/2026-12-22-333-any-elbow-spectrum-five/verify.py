"""Rank-free physical 333 carrier elbow. No third-party packages."""
from itertools import product
def all_profiles():
    gap=set(range(12))|{15}
    rows=[]
    for h,k,i in product(range(11,27),range(11),range(12)):
        l=h-11-k
        if (i+h-4*k)%2: continue
        j=(i+h-4*k)//2
        H=k+i;D=l+i+2*j;C=i+j
        if min(l,j)<0 or max(i+j,l+j)>11: continue
        if H not in gap or C not in gap or D not in gap|{22}: continue
        if H%7!=(h+3)%7 or D%7!=(4*h+2)%7: continue
        rows.append((h,k,i,l,j,D))
    return rows
def L(n,v): 
    q,r=divmod(v,n);return n*q*(q-1)//2+r*q
def reason(row):
    h,k,i,l,j,D=row
    if i!=l:return 'fringe-2-regular'
    if D==22 and k>=2 and 8-l>2:return 'four-blocks on too few shared D points'
    if D==22 and 11-k>=2 and 11-l==3:return 'three common D points on the changed phase'
    if D*(D-1)<L(33,6*D)+L(22+D,8*D):return 'independent pair moments'
    return ''
if __name__=='__main__':
    P=all_profiles()
    assert len(P)==12
    for row in P: print(row,reason(row) or 'necessary only')
    R=[(h,k) for h,k,*z in P if not reason((h,k,*z))]
    assert R==[(12,1),(14,3),(15,3),(18,5),(19,5)]
    assert L(33,60)==27 and L(32,80)==64
