"""Rational coefficient check for the edge projection inequality."""
from fractions import Fraction as F
if not __debug__:
    raise RuntimeError("assertions required")
l=F(11,9)
alpha=F(1,14)-l*F(81,4410)
assert alpha==F(24,490)
assert F(27+9,63)==F(4,7)
assert 27-9*3==0 and 9*9*12==972
assert F(2,9)*(1+F(7,2))==1
assert [14+a for a in (14,3,-4)]==[28,17,10]
assert F(16*14**2,99*28)==F(28**2,693)

def rhs(f):
    return 9474524*f*f-858358584*f+42285462930

def check(f,a,h,d):
    p=f*(f-1)//2
    b=p-h-a
    c=h-d
    sx=F(f)-F(f*f,44)+F(a+4*b+16*h,98)
    sy=F(f)-F(f*f,44)+F(49*a+4*b+400*c+256*d,2450)
    xy=F(9*a,70)-F(f*f,44)
    R=70*f+2*(7*a-2*b-20*c+16*d)
    U=14*f+2*a+4*b+8*h-F((14*f)**2,99)-F(R,63)
    D2=sx+2*l*xy+l*l*sy-F(3969,972)*alpha**2*U
    V=28*f+2*b+8*h-F((28*f)**2,693)-16*U/17-F(16*R,630)
    W=(7*U-9*U/17)/144
    Q=D2-F(7,2)*alpha**2*(F(7,9)*V-F(7,2)*W)
    assert F(187425,2)*Q+F(605279,315)*R == -12296*f*f+352251*f+65745*(a+2*d)-40302*h
    assert 292*(12296*f*f-352251*f+40302*h)+40302*(1049215-18600*f+292*(p-h))==rhs(f)

# Span the six monomials 1, f, f^2, a, h, d, not just a feasible sample.
for f in (0,1,2):
    check(f,0,0,0)
for a,h,d in ((1,0,0),(0,1,0),(0,1,1)):
    check(2,a,h,d)
x=292*65745+40302*2399
y=40302*30223
assert (x,y)==(115882038,1218047346)
assert rhs(44)>rhs(45)<rhs(46) and rhs(45)==22845237750
assert y<11*x and 197*x<rhs(45)<198*x
print("PASS: edge-projection arithmetic; T + 11N >= 198 at rank 38")
