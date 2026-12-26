from pathlib import Path
import json,sys,itertools
from math import comb
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement
import numpy as np
six=Path(sys.argv[1])/'verify.py';old=Path(sys.argv[2])/'verify.py'
hhsrc=old.read_text().rsplit("if __name__=='__main__':",1)[0];ss=six.read_text().rsplit("if __name__=='__main__':",1)[0];base={};exec(hhsrc,base);wbase={};exec(ss.replace('for e in range(n*(27+n)//18+1):','for e in [117]:'),wbase)
mo=[(e,1,m,c)for e,m,c,_ in wbase['both'](35,7,1,64)if wbase['walkcut'](35,7,e,1,m,c)];st,Mix=base['apply'](mo,base['wipt']())
from collections import Counter
import base64,zlib,json,itertools
def screen(row,silent):
 e,t,M,c,h,p=row;D,N,G,w,V,W,bd=p;d=dict(zip(D,N));H=(M-2*e-6*t)//2-4*c-sum(abs(a-D[j])*G[i][j]for i,a in enumerate(D)for j in range(i))//2
 B=[sum(max(D[j]-dd,0)*G[i][j]for j in range(len(D)))for i,dd in enumerate(D)]
 # unrestricted active parity capacity: need enough defects or preexisting upward neighbours plus triangle exceptions.
 # each actual triangle incidence may rescue an odd coordinate; sites of degree>=8 need di-7 incidences per site (must-cover).
 od=[i for i in range(len(D))if D[i]%2];un=sum(max(n*(dd-7),0)for dd,n in zip(D,N)if dd%2==0)
 req=sum(max(N[i]-B[i],0)for i in od)-silent-(3*t-un); 
 return req-2*H

from itertools import product
rad=[tuple(t) for a in range(5) for b in range(2) for c in range(3) for l in range(2) for f in range(2) for t in [(a,b,c,l,f,34-a-b-c-l-f)] if sum(x*n for x,n in zip([8,16,10,18,12,6],t))==212]
assert rad==[(0,0,2,0,0,32),(1,0,0,0,1,32),(2,0,1,0,0,31),(4,0,0,0,0,30)]
# budgets follow directly since 34*6=204 and only eight residual units are available.
silent=[1+sum(n for n,d in zip(t,[8,16,10,18,12,6])if d%8==0)for t in rad]
assert silent==[1,2,3,5]
assert [len(mo),st['short_hist'],st['walk_hist'],st['edge_mix'],len(Mix)]==[173,168,125,508,350]
for sig in silent:
 drops=[screen(row,sig)for row in Mix]
 print(sig,min(drops),max(drops),len([u for u in drops if u<=0]));assert min(drops)>0
print('PASS selected physical E=C212 u34 m1 rankK7 excludes entire 117-edge one-triangle layer')
