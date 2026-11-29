"""Literal and exact macro regressions for the two-mark guarded rank relay."""
TABLE = "1RG1RB_0LE0RD_1LB0RH_0RC0RB_0LF1RA_1LF1LA_1LC0RG_1RZ1RD"
T={}
for q,row in zip("ABCDEFGH",TABLE.split("_")):
    for b in (0,1):
        w,d,s=row[3*b:3*b+3]
        T[q,b]=int(w),(1 if d=="R" else -1),s


def require(ok, why):
    if not ok:
        raise AssertionError(why)


def cfg(m,p,w,h=0,extra=()):
    return "G",h,set(range(h-p-m,h-p)) | {h+j for j,b in enumerate(w) if b=="1"} | set(extra)


def run(c,n):
    q,h,S=c; S=set(S)
    for i in range(n):
        require(q!="Z",("early halt",i,n))
        w,d,q=T[q,int(h in S)]
        if w:
            S.add(h)
        else:
            S.discard(h)
        h+=d
    return q,h,S


def check(c,n,e):
    require(run(c,n)==e,("whole-tape mismatch",c[:2],n,e[:2]))


def main():
    check(("A",0,set()),25,cfg(1,2,"1001",3))
    check(("A",0,set()),44,("Z",8,{4,7}))
    check(("C",0,{-10,15}),20,cfg(1,8,"001",-2,{15}))
    even=odd=relay=stop=small=0
    for tail in ("","01","100110","1111"):
        for m in range(1,13):
            check(cfg(m,2,"0"+tail),7,cfg(m+1,2,tail,1)); even+=1
            for p in range(3,17):
                if p%2:
                    w="00"+"1"*(m+1)+tail
                    n=(2*p+1)*m; odd+=1
                else:
                    w="0"*(m+1)+"11"+tail
                    n=(2*p-1)*m+2; even+=1
                check(cfg(m,p,"0"+tail),n,cfg(1,p-2,w,-m-2))
    for r in range(1,10):
        for m in range(1,22,2):
            for tail in ("","101","0011"):
                marks={2-m-3*k for k in range(r)}
                end=marks|{4}|{5+j for j,b in enumerate(tail) if b=="1"}
                check(cfg(m,2*r,"10010"+tail),(4*r+4)*m+2*r*r+4*r+5,("Z",5,end)); stop+=1
                if m>=3:
                    p=m-1
                    older={1-p-3*k for k in range(1,r)}
                    check(cfg(m,2*r,"1000"+tail),(4*r+6)*m+2*r*r+4*r+5,
                          cfg(1,p,"001"+tail,1,older)); relay+=1
    # Complete finite clocks: m=3,r=1 returns to that same m,r three cells
    # farther right after a successful gate and the two literal rank-zero calls.
    for k in range(8):
        distance=3*(k+1)
        c=cfg(3,2,"1",extra={distance})
        cont=(4+6)*3+2+4+5
        term=(4+4)*3+2+4+5
        check(c,k*(cont+2*7)+term,("Z",3*k+5,{3*k-1,3*k+4})); small+=1
    # The large read-only seed uses four successful gates, not four total gates.
    require([15-3*j for j in range(5)]==[15,12,9,6,3],"guard")
    require((2**16-3-1)//2==32766,"first promoted half-width")
    print("PASS: blank A halts at 44 with {4,7}; marked C reaches width 8 at tick 20")
    print("PASS base/even=%d odd=%d continuation=%d terminal=%d whole-small=%d"%
          (even,odd,relay,stop,small))


if __name__=="__main__":
    main()
