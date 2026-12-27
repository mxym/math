#!/usr/bin/env python3
"""Exact-root banking in the three exterior 125-star census; standard library."""
from itertools import combinations as C, permutations
from collections import Counter
from functools import lru_cache
BOARDS=[["T1",5,[58240,200064,8656512,9964288,18889728,21581824,7766016,2055,4107,1037,534,154,308,17,33,65,34,66,68,40,72,80,96,12,48]],["T1",6,[58240,200064,8656512,9964288,18889728,21581824,7766016,4103,1035,2061,278,538,180,17,33,65,34,66,68,40,72,80,96,12,48]],["T1",11,[58240,73088,8783488,9964288,19411968,21125120,7700480,2055,4107,1037,534,170,306,17,33,65,66,36,68,24,72,80,96,12,48]],["T1",14,[58240,73088,8783488,18352896,11023360,21125120,7700480,2055,4107,1037,534,170,306,17,33,65,66,36,68,24,72,80,96,20,40]],["T2",0,[58240,200064,8656512,17308416,11545600,22106112,7241728,2055,4107,1037,534,154,300,17,33,65,34,66,68,72,48,80,96,20,40]],["T2",9,[58240,200064,8656512,18352896,18889728,13193216,7766016,4103,1035,2061,278,538,180,17,33,65,34,66,68,40,72,80,96,36,24]],["T2",16,[58240,8457600,16914048,10224384,2374656,21518336,7569408,2055,1035,4109,278,178,564,17,33,65,66,68,24,40,72,80,96,10,36]],["T2",18,[58240,8457600,16914048,10224384,2374656,21518336,7569408,4103,1035,2061,278,562,180,17,33,65,66,68,24,40,72,80,96,10,36]],["T3",0,[58240,200064,12588672,17566464,19934208,5591040,11177984,4103,1035,2061,278,538,228,17,33,65,34,66,40,72,48,80,36,68,24]],["T3",1,[58240,4263296,8525440,17566464,5518336,27285504,3899392,4103,1035,2061,278,554,180,17,33,65,66,68,24,72,80,96,18,36,40]],["T3",2,[58240,4263296,8525440,17046272,6038528,19548160,11636736,4103,1035,2061,278,554,204,17,33,65,66,36,24,48,80,96,18,68,40]],["T3",4,[58240,4263296,8525440,17566464,5518336,20072448,11112448,4103,1035,2061,278,554,212,17,33,65,66,36,24,72,48,96,18,68,40]],["T3",5,[4205440,8410496,16877184,17695488,5381120,10786816,3760128,2055,4107,1037,534,177,306,65,66,36,68,24,40,72,80,96,17,34,12]],["T3",6,[4205440,8410496,16877184,17695488,5381120,10786816,3760128,4103,2059,1037,534,305,178,65,66,36,68,24,40,72,80,96,17,34,12]],["T3",7,[4205440,8410496,16877184,9306880,17964032,6592512,3760128,2055,4107,1037,534,177,306,65,66,36,68,24,40,72,80,96,33,10,20]],["T3",8,[58240,4263296,8783488,21500672,9452544,19027968,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,10,20,40]],["T3",9,[58240,4263296,8783488,25694976,17841152,6445056,4030464,2055,1035,4109,278,178,568,17,33,65,66,36,68,72,80,96,34,12,24]],["T3",10,[58240,4263296,8783488,25694976,17841152,6445056,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,34,12,24]],["T3",11,[26496,4295040,8526464,21239040,9995776,19412992,3620864,1031,4107,2069,153,550,300,33,65,18,66,68,72,48,80,96,10,20,40]],["T3",12,[4219776,8426880,16849536,4590848,9965056,19542016,3522560,1031,523,277,154,4124,2086,33,65,66,68,40,72,48,80,96,9,18,36]],["T3",13,[4219776,8426880,16849536,4590848,9965056,19542016,3522560,1031,2059,4117,154,284,550,33,65,66,68,40,72,48,80,96,9,18,36]],["T3",16,[4205440,8410496,17007232,5014784,17833472,10819584,3825664,4103,2059,1045,538,305,178,65,66,12,36,68,40,72,80,96,9,34,20]],["T3",18,[4219776,8488320,17173120,4855040,9444864,18921472,4014080,2055,4107,1045,538,180,312,33,65,34,66,12,68,72,80,96,9,18,36]]]
TRIPLES=[[12,[5537994,8560980,29885537]],[14,[12812369,17178850,30425132]],[14,[13141073,17178850,30425132]],[15,[4368460,13648482,25362769]],[15,[5382754,12634188,25362769]],[17,[4858196,10511434,30408929]],[17,[4858196,16958538,30408929]],[17,[10511434,16990548,30408929]],[18,[5775564,12869682,21135969]],[18,[5775564,12869682,25330017]]]
def ids(m):return [i for i in range(m.bit_length())if m>>i&1]
def mask(a):return sum(1<<i for i in a)
def board_check():
 hubs=[]
 for i,t in TRIPLES:
  sig,typ,A=BOARDS[i]
  pset=127
  for m in t:pset&=m
  if not pset:continue
  assert pset.bit_count()==1
  p=ids(pset)[0]
  C0=A[p]; assert len(ids(C0))==6 and all(not (A[j]&~127) for j in ids(C0))
  assert all((A[v]&127).bit_count()==2 for v in ids(C0))
  assert all((C0&A[q]).bit_count()==1 for q in range(7) if q!=p)
  assert all((m&C0).bit_count()==1 for m in t)
  F=A[:]
  for m in t:
   F=[rk|((m>>j&1)<<len(F)) for j,rk in enumerate(F)]+[m]
  vals=[2*(1 if j<7 else -1 if j<25 else 0)-3*(j<7 or j>=25)-1+(a&127).bit_count()+(a>>25).bit_count()for j,a in enumerate(F)]
  pos={j for j in range(28)if vals[j]>0}
  assert vals.count(1)==7 and sum(z*(z+1)//2 for z in vals)==7
  assert pos&set(range(7))=={p} and pos<set(range(25))
  assert not any(F[j]>>k&1 for j,k in C(pos,2))
  assert all(sum(m>>q&1 for m in t)==(3 if q==p else 1) for q in range(7))
  hubs.append((sig,typ))
 assert Counter(hubs)=={('T3',5):1,('T3',8):2,('T3',10):3}
 print('ten strong triples; six hubs:',Counter(hubs))
def deck(p,L,H,B):
 return tuple(sorted([mask((p,a,b))for a,b in C(L,2)]+[mask((p,a,b,c))for(a,b),c in zip(C(H,2),B)]))
allset=set(range(10));root=deck(0,(1,2,3),(4,5,6),(7,8,9))
@lru_cache(None)
def meet(d,p):return tuple(x for x in d if x>>p&1)
def opts(i):
 rem=allset-{i};out=[]
 for L in C(sorted(rem),3):
  rem2=rem-set(L)
  for H in C(sorted(rem2),3):
   for B in permutations(sorted(rem2-set(H))):
    d=deck(i,L,H,B)
    if meet(d,0)==meet(root,i):out.append(d)
 return out
def can_match(R,D,S):
 freq=Counter(i for a in S for i in ids(a)); cp=Counter(e for a in S for e in C(ids(a),2))
 low=[set.union(*[set(ids(a)) for a in d if a.bit_count()==3])-{p} for p,d in zip(R,D)]
 def go(left,edges):
  if not left:
   used={q for e in edges for q in e}
   need=[6+int(i in used)-freq[i] for i in range(10)]
   if min(need)<0 or sum(need)<2*(21-len(S)):return False
   return all(cp[e]==1 or (cp[e]==0 and all(need[i]>0 for i in e)) for e in edges)
  p,*tail=left
  if freq[p]<=6 and go(tail,edges):return True
  for q in tail:
   e=(p,q)
   if cp[e]<=1 and all(p in l or q in l for l in low) and go([z for z in tail if z!=q],edges+[e]):return True
  return False
 return go(sorted(allset-set(R)),[])
def main():
 board_check()
 can=[[]]+[opts(i)for i in range(1,10)]
 cnt=Counter();left=0
 def go(R,D,S):
  nonlocal left
  cnt[len(R)]+=1
  if len(R)==4:
   if can_match(R,D,S):left+=1
  for k in range(R[-1]+1,10):
   for col in can[k]:
    if not all(meet(col,r)==meet(d,k) for r,d in zip(R,D)):continue
    if any(x!=a and (x&a).bit_count()>2 for x in col for a in S):continue
    ss=S|set(col)
    if len(ss)>21:continue
    if max(Counter(i for a in ss for i in ids(a)).values())>7:continue
    if max(Counter(e for a in ss for e in C(ids(a),2)).values())>2:continue
    go(R+[k],D+[col],ss)
 go([0],[root],set(root))
 print('normalized hub footprints:',dict(cnt),'viable four-root matching choices:',left)
 assert cnt=={1:1,2:591,3:684,4:24} and left==0
 print('PASS: at most three hub sources per entire physical 131')
if __name__=='__main__':main()
