"""Eight-state prepared diagonal relay. All finite checks use the physical table."""
TABLE = "1LC0RB_0LE0RA_1LB1RZ_1RC0RH_0LF1RG_1LF1LG_1RH1RB_1LC0RD"
TM = {}
for q, row in zip("ABCDEFGH", TABLE.split("_")):
    for b in (0, 1):
        v, d, s = row[3*b:3*b+3]
        TM[q, b] = int(v), (1 if d == "R" else -1), s


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def conf(q, m, p, word, h=0):
    return q, h, set(range(h-p-m, h-p)) | {h+i for i, c in enumerate(word) if c == "1"}


def run(c, n):
    q, h, S = c
    S = set(S)
    for i in range(n):
        require(q != "Z", ("unexpected halt", i, n))
        w, d, q = TM[q, int(h in S)]
        if w:
            S.add(h)
        else:
            S.discard(h)
        h += d
    return q, h, S


def check(c, n, e):
    got = run(c, n)
    require(got == e, ("whole-tape mismatch", c[:2], n, got, e))


def fold(m, b):
    j = (b-2)//2
    u, rem = divmod(m-b//2-1, 2)
    require(b >= 2 and b % 2 == 0 and u >= 0 and rem == 0, (m, b))
    P = m + 3*b//2 - 1
    clock = (2*b+6 + sum(2*(b+1-2*i)+1 for i in range(j))
             + 12*u+12+2*u + sum(2*(4+2*u+4*i)+11 for i in range(j)))
    return P, clock


def run_tests():
    tails = ("", "11", "001011")
    ordinary = serial = promos = terms = 0
    for t in tails:
        for q in "AH":
            for m in range(1, 11):
                check(conf(q,m,2,"0"+t), 7, conf("H",m+1,2,t,1)); ordinary += 1
                for p in range(4, 17, 2):
                    check(conf(q,m,p,"0"+t), (2*p-1)*m+2,
                          conf("H",1,p-2,"0"*(m+1)+"11"+t,-m-2)); ordinary += 1
            for p in range(2, 13, 2):
                check(conf(q,3,p,"11"+t),2,conf(q,3,p+2,t,2)); ordinary += 1
        for b in range(2, 19, 2):
            for m in range(b//2+1, b//2+22, 2):
                P, cost = fold(m,b)
                check(conf("A",m,b,"10"+t),cost,conf("A",1,P,"10"+t)); serial += 1
        for p in range(2, 27, 4):
            for m in range((p+2)//2+1, (p+2)//2+32, 2):
                P, cost = fold(m,p+2)
                check(conf("H",m,p,"10001"+t),4+cost+2*P+11,conf("A",1,P+4,t,5)); promos += 1
        for p in range(2, 19, 2):
            for m in (1,3,8,17):
                q,h,S = conf("H",m,p,"101"+t)
                check((q,h,S),3,("Z",3,(S-{0})|{1,2})); terms += 1
    # Entire small ordinary calls followed by the physical terminal.
    whole = 0
    for p in (2,4,6):
        for m in range(1,6):
            q,h,S = conf("A",m,p,"0101"); N = {2:m+1,4:m+2,6:2*m+3}[p]
            for i in range(16000):
                if q == "Z":
                    break
                q,h,S = run((q,h,S),1)
            require(q=="Z" and len(S)==N+2, (p,m,N,i)); whole += 1
    c = run(("A",0,set()), 4)
    require(c == ("F",-4,{-1,0}), c)
    require(TM["F",0] == (1,-1,"F"), "blank drift")
    w = "0"+"100010"*3+"101"
    require(len(conf("A",1,10,w)[2])==9, w)
    m0 = (1 << 16)-3
    p1 = m0 + 3*10//2+6
    require(p1==65554 and p1//2-1==32776, p1)
    require((1+3*(p1//2)+6)%4==2, "p2 residue")
    print("PASS; ordinary=%d A-fold=%d relay=%d terminal=%d entire-small=%d" %
          (ordinary,serial,promos,terms,whole))
    print("nine prepared marks; p1=65554; blank A enters F0 left drift")


if __name__ == "__main__":
    run_tests()
