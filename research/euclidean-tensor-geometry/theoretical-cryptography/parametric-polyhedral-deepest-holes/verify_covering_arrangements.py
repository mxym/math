#!/usr/bin/env python3
"""Exact planar arrangement vertices and a non-EQP covering-radius family."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd


def canon(a,b,c):
    if not a and not b:
        return None
    d=gcd(a,b,c)
    s=1 if a>0 or (not a and b>0) else -1
    return (s*a//d,s*b//d,s*c//d)


def ar_vertices(rows,sites):
    forms=[(a,b,a*x+b*y) for a,b in rows for x,y in sites]
    lines={(1,0,0),(1,0,1),(0,1,0),(0,1,1)}
    for (a,b,c),(aa,bb,cc) in combinations(forms,2):
        w=canon(a-aa,b-bb,c-cc)
        if w is not None:
            lines.add(w)
    points=set()
    for (a,b,c),(d,e,f) in combinations(sorted(lines),2):
        det=a*e-b*d
        if det:
            x=Q(c*e-b*f,det)
            y=Q(a*f-c*d,det)
            if 0<=x<=1 and 0<=y<=1:
                points.add((x,y))
    return points,len(lines)


def eval_near(y,rows,sites):
    return min(max(a*(y[0]-x)+b*(y[1]-z) for a,b in rows) for x,z in sites)


def grid_denominator(rows):
    normals={(1,0),(0,1)}
    normals.update((a-c,b-d) for (a,b),(c,d) in combinations(rows,2))
    delta=1
    for (a,b),(c,d) in combinations(sorted(normals),2):
        det=a*d-b*c
        if det:
            delta*=det*det
    return delta


def run():
    sites=list(product((0,1),repeat=2))
    cases=vertices=lines=denominators=0
    shapes={(t,t+1) for t in range(2,31)}
    shapes.update([(2,2),(6,9),(13,13),(14,21),(27,29),(31,45),(49,73)])
    for a,b in sorted(shapes):
        rows=[(a,0),(-a,0),(0,a),(0,-a),(b,b),(-b,-b)]
        pts,no=ar_vertices(rows,sites)
        D=grid_denominator(rows)
        assert all((x*D).denominator==(y*D).denominator==1 for x,y in pts)
        exact=max(eval_near(z,rows,sites) for z in pts)
        R=Q(2*a*b,a+2*b)
        assert exact==R<a
        u=Q(a,a+2*b)
        assert (u,u) in pts and eval_near((u,u),rows,sites)==exact
        # A site outside the four corners has an integer coordinate
        # outside [0,1], and therefore cannot improve the covering
        # claim at the chosen deepest hole.
        assert all(max(q*(u-x)+r*(u-y) for q,r in rows)>=R
                   for x,y in product(range(-3,5),repeat=2))
        assert (exact*D).denominator==1
        cases+=1
        vertices+=len(pts)
        lines+=no
        denominators+=1

    # The denominator 3t+2 has a genuine non-cancelled pole.
    pole=-Q(2,3)
    assert 3*pole+2==0 and 2*pole*(pole+1)!=0
    print("exact covering panels, arrangement lines, vertices, polynomial grids:",
          cases,lines,vertices,denominators)


if __name__=="__main__":
    run()
