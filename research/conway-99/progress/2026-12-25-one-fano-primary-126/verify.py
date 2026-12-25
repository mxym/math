from itertools import combinations,product
from math import comb
def main():
    matrix=[[((i&j).bit_count()%2) for j in range(1,8)]for i in range(1,8)]
    assert all(sum(row)==4 for row in matrix)
    edge=sum(map(sum,matrix));nonedge=49-edge;E=edge;N=2*nonedge
    assert (E,N)==(28,42)
    capslots=(1,2,2,2)
    assert [p for p in product(*(range(v+1)for v in capslots))if sum(p)==7]==[capslots]
    # All fourteen old sites in N(x) are seven independent mate edges; a seven-set
    # independent on those edges always chooses precisely one from each.
    assert sum(all((i//2)!=(j//2)for i,j in combinations(p,2))for p in combinations(range(14),7))==2**7
    n0={}
    for j,e in [('E',1),('N',0)]:
        total=70-1-9
        sumblind=3*(14-1-1)
        sumsigned=2*(10-1-(1-e))
        n0[j]=total-sumblind-sumsigned+comb(3,2)+3*2+(1-e)
    assert n0=={'E':15,'N':18}
    penc=(E*n0['E']+N*n0['N'])//2
    assert (penc,penc//2)==(588,294)
    assert 1533-(840+105)==penc
    cap=3*N;dp=[0]
    for i in range(1,cap+1):dp.append(max(comb(j,2)+dp[i-j] for j in range(1,min(6,i)+1)))
    assert (cap,dp[-1],17441-cap,18052-cap)==(126,315,17315,17926)
    print('PASS all-Y members 588 / squares 294, primary 42, global sources 126 / rectangles 315')
if __name__=='__main__':main()
