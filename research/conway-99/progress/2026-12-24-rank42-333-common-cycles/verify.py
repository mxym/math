"""Common cycles and paths of actual Conway-99 equitable 33-sets.
All rejected entries exhibit an integer field of impossible charge and norm.
"""
from itertools import product
J=(3,4,5,6,9,10,11,12,13,16,17,18,19,20)
ABSENT={(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,26),(3,37)}
def necessary(a,v):
    # The physical coordinate sum is -11a: v >= 11|a|, v=a mod 2.
    # The native graph-field minima and 224 absence are those used in the linked source.
    return (v>=11*abs(a) and (v-a)%2==0 and not(a==0 and 0<v<14)
            and not(abs(a)==1 and v<=21) and not(abs(a)==2 and v==24)
            and (abs(a),v) not in ABSENT)
def obstruction(j,l,e):
    # X is a common l-vertex subset inducing e edges.
    # D_X has charge l, norm 21l-14e+2l^2, and product -l with each mark.
    for i,m,n in product(range(1,5),range(-4,9),range(-4,9)):
        a=i*l+3*(m+n);v=i*i*(21*l-14*e+2*l*l)+33*(m*m+n*n)+2*m*n*j-2*i*l*(m+n)
        q=(a+4)//9
        A,V=a-9*q,v-22*a*q+99*q*q
        if not necessary(A,V):return i,m,n,q,A,V
    return None
def main():
    circles={}
    for j in J:
        circles[j]=[l for l in range(3,j+1) if obstruction(j,l,l) is None]
    print('unexcluded full common cycle lengths by intersection',circles)
    assert circles=={3:[3],4:[],5:[],6:[],9:[],10:[3],11:[],12:[],13:[],
                     16:[3],17:[3,4,5],18:[3],19:[3],20:[3,4,5]}
    assert all(obstruction(j,2,1) is not None for j in (4,5))
    assert [j for j in J if j>=10 and obstruction(j,10,9) is None]==[20]
    assert all(obstruction(j,11,10) is not None for j in J if j>=11)
    C=[a for a in product(range(7),repeat=2) if sum(i*i for i in a)%7==5]
    def meet(a,b): return (3*sum(x*y for x,y in zip(a,b))+4)%7
    def link(i,k):return meet(C[i],C[k]) in (17%7,20%7)
    assert not any(link(i,i)for i in range(8))
    ed=[(i,k) for i in range(8) for k in range(i) if link(i,k)]
    assert len(ed)==12 and not any(link(a,b) and link(b,c) and link(c,a) for a,b,c in product(range(8),repeat=3))
    print('17/20 sector graph: 8 vertices, 12 edges, no loops or triangles')
    print('PASS')
if __name__=='__main__':main()
