from itertools import combinations
CHARTS=["000000000010001010010110000000101001101000100","000000000010001010010110000000101001000110010","000000000010001010010110000000101001100100101","000000000010001010010001010000011000111100000","000000000000001100000010000000100000000100000"]
def main():
    assert 200==4*23+2*6*9
    assert 176==4*23+2*(3*9+3*5)
    assert 168==4*23+2*(2*9+4*5)
    assert 182+4*(7*(36-7)//18)==226
    assert [v+226-392 for v in [200,176,168]]==[34,10,2]
    for t,P in [(389,7),(388,10)]:
        need=-((46900592004-120000000*t-105000000*P)//83289468)
        assert need==({7:7,10:9}[P])
    ix=range(10)
    for ch in CHARTS:
        A=[[14 if i==j else 0 for i in ix] for j in ix]
        h=0
        for i in ix:
            for j in range(i):
                A[i][j]=A[j][i]=2+2*int(ch[h]);h+=1
        assert h==len(ch)==45
        sets=[list(t) for k in range(11) for t in combinations(ix,k)]
        Fdot=[[sum(A[i][j] for j in t) for i in ix] for t in sets]
        W=[sum(row[i] for i in t) for t,row in zip(sets,Fdot)]
        hist={}
        for misses in combinations(ix,4):
            C=[4-(i in misses) for i in ix]
            offers=[14*sum(C[i] for i in t)-cost for t,cost in zip(sets,W)]
            best=max(offers)
            need_nonzero=any(any(w!=7*c for w,c in zip(row,C)) for a,row in zip(offers,Fdot) if a==best)
            assert best>200-44 and best>176-22 and (best>168 or (need_nonzero and best>168-14)), (ch,misses,best)
            hist[best]=hist.get(best,0)+1
        assert sum(hist.values())==210
        print('PASS 210 missing quadruples, 1024 cuts:',sorted(hist.items()))
if __name__=='__main__':main()
