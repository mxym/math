import json,subprocess,sys,hashlib,zlib,base64,time
from collections import Counter
import os
here=os.path.dirname(os.path.abspath(__file__))
JS=open(os.path.join(here,'2026-12-20-rank38-six-prism-low-star-kernel.js')).read().replace('process.argv[2]','process.argv[1]',1)
DB=open(os.path.join(here,'2026-12-20-rank38-six-prism-necessary-edge-types.json')).read()
db=json.loads(DB);lane=int(sys.argv[1]);L=int(sys.argv[2])
alljobs=[(c,j) for c in db for j in range(c['num'])]
for serial,(c,j) in enumerate(alljobs):
 if serial%L!=lane or (len(sys.argv)>3 and c['k']!=sys.argv[3]) or (len(sys.argv)>4 and j!=int(sys.argv[4])):continue
 y=c['third'][j];params=dict(words=[c['x'],c['y'],y],edges=[[0,1]],looseReal=True,fastProof=True,forward=True);print('SBEGIN',c['k'],j,c['num'],y,flush=True);start=time.time()
 cp=subprocess.Popen(['node','-e',JS,json.dumps(params)],stdout=subprocess.PIPE,text=True)
 ct=Counter();bad=[];eh=hashlib.sha256();proof=Counter();t=0;total=None
 for l in cp.stdout:
  if l.startswith('TERM'):
   _,r,ps,ws,mt,f,h,z=l.split();r,f,h,z=map(int,(r,f,h,z));ps=list(map(int,ps.split(',')));ws=list(map(int,ws.split(',')));mt=list(map(int,mt.split(',')));bs=[-1]*10
   for p,w in zip(ps,ws):bs[p]=w
   assert min(bs)>=0
   eh.update(bytes([r]+mt+[w//256 for w in bs]+[w%256 for w in bs]));ct[r]+=1;t+=1
   if f==-2:proof['missing_contact_pair']+=1
   elif f>=0 and f<50:proof['full_bank_size']+=1
   elif f>=0 and z>0:proof['full_bank_pair']+=1
   else:bad.append([r,bs,mt,f,h,z])
   if t%50000==0:print('SMID',c['k'],j,t,dict(ct),len(bad),flush=True)
  elif l.startswith('TOTAL'):total=json.loads(l.split(' ',1)[1])
 assert cp.wait()==0 and total is not None and t==total.get('pass',0)
 print('SRESULT',json.dumps(dict(pair=c['k'],third=j,word=y,rank=dict(ct),proof=dict(proof),unresolved=bad,total=total,b2hash='sha256:'+eh.hexdigest(),seconds=round(time.time()-start)),separators=(',',':')),flush=True)
