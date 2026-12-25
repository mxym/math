"""Only add actual ten-vertex tail restrictions to the published 50-site support model."""
from base import model as original

def model(m,t,e):
 if e<13:return
 x=2050-72*e;y=-44*m;z=54*m-72*t+4*m*m
 assert x*z!=y*y
 d=original(m,t,e)
 if d is None:return
 K,C,b=d;new=[];names=[]
 for key,c in zip(K,C):
    k,s,r,n=key;v=0;p=e-13
    if k=='o':
        a=r-2*n
        if (a and not 0<=3-s<=p)or(n and not 0<=4-s<=p):continue
        v=a*(3-s)+n*(4-s)
    new.append(c[:-1]+[v,c[-1]])
    names.append(key)
 return names,new,b[:-1]+[2*m*p,b[-1]]
