#!/usr/bin/env python3
from itertools import product
from random import Random

def pack(stacks):
    h=min(map(len,stacks))
    return tuple(zip(*[s[:h] for s in stacks])),tuple(s[h:] for s in stacks)

def unpack(rows,tails):
    bases=tuple(zip(*rows)) if rows else ((),)*len(tails)
    return tuple(tuple(u)+v for u,v in zip(bases,tails))

def column_step(rows,tails,actions,cap):
    had=bool(rows)
    out=[]
    for i,(tail,(action,sym)) in enumerate(zip(tails,actions)):
        a=(rows[-1][i],)+tail if had else tail
        if action=='push': a+=(sym,)
        if action=='pop':
            if not a:return None
            a=a[:-1]
        if action=='rewrite':
            if not a:return None
            a=a[:-1]+(sym,)
        out.append(a)
    k=min(map(len,out))
    assert k<=(2 if had else 1)
    deep=rows[:-1] if had else ()
    new_rows=deep+tuple(zip(*[u[:k] for u in out]))
    buffers=tuple(u[k:] for u in out)
    if any(len(t)>cap for t in buffers):return None
    return new_rows,buffers

def direct(stacks,actions,b):
    new=[]
    for seq,(action,sym) in zip(stacks,actions):
        a=list(seq)
        if action in ('pop','rewrite'):
            if not a:return None
            a.pop()
        if action in ('push','rewrite'):a.append(sym)
        new.append(tuple(a))
    lengths=[len(s) for s in new]
    return tuple(new) if max(lengths)-min(lengths)<=b else None

def scaled_pack(stacks,rates):
    h=min(len(w)//s for w,s in zip(stacks,rates))
    rows=tuple(tuple(w[t*s:(t+1)*s] for w,s in zip(stacks,rates)) for t in range(h))
    return rows,tuple(w[h*s:] for w,s in zip(stacks,rates))

def scaled_step(rows,tails,actions,rates,b):
    old=bool(rows)
    new=[]
    for i,(f,(a,x)) in enumerate(zip(tails,actions)):
        w=rows[-1][i]+f if old else f
        if a in ('pop','rewrite'):
            if not w:return None
            w=w[:-1]
        if a in ('push','rewrite'):w+=(x,)
        new.append(w)
    h=min(len(w)//s for w,s in zip(new,rates))
    assert h<=(2 if old else 1)
    result=tuple(tuple(w[t*s:(t+1)*s] for w,s in zip(new,rates)) for t in range(h))
    ext=tuple(w[h*s:] for w,s in zip(new,rates))
    if any(len(w)//s>b for w,s in zip(ext,rates)):return None
    return (rows[:-1] if old else ())+result,ext

def main():
    r=Random(529927)
    accepted=excluded=0
    op=('push','pop','rewrite','id')
    for tapes in (2,3,4):
        for cap in range(4):
            for _ in range(120):
                h=r.randrange(7)
                sizes=[h]+[h+r.randrange(cap+1) for _ in range(tapes-1)]
                r.shuffle(sizes)
                stacks=tuple(tuple(r.randrange(3) for i in range(k)) for k in sizes)
                rows,tails=pack(stacks)
                assert unpack(rows,tails)==stacks
                for kinds in product(op,repeat=tapes):
                    actions=tuple((k,r.randrange(3)) for k in kinds)
                    result=column_step(rows,tails,actions,cap)
                    gold=direct(stacks,actions,cap)
                    if gold is None:
                        assert result is None
                        excluded+=1
                    else:
                        assert unpack(*result)==gold
                        assert result==pack(gold)
                        accepted+=1
    rands=0
    for _ in range(150):
        tapes=3; cap=r.randrange(4)
        stacks=((),)*tapes
        packed=pack(stacks)
        for k in range(450):
            acts=tuple((r.choice(op),r.randrange(3)) for _ in range(tapes))
            now=column_step(*packed,acts,cap)
            gold=direct(stacks,acts,cap)
            assert now== (None if gold is None else pack(gold))
            if now is not None:
                stacks=gold
                packed=now
            rands+=1
    scale=0
    for test in range(5000):
        cnt=2+test%3;b=r.randrange(4);h=r.randrange(7)
        rates=tuple(r.randrange(1,5) for i in range(cnt))
        chunks=[h]+[h+r.randrange(b+1) for j in range(cnt-1)]
        r.shuffle(chunks)
        stacks=tuple(tuple(r.randrange(3) for j in range(s*l+r.randrange(s)))
                      for s,l in zip(rates,chunks))
        actions=tuple((r.choice(op),r.randrange(3)) for j in stacks)
        gold=direct(stacks,actions,10**9)
        if gold is not None:
            hs=[len(x)//s for x,s in zip(gold,rates)]
            if max(hs)-min(hs)>b:gold=None
        assert scaled_step(*scaled_pack(stacks,rates),actions,rates,b)==(
               None if gold is None else scaled_pack(gold,rates))
        scale+=1
    print("exact packed single steps / accepted / rejected / multi-step trials / mixed rates:",
          accepted+excluded,accepted,excluded,rands,scale)

if __name__=="__main__":
    main()
