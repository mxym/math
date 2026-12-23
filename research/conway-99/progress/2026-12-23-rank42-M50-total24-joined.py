import ast,hashlib,json,sys
from pathlib import Path
old=Path(sys.argv.pop(1));src=old.read_text()
ast0=ast.parse(src)
node=next(n for n in ast.walk(ast0)if isinstance(n,ast.Call)and isinstance(n.func,ast.Name)and n.func.id=='exec' and n.args and isinstance(n.args[0],ast.Constant)and str(n.args[0].value).startswith('from collections import Counter'))
st=node.args[0].value
assert st.count(" le('res028C'")==1
st=st.replace(" le('res028C'"," # Low genuine flags are separated by their actual negative-double multiplicity.\n low3=add(col(('class',0,3,0)),prr(lambda s,h,i,j:int(s==1 and (typ[i]==(3,0) or typ[j]==(3,0)))))\n low4=add(col(('class',0,4,1)),prr(lambda s,h,i,j:int(s==1 and (typ[i]==(4,1) or typ[j]==(4,1)))))\n le('lowUnit',add(low3,cm(vr('ru'),2)),2*r)\n le('lowDouble',add(low4,cm(vr('ru',lambda a:min(a,2)),-1)))\n"+" le('res028C'")
st=st.replace("ub={'res028C':","ub={'lowUnit':2*r,'res028C':").replace("'mprice':3*r","'mprice':2*r").replace("'flagReserve':3*r","'flagReserve':2*r").replace("/9)+21*r","/9)+14*r")
node.args[0]=ast.Constant(st)
src=ast.unparse(ast0);i=src.index("OO = {")
src=src[:i]+"needle=\"exec(compile(pre+body,str(base_file),'exec'),globals())\"\nassert other.count(needle)==1\nother=other.replace(needle,\"pre=pre.replace('cap=3*r','cap=2*r').replace('f-21*r','f-14*r').replace('L=cc-21*r','L=cc-14*r');body=body.replace('cap=3*r','cap=2*r').replace('f-21*r','f-14*r').replace('L=cc-21*r','L=cc-14*r').replace('v=Cf-21*r','v=Cf-14*r');\"+needle)\n"+src[i:]
exec(compile(src,str(old),'exec'),globals())
