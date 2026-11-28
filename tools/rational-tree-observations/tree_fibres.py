#!/usr/bin/env python3
"""Exact and variance-relative compilation of finite rational observation trees."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass, field
from fractions import Fraction as F
from itertools import product
import json
from math import isqrt, prod
import sys


def rat(x):
    if isinstance(x, bool) or not isinstance(x, (str, int, F)):
        raise ValueError("rational coefficients must be integers or exact strings such as '2/3'")
    return F(x)


def dot(x, y):
    return sum((a*b for a, b in zip(x, y)), F(0))


def unit(d):
    return tuple(tuple(F(i == j) for j in range(d)) for i in range(d))


def zero(d):
    return tuple(F(0) for _ in range(d))


def square(d):
    return [[F(0) for _ in range(d)] for _ in range(d)]


def add_mat(target, source, s):
    for i, row in enumerate(source):
        for j, entry in enumerate(row):
            target[i][j] += s*entry


def outer(x):
    return tuple(tuple(a*b for b in x) for a in x)


def sub(x, y):
    return tuple(a-b for a, b in zip(x, y))


class Span:
    def __init__(self):
        self.reduced = {}
        self.basis = []

    def add(self, x):
        v = list(x)
        for p in sorted(self.reduced):
            c = v[p]
            if c:
                v = [a-c*b for a, b in zip(v, self.reduced[p])]
        if any(v):
            p = next(i for i, a in enumerate(v) if a)
            self.reduced[p] = [a/v[p] for a in v]
            self.basis.append(x)
            return True
        return False


@dataclass(frozen=True)
class Rule:
    ordinal: int
    state: str
    child_states: tuple
    table: tuple
    weight: F

    def apply(self, args):
        if not args:
            return self.table
        if len(args) == 1:
            return tuple(dot(row, args[0]) for row in self.table)
        x, y = args
        return tuple(dot(x, tuple(dot(row, y) for row in matrix))
                     for matrix in self.table)

    def row_pullback(self, row, side, sibling, dim):
        return tuple(dot(row, self.apply((e,) if sibling is None else
                          ((e, sibling) if side == 0 else (sibling, e))))
                     for e in unit(dim))


@dataclass(frozen=True)
class Node:
    dim: int
    children: tuple[int, ...]
    rules: tuple[Rule, ...]


class Tree:
    def __init__(self, nodes, root_state):
        self.nodes = tuple(nodes)
        self.root = len(nodes)-1
        self.root_key = (self.root, root_state)
        self.states = []
        productive = set()
        for t, node in enumerate(self.nodes):
            choices = defaultdict(list)
            for rule in node.rules:
                if rule.weight > 0 and all(key in productive for key in self.kids(t, rule)):
                    choices[rule.state].append(rule)
            self.states.append(choices)
            productive.update((t,s) for s in choices)
        self.live = set()
        if self.root_key in productive:
            self.live.add(self.root_key)
            for t in reversed(range(len(nodes))):
                for s, rr in self.states[t].items():
                    if (t,s) in self.live:
                        for r in rr:
                            self.live.update(self.kids(t,r))

    @classmethod
    def read(cls, data):
        raw = data["nodes"]
        if not raw or not isinstance(data["root_state"], str):
            raise ValueError("need nonempty nodes and string root_state")
        parents = [0]*len(raw)
        nodes = []
        for t, n in enumerate(raw):
            d = n["dim"]
            if type(d) is not int or d < 1:
                raise ValueError("dims must be positive integers")
            ch = tuple(n.get("children", ()))
            if len(ch)>2 or any(type(c) is not int or not 0<=c<t for c in ch):
                raise ValueError("each child must precede its parent; only arity 0,1,2")
            for i in ch:
                parents[i] += 1
            rules = []
            for a, rr in enumerate(n["rules"]):
                s, ss = rr["state"], tuple(rr.get("child_states", ()))
                if not all(isinstance(k,str) for k in (s,)+ss) or len(ss)!=len(ch):
                    raise ValueError("each rule needs one string state per child")
                weight = rat(rr.get("weight",1))
                if weight < 0:
                    raise ValueError("rule weights must be nonnegative")
                tb = rr["table"]
                if len(tb)!=d:
                    raise ValueError("table must have the node's output dimension")
                if len(ch)==0:
                    tab = tuple(rat(x) for x in tb)
                elif len(ch)==1:
                    tab = tuple(tuple(rat(x) for x in q) for q in tb)
                    if any(len(row)!=nodes[ch[0]].dim for row in tab):
                        raise ValueError("wrong input dimension in unary table")
                else:
                    tab = tuple(tuple(tuple(rat(x) for x in row) for row in mat) for mat in tb)
                    if any(len(mat)!=nodes[ch[0]].dim or
                           any(len(row)!=nodes[ch[1]].dim for row in mat) for mat in tab):
                        raise ValueError("wrong input dimensions in bilinear table")
                rules.append(Rule(a,s,ss,tab,weight))
            nodes.append(Node(d,ch,tuple(rules)))
        if parents != [1]*(len(raw)-1)+[0]:
            raise ValueError("input must be a rooted occurrence tree, not a shared DAG")
        return cls(nodes, data["root_state"])

    def kids(self,t,r):
        return tuple(zip(self.nodes[t].children,r.child_states))

    def rules(self,key):
        t,s=key
        return self.states[t][s]

    def upstream(self):
        return sorted(self.live)

    def rank_bounds(self):
        inside = {}
        out = {k:Span() for k in self.live}
        for key in self.upstream():
            t,s=key
            R=inside[key]=Span()
            for r in self.rules(key):
                for v in product(*(inside[k].basis for k in self.kids(t,r))):
                    R.add(r.apply(v))
        for e in unit(self.nodes[self.root].dim):
            out[self.root_key].add(e)
        for key in reversed(self.upstream()):
            t,s=key
            for r in self.rules(key):
                kk=self.kids(t,r)
                for i,k in enumerate(kk):
                    others = (None,) if len(kk)==1 else inside[kk[1-i]].basis
                    for e,y in product(out[key].basis, others):
                        out[k].add(r.row_pullback(e,i,y,self.nodes[k[0]].dim))
        tests = {}
        for key in self.upstream():
            sp=Span()
            tests[key]=tuple(e for e in out[key].basis if
                      sp.add(tuple(dot(e,x) for x in inside[key].basis)))
        return tests


@dataclass
class Fibre:
    rep: tuple
    count: int = 0
    mass: F = F(0)
    options: list = field(default_factory=list)


class Compiled:
    def __init__(self, tree: Tree):
        self.tree=tree
        self.records={}
        self.lookup={}
        self.maximum_context_rank=0
        if not tree.live:
            self.root_fibres={}
            return
        tests=tree.rank_bounds()
        self.maximum_context_rank=max(map(len,tests.values()),default=0)
        for key in tree.upstream():
            tt,ss=key
            dest={}
            lut={}
            for r in tree.rules(key):
                ks=tree.kids(tt,r)
                for keys in product(*(self.records[k].keys() for k in ks)):
                    cc=tuple(zip(ks,keys))
                    fs=[self.records[k][signature] for k,signature in cc]
                    x=r.apply(tuple(f.rep for f in fs))
                    signature=x if key==tree.root_key else tuple(dot(a,x) for a in tests[key])
                    f=dest.setdefault(signature,Fibre(x))
                    amount=prod(g.count for g in fs); mass=r.weight*prod(g.mass for g in fs)
                    lut[r.ordinal,keys]=(signature,f.count)
                    f.options.append((r.ordinal,cc,amount))
                    f.count+=amount
                    f.mass+=mass
            self.records[key]=dest
            self.lookup[key]=lut
        self.root_fibres=self.records[tree.root_key]

    def unrank(self, output, rank):
        def emit(key,signature,k):
            f=self.records[key][signature]
            if not 0<=k<f.count:
                raise ValueError("rank outside selected fibre")
            for ordinal,cc,amt in f.options:
                if k>=amt:
                    k-=amt
                    continue
                kids=[]
                for ck,cs in reversed(cc):
                    k,j=divmod(k,self.records[ck][cs].count)
                    kids.append(emit(ck,cs,j))
                return [ordinal,*reversed(kids)]
            raise AssertionError("bad class count")
        v=tuple(map(rat,output))
        if v not in self.root_fibres:
            raise ValueError("output is not attainable")
        return emit(self.tree.root_key,v,rank)

    def rank(self, run):
        def take(key, node):
            t,s=key
            if not isinstance(node,list) or not node or type(node[0]) is not int:
                raise ValueError("invalid nested run")
            r=next((r for r in self.tree.rules(key) if r.ordinal==node[0]),None)
            if r is None:
                raise ValueError("rule is incompatible, absent, or zero weight")
            ks=self.tree.kids(t,r)
            if len(node)!=1+len(ks):
                raise ValueError("run has incompatible children")
            source=[take(k,u) for k,u in zip(ks,node[1:])]
            cs=tuple(a for a,j in source)
            signature,offset=self.lookup[key][r.ordinal,cs]
            j=0
            for child,(sig,k) in zip(ks,source):
                j=j*self.records[child][sig].count+k
            return signature,offset+j
        if not self.root_fibres:
            raise ValueError("no feasible positive-weight run")
        return take(self.tree.root_key,run)

def linear_push(M,H):
    parts=[tuple(dot(row,col) for col in zip(*H)) for row in M]
    return tuple(tuple(dot(row,col) for col in M) for row in parts)


def linear_pull(M,G):
    return linear_push(tuple(zip(*M)),G)


def matrix_of(r,arity):
    if arity==1:
        return r.table
    return tuple(tuple(x for row in mat for x in row) for mat in r.table)


def tensor_gram(A,B):
    return tuple(tuple(a*b for a in aa for b in bb)
                 for aa in A for bb in B)


@dataclass
class Moments:
    mass: F
    first: list
    second: list


def moments(tree):
    ins={};outs={}
    if not tree.live:
        return ins,outs
    for key in tree.upstream():
        t,s=key;d=tree.nodes[t].dim
        cur=Moments(F(0),list(zero(d)),square(d))
        for r in tree.rules(key):
            kids=[ins[k] for k in tree.kids(t,r)]
            ns=len(kids)
            cur.mass+=r.weight*prod(z.mass for z in kids)
            first=r.apply(tuple(z.first for z in kids))
            for i,w in enumerate(first):
                cur.first[i]+=r.weight*w
            if ns==0:
                sec=outer(first)
            else:
                H=kids[0].second if ns==1 else tensor_gram(kids[0].second,kids[1].second)
                sec=linear_push(matrix_of(r,ns),H)
            add_mat(cur.second,sec,r.weight)
        ins[key]=cur
    for key in tree.live:
        outs[key]=[F(0),square(tree.nodes[key[0]].dim)]
    outs[tree.root_key]=[F(1),[list(r) for r in unit(tree.nodes[tree.root].dim)]]
    for key in reversed(tree.upstream()):
        t,s=key; mass,G=outs[key]
        for r in tree.rules(key):
            ks=tree.kids(t,r)
            if not ks:
                continue
            M=matrix_of(r,len(ks));PG=linear_pull(M,G)
            if len(ks)==1:
                k=ks[0]
                outs[k][0]+=r.weight*mass
                add_mat(outs[k][1],PG,r.weight)
            else:
                l,rr=ks; A=ins[l];B=ins[rr];a,b=len(A.first),len(B.first)
                outs[l][0]+=r.weight*mass*B.mass
                outs[rr][0]+=r.weight*mass*A.mass
                left=tuple(tuple(sum(PG[i*b+j][ii*b+jj]*B.second[j][jj]
                                     for j in range(b) for jj in range(b))
                                 for ii in range(a)) for i in range(a))
                right=tuple(tuple(sum(PG[i*b+j][ii*b+jj]*A.second[i][ii]
                                     for i in range(a) for ii in range(a))
                                  for jj in range(b)) for j in range(b))
                add_mat(outs[l][1],left,r.weight)
                add_mat(outs[rr][1],right,r.weight)
    return ins,outs


def centered(tree,mu):
    nodes=[]
    for t,node in enumerate(tree.nodes):
        new=[]
        for r in node.rules:
            ns=len(node.children)
            if ns==0:
                table=r.table+(F(1),)
            elif ns==1:
                a=tree.nodes[node.children[0]].dim
                table=tuple(u+(F(0),) for u in r.table)+(zero(a)+(F(1),),)
            else:
                a,b=tuple(tree.nodes[k].dim for k in node.children)
                z=F(0)
                table=tuple(tuple(row+(z,) for row in mat)+(zero(b+1),)
                            for mat in r.table)
                table+=(tuple(zero(b+1) for _ in range(a))+(zero(b)+(F(1),),),)
            new.append(Rule(r.ordinal,r.state,r.child_states,table,r.weight))
        nodes.append(Node(node.dim+1,node.children,tuple(new)))
    n=tree.root; d=tree.nodes[n].dim; s=tree.root_key[1]
    new_table=tuple(e+(-v,) for e,v in zip(unit(d),mu))
    nodes.append(Node(d,(n,),(Rule(0,s,(s,),new_table,F(1)),)))
    return Tree(nodes,s)


def power4(k):
    return F(1 << (2*k)) if k>=0 else F(1,1 << (-2*k))


def shell(q):
    if q==0:
        return None
    if q<0:
        raise ArithmeticError("negative Gram norm")
    j=(q.numerator.bit_length()-q.denominator.bit_length())//2
    while q<power4(j):
        j-=1
    while q>=power4(j+1):
        j+=1
    return j


def qnorm(G,v):
    return dot(v,tuple(dot(row,v) for row in G))


def compress(atoms,G,tau):
    bands=defaultdict(list)
    for x,mass in atoms:
        j=shell(qnorm(G,x));b=bands[j]
        radius=None if j is None else tau*tau*power4(j)
        k=next((k for k,(seed,_,_) in enumerate(b)
                if radius is None or qnorm(G,sub(x,seed))<=radius),len(b))
        if k==len(b):
            b.append((x,mass,tuple(mass*v for v in x)))
        else:
            seed,w,q=b[k]
            b[k]=(seed,w+mass,tuple(u+mass*v for u,v in zip(q,x)))
    return [(tuple(a/w for a in q),w) for b in bands.values() for _,w,q in b]


def law_approx(tree,eps,*,center=True):
    eps=rat(eps)
    if not 0<eps<=1:
        raise ValueError("epsilon must be rational in (0,1]")
    if not tree.live:
        return {"law":[], "coupling_error_squared":None, "reference_energy":None}
    ins,outs=moments(tree)
    src=ins[tree.root_key]
    mu=tuple(x/src.mass for x in src.first)
    energy=sum(row[i] for i,row in enumerate(src.second))/src.mass
    if center:
        energy-=dot(mu,mu)
        tree=centered(tree,mu)
        ins,outs=moments(tree)
    length=len(tree.nodes)
    ceiling=isqrt(length)+(isqrt(length)**2<length)
    tau=eps/ceiling
    parts={};peak=0
    for k in tree.upstream():
        t,s=k
        def candidates():
            for r in tree.rules(k):
                children=tree.kids(t,r)
                for args in product(*(parts[a] for a in children)):
                    yield r.apply(tuple(v for v,w in args)),r.weight*prod(w for v,w in args)
        # Scaling a whole Gram by a positive constant preserves distances
        # absolutely but can change dyadic shells. We use exactly the
        # original conditional Gram to match the proof and deterministic fixtures.
        w,Q=outs[k]
        G=tuple(tuple(g/w for g in row) for row in Q)
        parts[k]=compress(candidates(),G,tau)
        peak=max(peak,len(parts[k]))
    grouped=defaultdict(F)
    inner_mass=ins[tree.root_key].mass
    for v,p in parts[tree.root_key]:
        x=tuple(a+b for a,b in zip(v,mu)) if center else v
        grouped[x]+=p/inner_mass
    new_energy=sum(p*dot(sub(z,mu),sub(z,mu)) if center else p*dot(z,z)
                   for z,p in grouped.items())
    delta=energy-new_energy
    if not (0<=delta<=eps*eps*energy):
        raise ArithmeticError("exact variance certificate not in promised range")
    return {"law":[{"value":x,"probability":p} for x,p in sorted(grouped.items())],
            "mean":mu, "coupling_error_squared":delta,
            "reference_energy":energy, "centered":center,
            "peak_classes_per_state":peak}


def encode(x):
    if isinstance(x,F):
        return str(x)
    raise TypeError(f"unsupported output {type(x)!r}")


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("exact","approx"))
    p.add_argument("model",help="finite-tree JSON path, or - to read stdin")
    p.add_argument("--epsilon",default="1/8")
    p.add_argument("--uncentered",action="store_true")
    g=p.add_mutually_exclusive_group()
    g.add_argument("--query-value",help="JSON vector to retrieve one run from")
    g.add_argument("--rank-run",help="JSON nested run to rank")
    p.add_argument("--index",type=int,default=0,help="zero-based rank for --query-value")
    a=p.parse_args(argv)
    try:
        if a.model=="-":
            inp=json.load(sys.stdin)
        else:
            with open(a.model,encoding="utf-8") as f:
                inp=json.load(f)
        g=Tree.read(inp)
        if a.mode=="approx":
            if a.query_value is not None or a.rank_run is not None:
                p.error("witness options require exact mode")
            out=law_approx(g,a.epsilon,center=not a.uncentered)
        else:
            z=Compiled(g)
            total_mass=sum(f.mass for f in z.root_fibres.values())
            out={"observations":[{"value":x,"count":f.count,
                       "mass":f.mass,"probability":f.mass/total_mass}
                       for x,f in sorted(z.root_fibres.items())],
                 "maximum_context_rank":z.maximum_context_rank}
            if a.query_value is not None:
                target=json.loads(a.query_value)
                out["witness"]=z.unrank(target,a.index)
            elif a.rank_run is not None:
                v,n=z.rank(json.loads(a.rank_run))
                out["rank"]={"value":v,"index":n}
        print(json.dumps(out,default=encode,sort_keys=True))
    except (ValueError,TypeError,KeyError,OSError,ArithmeticError) as e:
        p.error(str(e))


if __name__=="__main__":
    main()
