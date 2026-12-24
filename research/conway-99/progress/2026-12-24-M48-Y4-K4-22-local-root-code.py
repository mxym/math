"""Independent integer certificate for the 22-point local ternary trichotomy."""
from itertools import product
from collections import Counter
from math import comb
def words():
    # types all-zero, (+ - 0 0), (+++0), (---0), (++--).
    out=[]
    for a in range(23):
        for b in range(a+1):
            c=22-a-b
            if c<0 or a+b==0:continue
            # Each occurrence in 14 blocks, hence 14(a-b)=0 mod 3.
            if (a-b)%3:continue
            for W in range(78):
                Y=2*comb(a,2)-W; Z=2*comb(b,2)-W
                if Y%3 or Z%3:continue
                Y//=3;Z//=3;X=2*a*b-4*W;F=77-X-Y-Z-W
                if min(F,X,Y,Z,W)<0:continue
                if (X+3*Y+2*W,X+3*Z+2*W)!=(14*a,14*b):continue
                if 2*X+3*Y!=2*a*c or 2*X+3*Z!=2*b*c or 6*F+X!=2*comb(c,2):continue
                out.append((a,b,c,F,X,Y,Z,W))
    return out
def gram():
    # Using 3 times the orthogonal residual before dividing the Gram by 21.
    for a in (1,8):
        for b in (1,8):
            for k in (1,8,22):
                if k==22:
                    if a!=b:continue
                    tv=[a]
                elif a==8 and b==8 and k==8: tv=[3,4]
                else:tv=list(range(min(a,b,k)+1))
                for t in tv:
                    # 9( k-t -4/3 ((22-a-b+t)-(22-a)(22-b)/28) ) divided by 21.
                    num=21*(k-t)-28*(22-a-b+t)+(22-a)*(22-b)
                    assert num%49==0
                    v=num//49
                    if k==22:assert v==(2 if a==8 else 6)
                    if k!=22 and a==b==8:assert v in (0,1)
                    if k!=22 and a!=b:assert v in (-2,-1,1,2)
                    if k!=22 and a==b==1:assert v in (-3,-2,0,1)
def dimensions():
    # Enumerate possible zero columns and weight distributions. Character inversion
    # and Parseval are proved in the text. Test the multiplicity-collision condition too.
    out=[]
    for k in range(1,4):
        Q=3**k
        for m in range(23):
            A=(2*m+1)*Q-45
            if A%9:continue
            A//=9;B=Q-1-A
            if min(A,B)<0 or (A|B)%2:continue
            collisions=(8+2*m+432//Q-22)//2
            if collisions<comb(m,2):continue
            out.append((k,m,A,B))
    return out
if __name__=='__main__':
    W=words();assert W==[(6,6,10,7,48,8,8,6),(9,6,7,1,36,18,4,18),(15,0,7,7,0,70,0,0)]
    print('signed populations and block tables:',W)
    gram();print('joint normalized full 47-host Gram products checked')
    print('nonzero-code dimensions, zero columns, numbers of weight-12 and weight-15 words:',dimensions())
