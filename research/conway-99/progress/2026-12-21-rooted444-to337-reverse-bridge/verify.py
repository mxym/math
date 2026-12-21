from itertools import combinations,permutations
mate=[4,5,6,7,0,1,2,3,9,8,11,10,13,12]
ax=[0,1,2,3,0,1,2,3,4,4,5,5,6,6]
V=[(i,j)for i,j in combinations(range(14),2)if mate[i]!=j]
label={e:i for i,e in enumerate(V)}
masks=[set(e)for e in V]
B=set(range(8,14))
neg=[int((i<4 and j>=8) or (5<=i<=7 and j>=8 and ax[j]-3==i-4)
         or (i==4 and 5<=j<=7) or (i>=8 and j>=8 and i%2==j%2))
     for i,j in V]
assert sum(neg)==39
assert [sum(neg[j]for j,e in enumerate(V)if i in e)for i in range(14)]==[6]*4+[3]*4+[7]*6
E={(i,j)for i,j in combinations(range(84),2)if not (
    masks[i]|masks[j] <= B and not masks[i]&masks[j] and len({ax[s]for s in masks[i]|masks[j]})==3)}
perms=[]
for a in permutations(range(1,4)):
    for sw in (0,1):
        p=list(range(14))
        for i,j in enumerate(a,1):
            p[i]=j;p[i+4]=j+4
            for k in (0,1):p[8+2*(i-1)+k]=8+2*(j-1)+(k^sw)
        perms.append([label[tuple(sorted((p[i],p[j])))]for i,j in V])
orbits=[]
while E:
    i,j=min(E)
    orbit={tuple(sorted((q[i],q[j])))for q in perms}
    assert orbit<=E
    E-=orbit;orbits.append(orbit)
assert len(orbits)==368
half=[14,16,29,45,55,58,64,72,76,78,80,87,91,92,93,99,102,113,116,121,130,139,152,153,158,164,168,173,179,184,193,198,222,226,228,239,240,244,249,252,255,261,270,274,275,286,290,295,300,301,303,305,317,322,332,333,339,351,352,364]
full=[1,6,26,40,47,54,60,67,119,122,129,138,142,155,187,200,207,214,260,262,285,292,297,321,325,338,348,365]
F=[[0]*84 for _ in range(84)]
for w,ids in [(1,half),(2,full)]:
    for k in ids:
        for i,j in orbits[k]:F[i][j]=F[j][i]=w
for i,e in enumerate(V):
    assert sum(F[i])==24
    assert sum(F[i][j]*neg[j]for j in range(84))==2*((4 if neg[i] else 8)-sum(4<=s<8 for s in e))
    for s in range(14):
        assert sum(F[i][j]for j,w in enumerate(V)if s in w)==2*(2-int(s in e)-int(mate[s]in e))
Q=[I for I in combinations([j for j,e in enumerate(V)if set(e)<=B],3)
   if set().union(*(masks[j]for j in I))==B]
assert len(Q)==8 and all(F[i][j]==0 for I in Q for i,j in combinations(I,2))