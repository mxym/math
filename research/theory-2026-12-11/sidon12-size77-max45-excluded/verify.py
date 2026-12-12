from math import comb
assert __debug__
N,n=4096,76
def sig(w):return (-1)**(comb((n-w)//2,2)&1)
def p(w):return 5760-2496*w+64*w**2+24*w**3-w**4+5760*sig(w)-960*sig(w)*w
for w in range(-12,13,4):
 assert p(w)==24576*int(w==-4)
 print("PALETTE",w,sig(w),p(w)//24576)
assert p(n)==-924*24576
assert 3*n*n-2*n==17176
const=N*(5760+64*n-(3*n*n-2*n))+960*64*n-p(n)
assert const==22*24576
assert 5760*64==15*24576 and -960*64*2==-5*24576
for s,cut,degree,expected in ((1,2044,43,3975),(-1,2070,44,3450)):
 last=(22+15*s)//5
 assert last==(7 if s==1 else 1)
 vals=[degree*(n-a)+2*a*(n-a)+2*comb(a,2) for a in range(last+1)]
 assert max(vals)==expected<2*cut
 print("M45_SIGN_CONTRADICTION",s,last,max(vals),2*cut,2*cut-max(vals))
print("M45_EXCLUDED_EXACT_ARITHMETIC_OK")
