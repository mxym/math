from itertools import combinations
# The fifteen unresolved labeled partitions (4,4,4) in the independently
# verified native two-word atlas f37ea2..., prices.json SHA256
# 09b6cb08c31646f5a3db95bc02231741decf25f32ad4d67ffa49cb2ef41af00a.
data=['0 0','0 10430979146022720012','0 108192772028104704','0 1731084352449675264','0 180320596840788736','0 1844333778453921792','0 2885129549356577536','0 3068259398399931136','0 540960755716440000','0 6402816','0 8655372090983563200','0 9196332846636072960','1 11089670759205417758','1 9250393634721234974','2 11152808977013861022']
import json,sys
if len(sys.argv)>1:assert set(data)=={g for g,z in json.load(open(sys.argv[1]))['444'].items()if z is None}
uniq=[];alltypes=[]
for key in data:
 a,b=map(int,key.split());G=(a<<64)+b
 def ed(i,j):
  i,j=sorted((i,j));return G>>(j*(j-1)//2+i)&1
 def kind(L):
  m=sum(ed(i,j)for i,j in combinations(L,2))
  t=sum(ed(i,j)*ed(i,k)*ed(j,k)for i,j,k in combinations(L,3))
  if m==0:return '0'
  if m==8:return 'C'
  assert m==16;return 'K' if t else 'B'
 t=''.join(kind(set(range(12))-set(range(4*i,4*i+4)))for i in range(3))
 if t.count('B')>=2:
  alltypes.append(t)
  if '0' not in t:
   left=[0]+[i for i in range(1,12)if not ed(0,i)];assert len(left)==6
   assert all(ed(i,j)==((i in left)!=(j in left))for i,j in combinations(range(12),2))
   assert [sum(j//4==i for j in left)for i in range(3)]==[2,2,2]
   uniq.append(key)
assert sorted(alltypes)==sorted(('0BB','B0B','BB0','BBB')) and uniq==['1 11089670759205417758']
assert all(64*m*m>25*(8*m+2*m*(m-1)) for m in range(11,100))
print('PASS three diagrams with empty eight, one balanced marked K6,6, no other K4,4 pairs overlapping in four')

