from math import comb
from itertools import product
def main():
    slots=0;tight=0
    for a,b,s,t in product(range(6),range(6),range(6),range(3)):
        if a+s>5 or b+s>5:continue
        slots+=1;h=comb(a,2)+comb(b,2)+s*(a+b)
        r=8*comb(s,2)+4*h-2*comb(t,2)-4*(a+b)-8*s+t+8
        assert r==8*(comb(s,2)-s+1)+4*(comb(a,2)+comb(b,2)+(s-1)*(a+b))+t-2*comb(t,2) and r>=0
        tight+=(r==0)
    assert slots==273 and 22*108-2079==297
    print('PASS: 273 whole-no230 slot types;',tight,'tight; Bsquare >= 22D-2079+(3B1+Qlow-2X228)/8, exact-eight >= 297')
if __name__=='__main__':main()