from itertools import combinations_with_replacement as C, product
from math import comb

def main():
    rows=[(34,20,28,{(1,2)}),(48,20,28,{(2,2)}),(48,34,28,{(1,2)}),
          (48,20,42,{(2,3)}),(34,20,42,{(1,3),(2,2)}),(48,34,42,{(1,3),(2,2)})]
    for h,q,z,allow in rows:
        b=z//14
        assert {(u,v)for u,v in C(range(-b,b+1),2)if 14*(u+v)==h+z-q}==allow
    assert [(s,26+s-28,20+s-28) for s in [23,22,39]]==[(23,21,15),(22,20,14),(39,37,31)]
    assert 22+23+2*(-7+4)==39
    assert [j for j in range(22)if 44-2*j>=28 and not (44-2*j)%14]==[1,8]
    assert 34+28-14*4==6 and 34+42-14*4==20
    assert 34+28-14*3==20 and 48+28-14*4==20
    assert 2-(22-1)//7==-1 and -2+(22-1)//7==1
    assert 22+20-14==28 and 22+28-2*15==20
    valid=[]
    # n_i = number of negative positions occurring i times for five inverse labels.
    def parts(k,left,counts):
        if k==5:
            ns=counts+[left]
            if sum(i*t for i,t in enumerate(ns))!=75:return
            if sum(comb(i,2)*t for i,t in enumerate(ns))>80:return
            assert sum((i-3)**2*t for i,t in enumerate(ns))<=10
            assert sum(ns[:3])<=5
            valid.append(ns);return
        for t in range(left+1):
            parts(k+1,left-t,counts+[t])
    parts(0,25,[])
    assert valid and max(sum(z[:3])for z in valid)==5
    assert max(sum(t) for t in C(range(4),5) if sum(comb(i,2)for i in t)<=6)==10
    for j in range(1,25):
        f=lambda m:m*m//4
        assert [f(i)-f(i-1) for i in range(1,j+1)]==sorted(f(i)-f(i-1) for i in range(1,j+1))
        for u,v in product(range(j+1),repeat=2):
            q,r=divmod(u+v,j)
            assert f(u)+f(v)<=q*f(j)+f(r)
    print('PASS exact native move reroutings, ternary stations,',len(valid),'five-inverse occupancy patterns; I<=4G228_unit and capped flag price.')
if __name__=='__main__':main()

