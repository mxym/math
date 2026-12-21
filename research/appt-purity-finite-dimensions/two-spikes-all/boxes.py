"""Exact adaptive cover for the two-spike bound. All endpoints use units 1/U."""
from math import isqrt

U = 7*10**7
C = 5*10**7


def excluded(A,a,T,t,W,w):
    # Uppercase letters denote lower endpoints, lowercase upper endpoints.
    # The three interval variables are a, t and w. Infer b = 1-a-t.
    B = max(0,U-a-t)
    b = min(a,U-A-T)
    if B>b or a*b*U**2<C**2*(U-w)**2:
        return True
    gap = U//2-C**2*A//(U*(U-A))
    if gap<0:
        return True
    # e and s have denominator U**2. The upper envelope is nondecreasing
    # in both a and e, including at a**2 == e.
    e = b*b+t*min(b,t)
    s = C*(w*w+(U-w)**2)//U
    if a*a+e<s or (a*a>=e and 4*a*a*e<s*s):
        return True
    f = max(0,C*(U-2*t)-U*(1+isqrt(a*b)))
    if W*f>U*t*t or s*U+W*f>U*(a*a+b*b+t*t):
        return True
    # Lower bound on the smaller eigenvalue of D_2. Use only boxes
    # strictly away from t=0 and b=t.
    if B>t and T>0:
        num = max(0,C*W-U*(isqrt(a*t)+1))
        lo = num*isqrt(T*U**2//a)//(U*(b-T))
        if lo>U or 4*gap*U<lo*(2*U-lo):
            return True
    return False


def main():
    stack = [(C//2,U**3//(U**2+2*C**2)+1,0,U-C,U-U**2//(2*C)-1,U//2)]
    count = 0
    leaves = 0
    while stack:
        box = stack.pop()
        count += 1
        if excluded(*box):
            leaves += 1
            continue
        i = max((0,2,4),key=lambda j:box[j+1]-box[j])
        mid = (box[i]+box[i+1])//2
        if not box[i]<mid<box[i+1]:
            raise ArithmeticError(box)
        stack.extend((box[:i+1]+(mid,)+box[i+2:],box[:i]+(mid,)+box[i+1:]))
    print("Threshold",C,"/",U)
    print("PASS. Boxes",count,"excluded leaves",leaves)


if __name__ == "__main__":
    main()
