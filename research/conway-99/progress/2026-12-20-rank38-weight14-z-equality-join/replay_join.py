import subprocess,sys,tempfile
from pathlib import Path
TYPE=(0,1,2,3,6,7,8,9)
ID=(1379,1398,1440,1473,1475,1541,1592,1734,1930,2014,2018,2272,2298,2341)
def parse(s):
    rows={}
    for line in s.splitlines():
        if not line.strip():continue
        z=line.split(); assert len(z)==11 and z[5]=='leaves' and z[7]=='gram' and z[9]=='depth',line
        i,a,st,n,t,l,h,d=map(int,(z[0],z[1],z[2],z[3],z[4],z[6],z[8],z[10]))
        assert st==0 and (i,a)not in rows,line
        rows[i,a]=(n,t,l,h,d)
    assert set(rows)=={(i,a)for i in TYPE for a in ID}
    assert tuple(sum(v[j]for v in rows.values())for j in range(4))==(6139467,4338116957,45210,160807)
    assert max(v[4]for v in rows.values())==4
    return rows
def main():
    expected=parse(Path('join-receipts.txt').read_text())
    if '--check-table' in sys.argv:print('112 saved terminal receipts verified; no search rerun');return
    subprocess.run([sys.executable,'double14_zrobust_replay.py'],check=True)
    with tempfile.TemporaryDirectory()as td:
        exe=str(Path(td)/'join')
        subprocess.run(['g++','-O3','-std=c++17','double14_zgram.cpp','-o',exe],check=True)
        src=[]
        for lo,hi,limit in [(0,3,500000),(3,4,5000000),(6,8,5000000),(8,10,5000000)]:
            p=subprocess.run([exe,str(limit),str(lo),str(hi)],check=True,text=True,stdout=subprocess.PIPE)
            src.extend(p.stdout.splitlines())
        assert parse('\n'.join(src))==expected
    print('all 112 relative domains exhausted; no cutoff')
if __name__=='__main__':main()
