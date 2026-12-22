#!/usr/bin/env python3
# Exact profile coefficient replay for the one-negative-cap, three-star fiber.
from itertools import combinations, combinations_with_replacement, product
import ast
import json

INF = 10**9

def F(n, s):
    if not 0 <= s <= 4*n:
        return INF
    if n == 0:
        return 0
    q, r = divmod(s, n)
    return n*q*(q-1)//2+r*q

def coarse():
    out = []
    for x,y,z in combinations_with_replacement((1,2), 3):
        S = ((0,x,y),(x,0,z),(y,z,0))
        for e,f,g in product(range(x+1),range(y+1),range(z+1)):
            W = ((0,e,f),(e,0,g),(f,g,0))
            for tD in range(1+min(x-e,y-f,z-g)):
                for tW in range(1+min(e,f,g)):
                    aa = [10-S[i][j]+W[i][j]-S[i][l]+W[i][l]+tD
                          for i,j,l in ((0,1,2),(1,2,0),(2,0,1))]
                    ww = [2-W[i][j]-W[i][l]+tW
                          for i,j,l in ((0,1,2),(1,2,0),(2,0,1))]
                    if min(aa+ww) < 0 or sum(ww)+e+f+g-2*tW > 10:
                        continue
                    gaps = []
                    for i,j,l in ((0,1,2),(1,2,0),(2,0,1)):
                        a = aa[i]
                        r,s = 12-S[i][j],12-S[i][l]
                        c = S[j][l]-W[j][l]-tD+ww[i]
                        assert 0 <= c <= min(r,s)
                        local=min(F(c,n)+F(r-c,4*a-n)+F(s-c,4*a-n)
                                  for n in range(4*c+1))
                        gaps.append(local+max(0,4*a-24)-a*(a-1))
                    if max(gaps) <= 0:
                        out.append((x,y,z,e,f,g,tD,tW))
    assert out==[(1,1,2,0,0,0,0,0),(1,2,2,0,0,0,0,0),(2,2,2,0,0,0,0,0)]
    return [a[:3] for a in out]

def build(tup):
    x,y,z=tup
    A=[10-x-y,10-x-z,10-y-z]
    X=[z,y,x]
    sizes=A+X+[2]*3
    # Class: name, size, old three field signs, square-neighbor bitmask.
    K=[]
    for i in range(3):K.append((f'A{i}',A[i],tuple(-int(j==i) for j in range(3)),0))
    for i in range(3):K.append((f'X{i}',X[i],tuple(-int(j!=i) for j in range(3)),0))
    for i in range(3):K.append((f'F{i}',2,tuple(-int(j!=i) for j in range(3)),2))
    # Corners 0=p,1=q,2=v,3=w.
    for k in range(4):K.append(('corner'+str(k),1,(1 if k<2 else -1,)*3,12 if k<2 else 3))
    for i,j in product(range(2),range(2,4)):
        sg=-int((i,j)==(0,2))
        K.append((f'cap{i}{j}',1,(sg,)*3,(1<<i)|(1<<j)))
    for i,n in enumerate([7,4,3,4]):
        K.append(('wingneg'+str(i),n,(-1,)*3,1<<i))
        if i!=1:K.append(('wingzero'+str(i),10-n,(0,)*3,1<<i))
    K.append(('darkzero',51-sum(A+X),(0,)*3,0))
    assert sum(c[1] for c in K)==99
    pairs=((0,1),(0,2),(1,2))
    rad=[12-h for h in tup]
    signs=[tuple(a[i]-a[j] for i,j in pairs) for _,_,a,_ in K]
    profiles=[]
    for c,(nm,n,ss,mask) in enumerate(K):
        qlim=(1 if mask&2 else 2)-int(bool(mask&4))-int(bool(mask&8))
        assert qlim>=0
        if 9<=c<13:
            profiles_c=[tuple(sizes[i] if i>=6 and nm=='corner1' else 0 for i in range(9))]
        else:
            maxima=[min(4,sizes[i]-int(c==i))
                    if not any(u*v==1 for u,v in zip(signs[c],signs[i])) else 0
                    for i in range(9)]
            profiles_c=(d for d in product(*[range(m+1) for m in maxima])
                        if sum(d[6:])<=qlim and sum(d)<=14-mask.bit_count())
        sn=(mask>>2).bit_count()
        sp=(mask&3).bit_count()
        for d in profiles_c:
            if not 9<=c<13:
                if any(sum(d[i] for i in range(9) if K[i][2][j]==-1)>6+4*ss[j]+sp-sn
                       for j in range(3)):continue
            for k in range(3):
                fw=sum(d[i] for i in range(9) if signs[i][k]>0)
                bw=sum(d[i] for i in range(9) if signs[i][k]<0)
                if fw-bw!=-4*signs[c][k] or signs[c][k]==0 and fw>(3 if rad[k]==10 else 4):
                    break
            else:
                profiles.append((c,d))
    keys = ([('ct',i) for i in range(len(K))]
            +[('sym',i,j) for i,j in combinations(range(9),2)]
            +[('mom',i,j) for i in range(9) for j in range(i,9)]
            +[('sq',c,i) for c,i in product(range(4),range(9))]
            +[('neg',i,j) for i,j in product(range(9),range(3))]
            +[('h',k) for k in range(3)])
    def rhs(key):
        k,*a=key
        if k=='ct':return K[a[0]][1]
        if k=='sym':return 0
        if k=='mom':
            i,j=a
            return 2*sizes[i]*(sizes[j]-int(i==j))
        if k=='sq':
            c,i=a
            return (2-int(bool(K[i][3]&(1<<c))))*sizes[i]
        if k=='neg':
            i,j=a
            return sizes[i]*(6+4*K[i][2][j]+(K[i][3]&3).bit_count())
        r=rad[a[0]]
        return 99-19*r+r*r
    def col(key,c,d):
        k,*a=key
        if k=='ct':return int(c==a[0])
        if k=='sym':
            i,j=a
            return d[j] if c==i else -d[i] if c==j else 0
        if k=='mom':
            i,j=a
            return d[i]*d[j]+(d[j] if c==i else 0)-(d[i] if i==j else 0)
        if k=='sq':
            j,i=a
            return d[i] if K[c][3]&(1<<j) else 0
        if k=='neg':
            i,j=a
            v=d[i] if c>=9 and K[c][2][j]==-1 else 0
            return v+sum(d[h] for h in range(9) if K[h][2][j]==-1) if c==i else v
        kk=a[0]
        if signs[c][kk]!=0:return 0
        h=sum(d[i] for i in range(9) if signs[i][kk]>0)
        return (h-1)*(h-2)//2
    return profiles,keys,rhs,col

