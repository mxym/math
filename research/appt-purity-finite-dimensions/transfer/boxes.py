"""Dyadic certificate for the residual strip in the transfer to rank 20."""
from collections import Counter

D = 1 << 22


def closed(lo,hi):
    x,w,a,f,g = lo
    X,W,A,F,G = hi
    y,Y = x+w,X+W
    if x+y>20*D or a>X or g>F or 209*G+F<y:
        return True
    if 100*(A*X+F*F+G*(Y-f))<397*D*D:
        return True
    # Common denominator in the lower bound for the gain is 210^2 * 189.
    M = 210**2*189
    gain = (2*M*(a*(f+g)+f*g)
            +2*210*max(0,x-A)*(191*y-210*(F+G))
            -19*189*Y*Y)
    t = 210*(X-2*D)+191*Y
    return (100*gain-3*M*D*D)*902**2 > 100*189*t*(12*210*902*D+908*t)


def check():
    leaves = Counter()
    todo = [((0,9*D,0,0,0),(6*D,10*D,2*D,D,D),0)]
    while todo:
        lo,hi,d = todo.pop()
        if closed(lo,hi):
            leaves[d] += 1
            continue
        j = d%5
        mid = (lo[j]+hi[j])//2
        if not lo[j]<mid<hi[j]:
            raise ArithmeticError((lo,hi))
        todo.append((lo,hi[:j]+(mid,)+hi[j+1:],d+1))
        todo.append((lo[:j]+(mid,)+lo[j+1:],hi,d+1))
    sizes = [(m,900//m-m+1) for m in range(21,31)]
    print("Leaves",sum(leaves.values()),"maximum depth",max(leaves))
    print("New sizes",sizes,"total",sum(j for m,j in sizes))
    print("PASS")


if __name__=="__main__":
    check()
