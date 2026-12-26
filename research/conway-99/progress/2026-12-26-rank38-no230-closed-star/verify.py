"""Rank38 fourth entry without true 230, allowing 228. Exact scalar certificate; no optimizer needed."""
import base64,gzip,hashlib,json,math,sys
from fractions import Fraction as F
from pathlib import Path
def cone(files,used=None):
    z,base,tar,joint,eight=map(Path,files)
    s=eight.read_bytes();assert hashlib.sha256(s).hexdigest()=='801971cc5c818dff0ca4cb49afa181cc0e4e8d3a8141b01fdc0ce5f11776a85e'
    mark='    for fullkey,pf in certs.items():'
    code=s.decode();assert code.count(mark)==1
    ctx={};exec(code.replace(mark,'    return locals()\n'+mark),ctx)
    t=ctx['verify'](z.read_bytes(),base.read_bytes(),tar.read_bytes(),joint.read_bytes(),{})
    R,K,ar,D,b,vs,o,B,g,L24,S,atoms,fan,jrows,old=(t[k]for k in ('R','K','ar','D','b','vs','o','B','g','L24','S','atoms','fan','jrows','old'))
    for q,w in fan.items():
        if used is None or 'fan/'+q in used:(R if q.startswith('i:')else K)['fan/'+q]=atoms(w)
    for key,(w,*_) in jrows.items():
        if key.startswith('allfourth/') and (used is None or key in used):R[key]=atoms(w)
    for proof in old:
        for lab,w,_ in proof['i']:
            if lab[0]=='cone':
                key='cone/'+json.dumps(lab[1],separators=(',',':'))
                if used is None or key in used:R[key]=atoms(w)
    for k,v in vs.items():
        if k[0]in('a','x','c','cx','obl')or isinstance(k[0],tuple)or (k[0]=='t'and k[1]in(3,5,6,8))or k==('b',5):K['abs/'+repr(k)]=v
    K['absence230']=ar['U230']
    R['mixed024']=L24-g+1386*o-b[4]
    for k in range(1,9):
        R['copos'+str(k)]=344*ar['U228']+b[3]+2*b[4]-56*k*D+4158*math.comb(k+1,2)*o
    M=344*ar['U228'];I=2*t['H']-M
    return R,K,{'U228max':-M,'I020':I,'stars':10*I+16*D},o
if __name__=='__main__':
    cs=json.loads(gzip.decompress(base64.b64decode(Path(__file__).with_name('certificates.b64').read_bytes())))
    assert sorted(c['form'] for c in cs)==['I020','U228max','stars']
    R,K,targets,o=cone(sys.argv[1:],{k for c in cs for _,k,_ in c['rows']})
    for case in cs:
        t=targets[case['form']];val=F(case['value']);tot=val*o
        for kind,k,w in case['rows']:
            w=F(w);assert kind in ('e','i') and (kind=='e' or w>=0)
            tot+=w*(K if kind=='e' else R)[k]
        assert tot==t and len(t)==221
        assert val>{'U228max':-292,'I020':10949,'stars':113733}[case['form']]
        print('PASS',case['form'],val,len(case['rows']),'rows, all',len(t),'coordinates')
