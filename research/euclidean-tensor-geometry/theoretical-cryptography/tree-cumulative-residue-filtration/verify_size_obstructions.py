#!/usr/bin/env python3
"""Check fixed-alphabet size and independent-ceiling examples."""
from itertools import product
from random import Random


def fixtures(a,bicolor):
    labels={"S": (0,(1,1)), "J": (2,(1,1))}
    if bicolor:
        for z,c in ((1,(2,1)),(2,(1,2))):
            labels.update({(s,z):(k,c) for s,k in (("L",0),("U",1),("B",2))})
    else:
        labels.update({(s,1):(k,(1,1)) for s,k in (("L",0),("U",1),("B",2))})
    rules={}
    installed=set()

    def add(label,child,target):
        key=label,child
        assert labels[label][0]==len(child)
        assert key not in rules or rules[key]==target
        rules[key]=target

    def block(k,color):
        q=("block",color,k)
        if q not in installed:
            if k==1:
                add(("L",color),(),q)
            elif k==2 or k%2==0:
                add(("U",color),(block(k-1,color),),q)
            else:
                p=block((k-1)//2,color)
                add(("B",color),(p,p),q)
            installed.add(q)
        return q

    prefix=lambda i:("prefix",i)
    add("S",(),prefix(0))
    for i,z in enumerate(a,1):
        opts=(block(z,1),block(z,2)) if bicolor else (block(1,1),block(z+1,1))
        for q in opts:
            add("J",(prefix(i-1),q),prefix(i))
    return labels,rules,prefix(len(a))


def all_keys(labels,rules,target):
    # Independent DAG evaluation of admissible node counts and resource pairs.
    # Enumerate by productions, not by subsets or the stated affine formulas.
    by={}
    for (label,child),q in rules.items():
        by.setdefault(q,[]).append((label,child))
    value={}
    busy=set()
    def visit(q):
        if q not in value:
            assert q not in busy
            busy.add(q)
            out=set()
            for label,child in by[q]:
                root=labels[label][1]
                for costs in product(*(visit(p) for p in child)):
                    out.add((1+sum(x[0] for x in costs),
                             root[0]+sum(x[1] for x in costs),
                             root[1]+sum(x[2] for x in costs)))
            busy.remove(q)
            value[q]=out
        return value[q]
    return visit(target), len(value)


def subset_sums(a):
    return {sum(x for x,i in zip(a,bits) if i)
            for bits in product((False,True),repeat=len(a))}


def test():
    rng=Random(5082441)
    data=[(1,1,1),(1,2,7,6),(19,19,71),
          (2**110+1,2**207+17,2**335-1,2**400)]
    data += [tuple(rng.randint(1,90) for _ in range(rng.randint(1,7))) for _ in range(50)]
    counts=0
    decisions=0
    max_states=0
    for a in data:
        L=len(a)
        total=sum(a)
        expected=subset_sums(a)
        A,R,F=fixtures(a,False)
        X,S=all_keys(A,R,F)
        assert len(A)==5
        assert X=={(2*L+1+t,)*3 for t in expected}
        assert S<=5+L+sum(2*(x+1).bit_length() for x in a)
        max_states=max(max_states,S)
        counts+=len(X)
        A,R,F=fixtures(a,True)
        X,S=all_keys(A,R,F)
        assert len(A)==8
        assert X=={(L+1+total,L+1+total+t,L+1+2*total-t) for t in expected}
        counts+=len(X)
        max_states=max(max_states,S)
        for t in {0,1,total//2,total,*expected}:
            if t>total:
                continue
            b1,b2=L+1+total+t,L+1+2*total-t
            assert any(x<=b1 and y<=b2 for _,x,y in X)==(t in expected)
            decisions+=1
    # A minimum expanded term can have exponentially many repetitions.
    r=400
    A={"L":(0,(1,1)),"B":(2,(1,1))}
    R={("L",()):0}
    for i in range(r):
        R["B",(i,i)]=i+1
    X,S=all_keys(A,R,r)
    assert X=={(2**(r+1)-1,)*3} and S==r+1
    print(f"exact compiled resource sets {counts}; independent-ceiling checks {decisions}")
    print(f"maximum used grammar states {max_states}; exponential witness bits {next(iter(X))[0].bit_length()}")


if __name__=="__main__":
    test()
