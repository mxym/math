from tailmod import *
def shapes():
 # A and B have one full edge, L0 to R0 in both, R0 of B sees R0 of A and one of A L0/L1. Also R0 of A sees R0 of B and one of B L0/L1
 s=(2,0);I=(0,1,3);f=3
 for dummy,S,pos,T,A,k in emit(s,f,(0,1)):
  if dummy:continue
  p=pos.copy()
  S=S+[T[3]];p.append(len(S)-1)
  for r in (0,1):
   for z in (0,1):
    # degree on all six vs reverse R0 pinned, including no extra R0-to-fulls.
    for g in range(16):
     A0=[[0]*len(S)for x in S];E=[(0,3),(p[0],p[2]),(3,p[2]),(r,p[2]),(3,p[z])]
     for h0,(aa,b) in enumerate(product((4,5),p[:2])):
      if g>>h0&1:E.append((aa,b))
     for a,b in E:A0[a][b]=A0[b][a]=1
     if any(S[a]&S[b] for a,b in E):continue
     if any(dot(A0[a],A0[b])>2-A0[a][b] for a,b in combinations(range(len(S)),2)):continue
     yield (r,z,g),S,p,T,A0,k
  return
