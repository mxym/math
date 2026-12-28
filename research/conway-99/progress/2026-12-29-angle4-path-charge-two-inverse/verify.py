from itertools import permutations
for q in permutations(range(4)):
 A={frozenset((q[i],q[i+1])) for i in range(3)}
 d=lambda i,j:23 if i==j else -5 if frozenset((i,j))in A else 2
 K=lambda a,b:sum(d(i,j)for i in a for j in b)
 t=q[::2];u=q[1::2]
 assert K(t,t)==K(u,u)==50 and K(t,u)==-13 and K(q,q)==74
 assert (74-68)//2==3
 assert 100-2*K(t,u)==126 and 68-2*3==62 and 126+62!=160
 assert [3-sum(i in a for a in A)for i in q]==[2,1,1,2]
 assert sorted(2-sum(frozenset((i,j))in A for j in t)for i in u)==[0,1]
 assert sorted(2-sum(frozenset((i,j))in A for j in u)for i in t)==[0,1]
assert [(a,b,c) for a in range(35)for b in range(35)for c in range(2) if a+b+4*c==34 and a-b-2*c==-22]==[(5,25,1),(6,28,0)]
assert [(a,b,c) for a in range(1,38)for b in range(38)for c in range(10) if a+b+4*c==37 and a-b-2*c==-33]==[(1,32,1),(2,35,0)]
assert 34+23-2*10==37 and 37+23-2*8==44
print('24 labeled paths, 126+62 != 160; two exact cost-34 and two pointed cost-37 patterns PASS')