CERTIFICATES = json.loads(r'''{"(1, 1, 2)":{"('ct', 9)":-37680,"('ct', 10)":-104424,"('ct', 11)":-37680,"('ct', 12)":-37680,"('ct', 13)":135456,"('ct', 14)":299040,"('ct', 15)":201792,"('ct', 16)":201792,"('ct', 17)":34272,"('ct', 18)":143328,"('ct', 19)":77136,"('ct', 20)":-12384,"('ct', 21)":71376,"('ct', 22)":-12384,"('ct', 23)":71376,"('ct', 24)":-8448,"('sym', 0, 3)":51240,"('sym', 0, 6)":126432,"('sym', 1, 4)":61644,"('sym', 1, 7)":136836,"('sym', 2, 5)":66972,"('sym', 2, 8)":142164,"('mom', 0, 0)":6456,"('mom', 0, 1)":7667,"('mom', 0, 2)":781,"('mom', 0, 3)":-3936,"('mom', 0, 4)":2809,"('mom', 0, 5)":5591,"('mom', 0, 7)":-7995,"('mom', 0, 8)":-6405,"('mom', 1, 1)":14036,"('mom', 1, 3)":13240,"('mom', 1, 4)":-4464,"('mom', 1, 5)":14380,"('mom', 1, 7)":-528,"('mom', 2, 2)":13492,"('mom', 2, 3)":18008,"('mom', 2, 4)":10244,"('mom', 2, 5)":-3936,"('mom', 2, 7)":-5328,"('mom', 3, 3)":8208,"('mom', 3, 4)":5780,"('mom', 3, 5)":4588,"('mom', 3, 6)":-216,"('mom', 4, 6)":2436,"('mom', 4, 8)":2668,"('mom', 5, 6)":6012,"('mom', 5, 7)":3860,"('mom', 5, 8)":23304,"('mom', 6, 6)":-8424,"('mom', 6, 7)":9304,"('mom', 6, 8)":14072,"('mom', 7, 7)":-13188,"('mom', 7, 8)":14304,"('mom', 8, 8)":-1536,"('sq', 0, 0)":-46656,"('sq', 0, 1)":-46656,"('sq', 0, 2)":-29232,"('sq', 0, 3)":-27312,"('sq', 0, 4)":-22440,"('sq', 0, 5)":-39864,"('sq', 0, 8)":-17424,"('sq', 1, 0)":-48672,"('sq', 1, 2)":-27216,"('sq', 1, 4)":-43800,"('sq', 1, 5)":-16584,"('sq', 1, 6)":-66144,"('sq', 1, 7)":-114816,"('sq', 1, 8)":-87600,"('sq', 2, 0)":-25296,"('sq', 2, 1)":-25296,"('sq', 2, 2)":-25296,"('sq', 2, 3)":-23376,"('sq', 2, 4)":-18504,"('sq', 2, 5)":-18504,"('sq', 3, 0)":-25296,"('sq', 3, 1)":-25296,"('sq', 3, 2)":-25296,"('sq', 3, 3)":-23376,"('sq', 3, 4)":-18504,"('sq', 3, 5)":-18504,"('neg', 0, 0)":100824,"('neg', 0, 1)":-76992,"('neg', 1, 0)":-58992,"('neg', 1, 1)":90420,"('neg', 2, 0)":-81822,"('neg', 2, 2)":106386,"('neg', 3, 0)":28776,"('neg', 4, 1)":16308,"('neg', 5, 0)":-228,"('neg', 5, 2)":23400,"('neg', 6, 0)":152640,"('neg', 6, 1)":-151176,"('neg', 7, 0)":-97632,"('neg', 7, 1)":91500,"('neg', 8, 0)":-125076,"('neg', 8, 2)":125808,"('h', 0)":12384,"('h', 1)":12912,"('h', 2)":12384},"(1, 2, 2)":{"('ct', 9)":-16268,"('ct', 10)":-36852,"('ct', 11)":-16268,"('ct', 12)":-16268,"('ct', 13)":45484,"('ct', 14)":86652,"('ct', 15)":45484,"('ct', 16)":45484,"('ct', 17)":14608,"('ct', 18)":45484,"('ct', 19)":-5976,"('ct', 20)":-5976,"('ct', 21)":14608,"('ct', 22)":-5976,"('ct', 23)":14608,"('ct', 24)":-5976,"('sym', 0, 3)":15596,"('sym', 0, 6)":15596,"('sym', 1, 4)":3992,"('sym', 1, 7)":3992,"('sym', 2, 5)":6308,"('sym', 2, 8)":5312,"('sym', 5, 6)":-5096,"('sym', 5, 7)":-880,"('mom', 0, 0)":3822,"('mom', 0, 1)":8964,"('mom', 0, 2)":-2988,"('mom', 0, 3)":-2548,"('mom', 0, 6)":-2548,"('mom', 1, 1)":660,"('mom', 1, 4)":-440,"('mom', 1, 7)":-440,"('mom', 2, 2)":1992,"('mom', 2, 3)":1768,"('mom', 2, 4)":888,"('mom', 2, 5)":4648,"('mom', 2, 6)":1768,"('mom', 2, 7)":888,"('mom', 2, 8)":4648,"('mom', 3, 5)":5096,"('mom', 3, 8)":5096,"('mom', 4, 5)":880,"('mom', 4, 8)":880,"('mom', 5, 6)":5096,"('mom', 5, 7)":880,"('mom', 5, 8)":53120,"('mom', 6, 8)":5096,"('mom', 7, 8)":880,"('mom', 8, 8)":27058,"('sq', 0, 0)":-20584,"('sq', 0, 1)":-20584,"('sq', 0, 5)":-20584,"('sq', 0, 8)":-20584,"('sq', 1, 0)":-9296,"('sq', 1, 1)":-10292,"('sq', 1, 2)":-996,"('sq', 1, 3)":-996,"('sq', 1, 5)":-9296,"('sq', 1, 6)":-996,"('sq', 1, 8)":-9296,"('sq', 2, 1)":-10292,"('sq', 2, 2)":-10292,"('sq', 2, 3)":-10292,"('sq', 2, 6)":-10292,"('sq', 3, 0)":-10292,"('sq', 3, 1)":-10292,"('sq', 3, 5)":-10292,"('sq', 3, 8)":-10292,"('neg', 0, 0)":13014,"('neg', 0, 1)":-12606,"('neg', 1, 0)":-2583,"('neg', 1, 1)":12467,"('neg', 2, 0)":-29714,"('neg', 2, 2)":40006,"('neg', 3, 0)":1999,"('neg', 3, 1)":7885,"('neg', 4, 1)":408,"('neg', 6, 0)":11295,"('neg', 6, 1)":-1411,"('neg', 7, 0)":-10292,"('neg', 7, 1)":10700,"('h', 0)":1328,"('h', 1)":6416,"('h', 2)":8524},"(2, 2, 2)":{"('ct', 9)":-22896,"('ct', 10)":-485904,"('ct', 11)":-22896,"('ct', 12)":-22896,"('ct', 13)":125928,"('ct', 14)":291288,"('ct', 15)":225144,"('ct', 16)":225144,"('ct', 17)":26712,"('ct', 18)":125928,"('ct', 19)":-6360,"('ct', 20)":-6360,"('ct', 21)":76320,"('ct', 22)":-6360,"('ct', 23)":76320,"('ct', 24)":-6360,"('sym', 0, 3)":68778,"('sym', 0, 6)":68778,"('sym', 1, 4)":61602,"('sym', 1, 7)":61602,"('sym', 2, 5)":61692,"('sym', 2, 8)":61692,"('sym', 3, 7)":40386,"('sym', 4, 6)":2862,"('mom', 0, 0)":17142,"('mom', 0, 1)":636,"('mom', 0, 3)":-1560,"('mom', 0, 4)":18444,"('mom', 0, 5)":7920,"('mom', 0, 6)":-1560,"('mom', 0, 8)":-9782,"('mom', 1, 1)":7344,"('mom', 1, 2)":5724,"('mom', 1, 3)":9540,"('mom', 1, 4)":-2256,"('mom', 1, 5)":2892,"('mom', 1, 6)":-15264,"('mom', 1, 7)":-2256,"('mom', 1, 8)":-10570,"('mom', 2, 2)":15582,"('mom', 2, 3)":15582,"('mom', 2, 4)":9222,"('mom', 3, 3)":5391,"('mom', 3, 5)":6360,"('mom', 3, 6)":-29604,"('mom', 3, 8)":2120,"('mom', 4, 4)":9873,"('mom', 4, 6)":6360,"('mom', 4, 7)":-7920,"('mom', 4, 8)":4240,"('mom', 5, 8)":-31164,"('mom', 6, 6)":25584,"('mom', 6, 7)":24804,"('mom', 6, 8)":17702,"('mom', 7, 7)":23706,"('mom', 7, 8)":13462,"('mom', 8, 8)":15582,"('sq', 0, 0)":-49608,"('sq', 0, 1)":-33072,"('sq', 0, 2)":-33072,"('sq', 0, 3)":-23850,"('sq', 0, 4)":-27666,"('sq', 0, 5)":-31164,"('sq', 0, 6)":16536,"('sq', 1, 0)":-16536,"('sq', 1, 1)":-18444,"('sq', 1, 2)":-47700,"('sq', 1, 3)":-40386,"('sq', 1, 4)":-25758,"('sq', 1, 7)":1908,"('sq', 1, 8)":31164,"('sq', 2, 0)":-16536,"('sq', 2, 1)":-18444,"('sq', 2, 2)":-47700,"('sq', 2, 3)":-40386,"('sq', 2, 4)":-25758,"('sq', 2, 7)":1908,"('sq', 2, 8)":31164,"('sq', 3, 0)":-16536,"('sq', 3, 1)":-18444,"('sq', 3, 2)":-47700,"('sq', 3, 3)":-40386,"('sq', 3, 4)":-25758,"('sq', 3, 7)":1908,"('sq', 3, 8)":31164,"('neg', 0, 0)":90192,"('neg', 0, 1)":-48642,"('neg', 1, 0)":-60750,"('neg', 1, 1)":67536,"('neg', 2, 0)":-31164,"('neg', 2, 2)":65508,"('neg', 3, 0)":15372,"('neg', 4, 1)":37416,"('neg', 5, 2)":13356,"('neg', 6, 0)":31908,"('neg', 6, 1)":-56922,"('neg', 7, 0)":-46110,"('neg', 7, 1)":55860,"('neg', 8, 0)":-78864,"('neg', 8, 2)":61056,"('h', 0)":6360,"('h', 1)":8616,"('h', 2)":7920}}''')

targets={
    (1,1,2):(1169,-692832),
    (1,2,2):(1255,-92628),
    (2,2,2):(1338,-132288),
}
for tup in coarse():
    profiles,keys,rhs,col=build(tup)
    y={ast.literal_eval(k):v for k,v in CERTIFICATES[str(tup)].items()}
    assert set(y)<=set(keys) and all(type(v) is int for v in y.values())
    bdot=sum(v*rhs(k) for k,v in y.items())
    slack=min(sum(v*col(k,c,d) for k,v in y.items()) for c,d in profiles)
    assert (len(profiles),bdot)==targets[tup]
    assert slack>=0
    print(tup,len(profiles),bdot,slack)
