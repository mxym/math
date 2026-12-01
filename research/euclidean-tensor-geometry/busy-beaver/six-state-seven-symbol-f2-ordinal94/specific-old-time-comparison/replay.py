"""Literal finite checkpoints for the supplement. Python 3; no third-party packages."""
from pathlib import Path
new = Path(__file__).with_name('new-machine.txt').read_text().strip()
old = Path(__file__).with_name('old-machine.txt').read_text().strip()
def decode(s):
    rows=s.split('_'); assert len(rows)==6 and all(len(x)==21 for x in rows)
    return {(chr(65+i),b):x[3*b:3*b+3] for i,x in enumerate(rows) for b in range(7)}
new,old=decode(new),decode(old)
assert [k for k in old if old[k]!=new[k]]==[('F',2)]
assert (old['F',2],new['F',2])==('4RF','5LE')
assert [(q,b) for (q,b),ins in old.items() if ins.startswith('0')]==[('E',3)]
assert old['A',2]==new['A',2]=='1RZ'
def run(T,checks,pivot):
    ones={};q='A';h=0;f2=[];writes0=[]
    for tick in range(1,max(checks)+1):
        cell=ones.get(h,0);ins=T[q,cell];assert ins!='---'
        if (q,cell)==('F',2):f2.append(tick)
        w,d,q=ins;assert q!='Z'
        if w=='0':
            ones.pop(h,None)
            if tick>pivot:writes0.append(tick)
        else:ones[h]=int(w)
        h+=(1 if d=='R' else -1)
        if tick in checks:
            lo,hi=min(ones),max(ones)
            L=''.join(str(ones.get(j,0)) for j in range(lo,h))
            R=''.join(str(ones.get(j,0)) for j in range(h,hi+1))
            assert (q,L,R)==checks[tick],tick
    assert f2==[2241] and not writes0,(f2,writes0)
Cleft='5'+'3'*31+'2'
run(old,{4178:('E','','0'+'5'*74+'1'+'6'*13+'42252'),
         28342:('A',Cleft,'1'+'6141'*74+'61'*11+'42252')},4178)
run(new,{5997:('E','','0'+'5'*93+'1'+'6'*11+'45111150252'),
         40718:('A',Cleft,'1'+'6141'*93+'61'*9+'45111150252')},5997)
print('Actual blank starts checked: old 4,178 / 28,342; new 5,997 / 40,718.')
print('Sole table change F2 at tick 2,241; no F2 or zero-write after either checked pivot.')
