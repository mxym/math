#!/usr/bin/env python3
"""Exact finite local and stage replays for the infinite re-arming construction."""
PUBLIC = "1RB0RG_1RC1RB_0RD1RZ_0LE0LD_0LF1LE_1RA1LF_1LC0RB"
REARM = "1RB0RG_1RC1RB_0RD1RH_0LE0LD_0LF1LE_1RA1LF_1LC0RB_1RZ1LF"

def require(x, msg):
    if not x:
        raise ValueError(msg)

def transitions(table):
    return {(q, i): (int(row[3*i]), 1 if row[3*i+1]=="R" else -1, row[3*i+2])
            for q,row in zip("ABCDEFGH",table.split("_")) for i in range(2)}

def run(table, state, head, marks, limit):
    T=transitions(table)
    S=set(marks)
    tr=[]
    for _ in range(limit):
        bit=int(head in S)
        tr.append((state,bit,head))
        b, step, state=T[state,bit]
        (S.add if b else S.discard)(head)
        head+=step
        if state=="Z":
            break
    return state,head,S,tr

def marked(h, word):
    return {h+i for i,b in enumerate(word) if b=="1"}

def digit_tape(h, a, ds):
    return marked(h+1,"100"+"11"*a+"00"+"".join("11"*d+"00" for d in ds)+"1")

def cfin(k,m):
    return {-1,-4}|{-5-4*j-i for j in range(k) for i in (0,2)}|marked(0,"1100"*(m+1)+"1")

def verify_prefix():
    pub,our=transitions(PUBLIC),transitions(REARM)
    for k,v in pub.items():
        if k!=("C",1):
            require(our[k]==v,("ordinary slot modified",k))
    native=run(PUBLIC,"A",0,(),3959)
    require(native[:3]==("E",-55,digit_tape(-55,8,[0]+[1]*19)),"public start")
    require(native==run(REARM,"A",0,(),3959),"blank replay")
    for m in (5,6,7,19,20,35,100,128,500):
        q,h,S,t=run(REARM,"C",0,cfin(20,m),5126)
        require((q,h,S)==("E",-86,digit_tape(-86,33,[6,6,0]+[1]*(m-3))),("first rearm",m))
        require((min(x for _,_,x in t),max(x for _,_,x in t))==(-85,13),("light cone",m))
        require([x for s,b,x in t if s=="C" and b]==[-2*i for i in range(41)],("C1 heads",m))
        require([b for s,b,x in t if s=="H"]==[1]*41,("H0 access",m))

def verify_local():
    n=0
    for L in range(2,32,2):
        for d in range(1,L//2+1):
            for mask in range(16):
                V={L+2*d+2+i for i in range(4) if mask>>i&1}
                right=set(range(L))|{L+2*d,L+2*d+1}|V
                for pair in (False,True):
                    rem={-7,-9} if pair else set()
                    initial=right|{-1,-4}|({-5} if pair else set())|rem
                    clock=4*d*L+8+24*d-4*d*d+(0 if pair else 2)
                    q,h,S,tr=run(REARM,"C",0,initial,clock)
                    same=marked(-2,"1100"*(d-1)+"1"*(L+6-2*d)+"00")|V
                    exp=("C",-2,same|{-3,-6}|rem) if pair else ("E",-6,same|{-5})
                    require((q,h,S)==exp,("local output",L,d,mask,pair))
                    require(len(tr)==clock and max(x for _,_,x in tr)==L+2*d+1,
                            ("clock or tail read",L,d,mask,pair))
                    require([b for s,b,x in tr if s=="H"]==[1],"H0 in local macro")
                    n+=1
    return n

def virtual_step(a, ds):
    j=next(i for i,n in enumerate(ds) if n)
    d=j+1
    require(d<=a,("virtual precondition",a,j,ds))
    clock=8*d*a+8+24*d-4*d*d
    if j==0:
        return a+2,[ds[0]-1]+ds[1:],clock
    return 1,[1]*(j-1)+[a+2-j,ds[j]-1]+ds[j+1:],clock

def verify_full_stages():
    probes=0
    for k in list(range(25))+[30,32,40,64,80]:
        for m in (max(4,2*k+2),max(5,2*k+3),max(17,2*k+6)):
            a,ds,n=1,[1]*m,2
            for _ in range(2*k+1):
                a,ds,add=virtual_step(a,ds)
                n+=add
                require(ds[-1]==1,"last original digit already affected")
            q,h,S,tr=run(REARM,"C",0,cfin(k,m),n)
            require((q,h,S)==("E",-4*k-6,digit_tape(-4*k-6,a,ds)),("whole rearm tape",k,m))
            require([b for s,b,x in tr if s=="H"]==[1]*(2*k+1),("H0 in rearm",k,m))
            probes+=1
    return probes

if __name__=="__main__":
    verify_prefix()
    print("PASS native prefix and exact first 5126-step rearm;",
          verify_local(),"local macros;",verify_full_stages(),"full stages")
