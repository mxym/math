from itertools import product
def main():
    for nu in (0,2):
        # Former third positive is s-positive; no T-positive s-negative site.
        assert min(1-x+y for x in range(6) for y in range(2,18))==-2
    sols=[(a,b,x,y) for a,b,x,y in product(range(2),range(2),range(5),range(2,18))
          if a+b<=1 and x<=4-a and a-b-x+y==-3]
    assert sols==[(0,1,4,2)]
    roots=[r for r in range(1,5) if 0<=1-r<=1]
    assert roots==[1]
    print("PASS: only mixed phase; signed intersection (0,1,4,2); exactly one physical anchor.")
if __name__=="__main__":main()
