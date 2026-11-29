"""Physical-table replay for the blank-start nonhalting rank relay. Standard library."""
TABLE = "1RG1RB_0LE0RD_1LB1LH_0RC0RB_0LF1RA_1LF1LA_1LC0RG_1RD1RZ"
T = {}
for q, row in zip("ABCDEFGH", TABLE.split("_")):
    for b in (0, 1):
        w,d,k = row[3*b:3*b+3]
        T[q,b] = int(w), (1 if d == 'R' else -1), k


def ck(v, msg):
    if not v:
        raise AssertionError(msg)


def cfg(m,p,w,h=0,extra=()):
    return 'G',h,set(range(h-p-m,h-p)) | {h+i for i,b in enumerate(w) if b=='1'} | set(extra)


def run(c,n):
    q,h,S = c
    S = set(S)
    for i in range(n):
        ck(q!='Z',("early halt",i,n))
        w,d,q = T[q,int(h in S)]
        if w:
            S.add(h)
        else:
            S.discard(h)
        h += d
    return q,h,S


def replay():
    blank = run(('A',0,set()),1636)
    ck(blank==cfg(2,10,"0011001101101"),("bootstrap",blank))
    even=odd=relay=reservoir=0
    for t in ("","01","100110","1111"):
        for m in range(1,17):
            ck(run(cfg(m,2,"0"+t),7)==cfg(m+1,2,t,1),"base"); even+=1
            for w in range(3,22):
                if w%2:
                    suffix="00"+"1"*(m+1)+t; cost=(2*w+1)*m
                else:
                    suffix="0"*(m+1)+"11"+t; cost=(2*w-1)*m+2
                ck(run(cfg(m,w,"0"+t),cost)==cfg(1,w-2,suffix,-m-2),
                   ("parity expansion",m,w,t))
                if w%2:
                    odd+=1
                else:
                    even+=1
    for r in range(1,11):
        for m in range(1,20,2):
            for t in ("","01","1011"):
                p=m+1
                older={1-p-3*k for k in range(1,r)}
                target=cfg(1,p,"001"+t,1,older)
                cost=(4*r+6)*m+2*r*r+6*r+9
                ck(run(cfg(m,2*r,"1000"+t),cost)==target,("relay",r,m,t))
                relay+=1
    # Independent small complete calls, not just one expansion. Match the
    # preserved tagged tail and the restored width; older left marks may persist.
    for p in (2,4,6):
        for m in (1,2,3):
            for gaps in ((),(2,),(3,5),(2,4,7)):
                x=-p-m
                q,h,S=cfg(m,p,"0101",extra={x-j for j in gaps})
                for tick in range(1,60000):
                    q,h,S=run((q,h,S),1)
                    if q!='G' or h!=1 or any(k in S for k in range(1-p,1)):
                        continue
                    if {k for k in S if k>=1}!={1,3}:
                        continue
                    n=0
                    while -p-n in S:
                        n+=1
                    if n >= {2:m+1,4:m+2,6:2*m+3}[p]:
                        break
                else:
                    raise AssertionError(("reservoir timeout",p,m,gaps))
                reservoir+=1
    # Parse the actual checksum tape's remaining ordinary calls and free returns.
    w="0011001101101"; p=10; widths=[]
    while w!="1":
        if w.startswith("11"):
            p+=2; w=w[2:]
        else:
            ck(w.startswith("0"),"bad first-stage parse")
            widths.append(p); w=w[1:]
    ck(widths==[10,10,12,12,14,16] and p==16,widths)
    ck((1 << 16)-3==65533,"G3(G3(1))")
    print("PASS blank tick 1636: state G, head 0, marks", sorted(blank[2]))
    print("PASS even/base=%d odd=%d full-relay=%d small-reservoir-calls=%d"%
          (even,odd,relay,reservoir))
    print("ordinary widths",widths,"then the single moving mark; no halt claimed")


if __name__=="__main__":
    replay()
