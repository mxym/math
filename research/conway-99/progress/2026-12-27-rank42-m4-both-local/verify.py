from pathlib import Path
import ast,base64,zlib,json,numpy as np
from tpl import templates
from columns import cone
def main():
 ps=json.loads((Path(__file__).parent/'prices.json').read_text());d=list(templates())
 assert len(d)==20 and set(ps)==set(map(str,range(20)))
 count=0;mm=[]
 for i,(k,dat) in enumerate(d):
  A,b=cone(k,dat);y=np.zeros(len(b),np.int64)
  for j,v in ast.literal_eval(zlib.decompress(base64.b64decode(ps[str(i)])).decode()):
   assert type(j)is int and 0<=j<len(y)and not y[j]and type(v)is int and 0<abs(v)<10**12;y[j]=v
  assert len(b)*int(max(abs(y)))*max(int(abs(A).max()),int(max(abs(b))))<2**62
  assert np.min(A.T@y)>=0 and y@b<0;count+=A.shape[1];mm.append(int(-y@b))
 print('PASS both b local: all 20 templates, columns',count,'min strict',min(mm))
if __name__=='__main__':main()
