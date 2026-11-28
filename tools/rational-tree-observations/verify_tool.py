#!/usr/bin/env python3
"""Definition-level and CLI checks for tree_fibres.py."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
from random import Random
import subprocess
import sys
from tree_fibres import Tree, Compiled, law_approx, moments

def direct(rule,vs):
    if len(vs)==0:return rule.table
    if len(vs)==1:return tuple(sum(a*x for a,x in zip(row,vs[0])) for row in rule.table)
    a,b=vs
    return tuple(sum(a[i]*b[j]*M[i][j] for i in range(len(a)) for j in range(len(b)))
                 for M in rule.table)

def setup(seed):
    rng=Random(seed)
    ch=[(),(),(0,1),(),(2,3),(4,)]
    nodes=[]
    states=["a","b"]
    for pos,kk in enumerate(ch):
        rr=[]
        def rand():return str(F(rng.randrange(-2,4),rng.randrange(1,4)))
        for i,s in enumerate(states):
            for j in range(4 if len(kk)>1 else 3):
                r={"state":s,"weight":str(F(rng.randrange(0,4) if j else 1,rng.randrange(1,4)))}
                if kk:
                    r["child_states"]=[states[(i+j+n)%2] for n in range(len(kk))]
                r["table"]=[rand() for _ in range(2)] if not kk else (
                    [[rand() for _ in range(2)] for _ in range(2)] if len(kk)==1
                    else [[[rand() for _ in range(2)] for _ in range(2)] for _ in range(2)])
                rr.append(r)
        nodes.append({"dim":2,"children":list(kk),"rules":rr})
    return {"nodes":nodes,"root_state":"a"}

def raw(tree,key):
    t,s=key
    for r in [rr for rr in tree.nodes[t].rules if rr.state==s and rr.weight]:
        kk=tuple(zip(tree.nodes[t].children,r.child_states))
        for cc in product(*(raw(tree,k) for k in kk)):
            x=direct(r,[z[0] for z in cc]);p=r.weight;w=[r.ordinal]
            for _,u,a in cc:p*=u;w.append(a)
            yield x,p,w

def evaluation(tree,key,run,override=None):
    t,s=key
    if override is not None and override[0]==t:
        return override[1]
    r=tree.nodes[t].rules[run[0]]
    return direct(r,[evaluation(tree,k,w,override) for k,w in zip(tree.kids(t,r),run[1:])])

def labels(tree,key,run):
    yield key
    t,s=key;r=tree.nodes[t].rules[run[0]]
    for k,w in zip(tree.kids(t,r),run[1:]):
        yield from labels(tree,k,w)

counts=checks=0
for seed in range(28):
    model=setup(seed)
    tree=Tree.read(model)
    C=Compiled(tree)
    expected=defaultdict(list); W=defaultdict(F);tot=F(0)
    norm=F(0);mean=[F(0),F(0)]
    gram=defaultdict(lambda:[[F(0),F(0)],[F(0),F(0)]])
    for x,p,w in raw(tree,tree.root_key):
        expected[x].append(w);W[x]+=p;tot+=p
        norm+=p*sum(y*y for y in x);mean=[m+p*y for m,y in zip(mean,x)]
        for k in labels(tree,tree.root_key,w):
            t,s=k
            bases=[(1,0),(0,1)]
            cc=[evaluation(tree,tree.root_key,w,(t,e)) for e in bases]
            for i,j in product(range(2),repeat=2):gram[k][i][j]+=p*sum(a*b for a,b in zip(cc[i],cc[j]))
    assert set(expected)==set(C.root_fibres)
    for v,fr in C.root_fibres.items():
        assert fr.count==len(expected[v]) and fr.mass==W[v]
        cache={json.dumps(w) for w in expected[v]}
        for i in range(fr.count):
            got=C.unrank(v,i)
            assert C.rank(got)==(v,i)
            cache.remove(json.dumps(got));counts+=1
        assert not cache
    in_stats,out_stats=moments(tree)
    for k in tree.live:
        q,P=out_stats[k]
        k_mass=in_stats[k].mass
        assert [[x*k_mass for x in u] for u in P]==gram[k]
        checks+=1
    if seed<5:
        A=law_approx(tree,F(1,3),center=True)
        assert sum(o["probability"] for o in A["law"])==1
        mean=tuple(x/tot for x in mean)
        assert A["mean"]==mean==tuple(sum(o["probability"]*o["value"][i]
                                        for o in A["law"]) for i in range(2))
        target=norm/tot-sum(x*x for x in mean)
        new_var=sum(o["probability"]*sum((a-b)**2 for a,b in zip(mean,o["value"])) for o in A["law"])
        assert A["coupling_error_squared"]==target-new_var and 0<=target-new_var<=F(1,9)*target

def cli(args,inp):
    script=[sys.executable,"-B",str(Path(__file__).with_name("tree_fibres.py"))]
    r=subprocess.run([*script,*args],input=json.dumps(inp),text=True,capture_output=True)
    assert r.returncode==0, r.stderr
    return json.loads(r.stdout)

m=setup(31)
x=cli(["exact","-"],m); yy=x["observations"][0]
wit=cli(["exact","-","--query-value",json.dumps(yy["value"]),
         "--index",str(yy["count"]-1)],m)["witness"]
rank=cli(["exact","-","--rank-run",json.dumps(wit)],m)["rank"]
assert rank=={"value":yy["value"],"index":yy["count"]-1}
a=cli(["approx","-","--epsilon","1/2"],m)
assert F(a["coupling_error_squared"])<=F(a["reference_energy"])/4
alternative={"nodes":[{"dim":1,"children":[],"rules":[{"state":"s","table":[0],"weight":0}]}],"root_state":"s"}
assert cli(["exact","-"],alternative)["observations"]==[]
assert cli(["approx","-"],alternative)["law"]==[]
print(f"PASS: 28 exact rational grammars, {counts} ranked runs, {checks} exterior-Gram checks, 5 normalized laws and 6 CLI calls")
