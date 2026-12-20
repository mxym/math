"""Check every designated pair of wings, with no rank test and no search limit."""
from pathlib import Path
import subprocess
here=Path(__file__).parent
src=here/'join.cpp'
binary=(here/'join').resolve()
subprocess.run(['g++','-O3','-std=c++17',str(src),'-o',str(binary)],check=True)
cases=(here/'cases.tsv').read_text().splitlines()
assert len(cases)==len(set(c[4:] for c in cases))==31
total=[0]*4
for l in cases:
    o,row=l.split(' ',1)
    assert sorted(o)==list('012') and int(row.split()[2])==3
    # 2 wings; unlimited; explicit processing order; NO RANK.
    out=subprocess.check_output([str(binary),'2','0',o,'0'],input=row+'\n',text=True).strip()
    fields=out.split()
    assert fields[0]=='NO' and fields[1:11]==row.split() and fields[11]=='|'
    layers=[tuple(map(int,x.split(':'))) for x in fields[12:]]
    assert len(layers)==2 and not any(layers[1][1:]) # No completed second wing even before rank.
    total[0]+=layers[0][0]; total[1]+=layers[0][1]; total[2]+=layers[1][0]; total[3]+=layers[1][1]
    print(o,out,flush=True)
print('physically closed',len(cases),'total',*total)
