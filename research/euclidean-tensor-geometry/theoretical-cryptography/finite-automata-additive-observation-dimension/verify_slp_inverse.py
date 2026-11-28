#!/usr/bin/env python3
from collections import Counter
from itertools import product
from random import Random

def compile_paths(g, nstate, slp):
    values=[]
    outs=[None]
    out_ids={}
    def literal(e):
        if e not in out_ids:
            out_ids[e]=len(outs);outs.append(e)
        return out_ids[e]
    for spec in slp:
        rows=[]
        for p in range(nstate):
            items=[]
            if spec is None:items=[(p,0)]
            elif isinstance(spec,int):
                items=[(q,literal(i)) for i,(s,a,q) in enumerate(g) if p==s and a==spec]
            else:
                A,B=spec
                for q,l in values[A][p]:
                    for z,r in values[B][q]:
                        items.append((z,len(outs)));outs.append((l,r))
            rows.append(items)
        values.append(rows)
    return values,outs

def expansions(slp):
    words=[]
    for t in slp:
        if t is None:words.append(())
        elif isinstance(t,int):words.append((t,))
        else:words.append(words[t[0]]+words[t[1]])
    return words

def literal_dfs(g, w, p):
    if not w:
        yield p,()
    else:
        for i,(s,a,q) in enumerate(g):
            if p==s and a==w[0]:
                for f,b in literal_dfs(g,w[1:],q):
                    yield f,(i,)+b

def expected_counts(nodes):
    output=[]
    for x in nodes:
        if x is None:output.append(Counter())
        elif isinstance(x,int):output.append(Counter({x:1}))
        else:output.append(output[x[0]]+output[x[1]])
    return output

def runs_attachment(m):
    # Input SLP for 0 1^m 2, with repeated subnodes shared.
    s=[None,0,1,2]
    head=2;pref=0
    a=m
    while a:
        if a&1:
            s.append((pref,head));pref=len(s)-1
        a//=2
        if a:
            s.append((head,head));head=len(s)-1
    s.append((1,pref));s.append((len(s)-1,3))
    return s

def main():
    r=Random(666200)
    finite=entry=0
    for it in range(36):
        n=5+it%2
        g=[]
        for p in range(n):
            for q in range(p+1,n):
                for a in range(2):
                    for _ in range(r.randrange(3) if (p+q+it)%3==0 else r.randrange(2)):
                        g.append((p,a,q))
        for length in range(5):
            for w in product(range(2),repeat=length):
                ins=[None,0,1];previous=0
                for a in w:
                    ins.append((previous,1+a));previous=len(ins)-1
                vals,outs=compile_paths(g,n,ins)
                expanded=expansions(outs)
                for p in range(n):
                    expected=list(literal_dfs(g,w,p))
                    assert expected==[(q,expanded[t]) for q,t in vals[previous][p]]
                    finite+=1;entry+=len(expected)
    huge=maxout=0
    for bits in range(50,500,7):
        b=2+bits%4;m=(1<<bits)+313
        # Different legal paths have equal endpoints and spelling.
        # The initial edge order is deliberately reversed across destinations.
        g=[(0,0,i) for i in range(b,0,-1)]+[(i,1,i) for i in range(1,b+1)]+[(i,2,b+1) for i in range(1,b+1)]
        vals,outs=compile_paths(g,b+2,runs_attachment(m))
        stats=expected_counts(outs)
        for k,(q,t) in enumerate(vals[-1][0]):
            assert q==b+1
            j=b-k
            assert stats[t]==Counter({k:1,b+j-1:m,2*b+j-1:1})
        assert len(vals[-1][0])==b
        huge+=1;maxout=max(maxout,len(outs))
    print("small compressed suffix lists / exact candidates / giant expansions kept compressed / max SLP nodes:",
          finite,entry,huge,maxout)
if __name__=="__main__":main()
