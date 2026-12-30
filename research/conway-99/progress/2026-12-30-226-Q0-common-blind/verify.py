from math import comb
def cap(s,e):
 q=s-16;n=2*s*s-47*s+362-14*e
 for t in range(1,12):
  low=(20+4*q)*t-2*t*t-11*q
  if low>n:return t-1
  if low==n:return t
assert cap(14,4)==3 and cap(15,5)==2 and cap(16,6)==2
# For the top norm32-axis layer every record includes >=1 blind; at most 2 can be omitted.
for d in range(1,68):
 t=max(1,d-2)
 assert (5*d)//t<=15 and (6*d)//t<=18
print('14/4,15/5,16/6 omitted blinds: 3,2,2; 16/6 unmarked/marked = 15/18')
