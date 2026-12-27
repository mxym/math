"""Finite phase check in the R=b3 sandwich proof. Python 3, no packages."""
from itertools import product
def main():
    steps3,steps4=0,0
    for vz,d1,d2 in product(range(-1,2),range(4),range(4)):
        if vz+1 != -d1-d2: continue
        assert (vz,d1,d2)==(-1,0,0)
        steps3+=1
    for vx,vy,du,db in product(range(-1,2),range(-1,2),range(5),range(1,5)):
        if 1+vx+vy != -du-db: continue
        assert (vx,vy,du,db)==(-1,-1,0,1)
        steps4+=1
    assert steps3==steps4==1
    first=1+0+1
    second_at_least=1+1+1
    assert first < second_at_least
    print("PASS: two forced phases; ordered adjacency sandwiches 2 and >=3 conflict")
if __name__=="__main__":main()
