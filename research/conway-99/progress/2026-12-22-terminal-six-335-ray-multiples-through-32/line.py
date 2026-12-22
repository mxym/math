from itertools import product
from collections import Counter
def solve(k,s,role,need):
 H=list(range(s));pat=sorted({tuple(min((a*h+b)%7,(-a*h-b)%7)for h in H)for a,b in product(range(1,7),range(7))});sol=[];pro=Counter()
 for up,tp,vp in product(range(1+max(u for u,t,v in role)),range(max(0,2+max(t for u,t,v in role)-s)),range(1+max(v for u,t,v in role))):
  for q in range(1+s*max(u+v for u,t,v in role)//(s-4)):
   gp=k-s-up-tp-vp-q
   if (8*s+tp+2*up-2*gp)%5:continue
   R={tuple(p[i]-d for i,d in enumerate((up,tp+s-1,vp)))for p in role if p[0]>=up and p[1]>=tp+s-1 and p[2]>=vp}
   if not R:continue
   def go(ctx,marks,start):
    if len(marks)==q:
     if any(c not in R for c in ctx):return
     actual=[(u+up,t+tp+s-1,v+vp)for u,t,v in ctx]
     if not any(p in need for p in actual):return
     pro[(up,tp,vp,q,gp,tuple(sorted(actual)))]+=1;sol.append((up,tp,vp,q,gp,actual,marks));return
    for j in range(start,len(pat)):
     nxt=[tuple(v+(pat[j][h]==c)for v,c in zip(cnt,(0,1,3)))for h,cnt in enumerate(ctx)]
     if all(any(all(x<=y for x,y in zip(cc,rr))for rr in R)for cc in nxt):go(nxt,marks+[pat[j]],j)
   go([(0,0,0)]*s,[],0)
 print(k,s,'surv',len(sol),'patterns',len(pro),flush=True)
 return pro
for s in (5,6,7):
 pro=solve(32,s,[(0,4,0),(0,5,1),(1,6,0)],[(0,5,1)]+([(1,6,0)]if s>=6 else []))

 assert len(pro)==(1 if s==7 else 0)
 if s==7:assert next(iter(pro))==(1,0,0,0,24,tuple([(1,6,0)]*7))
