def run_receipt(mask,mode,exe,flag,ia=2,ib=5):
 import subprocess,tempfile, io, hashlib
 fp=io.BytesIO();data(mask,fp=fp);raw=fp.getvalue();fp.close()
 n=int.from_bytes(raw[:4],'little'); arr=np.frombuffer(raw,dtype=np.uint8,count=n*44,offset=1300).reshape(n,44);off=1300+44*n
 sd,form=struct.unpack_from('<qi',raw,off);E=np.frombuffer(raw,dtype='<i8',count=n*38,offset=off+12).reshape(n,38);di=E[:,-1]
 sel=(arr[:,:6]==ia).any(1)&(arr[:,:6]==ib).any(1); ids=np.flatnonzero(sel);tauword=data(mask,select=(ia,ib));assert tauword['Q']==1 and len(ids)==tauword['count']
 cur=(np.frombuffer(raw,dtype=np.uint8,offset=off+12+n*38*8,count=n)if flag else np.zeros(n,dtype=np.uint8))
 lo=int(ids[0]);hi=int(ids[-1])+1
 args=[exe,str(lo),str(hi),str(ia),str(ib),'-1','-1','0']+([str(mode),str(mode+1)]if flag else [])
 cp=subprocess.run(args,input=raw,stdout=subprocess.PIPE,check=True)
 count={};surv=[];hist=Counter();seen={}; sha=hashlib.sha256()
 for line in cp.stdout.decode().splitlines():
  l=line.split(' | ')[0];r=l.split();sha.update(l.encode()+b'\n')
  if r[-1]=='PSD_NO':x=int(r[1]);status='PSD_NO';assert di[x]<0;v=-1
  elif r[0]=='Z':assert flag and int(r[1])==mode;x=int(r[2]);v=-1;status=r[3];assert status in ('CURRENT_NO','NO_ORBIT') and di[x]>=0
  else:
   assert r[0]=='X' and r[-1]!='CUTOFF';j=2 if flag else 1
   if flag:assert int(r[1])==mode
   x=int(r[j]);assert int(r[j+1])==int(arr[x,43]);v=int(r[j+2]);assert di[x]>=0
   status=r[j+8];assert status in ('NO','WIT'),r
   if status=='WIT':surv.append(l)
  if x not in seen:seen[x]=[]
  assert (v,status) not in seen[x];seen[x].append((v,status));hist[status]+=1
 assert set(ids)==set(seen)
 for x in ids:
  q=int(arr[x,43]);u=int(cur[x]);rows=seen[x]
  if di[x]<0:assert rows==[(-1,'PSD_NO')];continue
  if not flag:
   expected=2 if form==3 and q==0 else 1
   assert sorted(v for v,s in rows)==list(range(expected))
  elif mode==0:
   if u:assert rows==[(-1,'CURRENT_NO')];continue
   assert len(rows)==(2 if q==0 else 1) and all(s in ('NO','WIT')for v,s in rows)
  else:
   if u:nr=1
   elif q==0:nr=7
   elif (q in (1,2,4))!=(form==1):nr=1
   else:nr=0
   if nr:assert len(rows)==nr and all(s in ('NO','WIT')for v,s in rows)
   else:assert rows==[(-1,'NO_ORBIT')]
 for z in surv:print('WITNESS',mask,mode,z,flush=True)
 print('COMPLETE',mask,mode,'det',tauword['det'],'tau',tauword['tau'],'scale',sd,'range',lo,hi,'words',len(ids),'hist',dict(hist),'sha256',sha.hexdigest(),flush=True)

if __name__=="__main__":
 import argparse,importlib.util,sys
 from collections import Counter
 import struct,numpy as np
 ap=argparse.ArgumentParser(description="Verify one Conway two-aligned M364 anchored-word stratum")
 ap.add_argument("--data",required=True,help="path to the appropriate unit or ternary grounded data module")
 ap.add_argument("--exe",required=True,help="path to the matching compiled search binary")
 ap.add_argument("--mask",type=int,required=True)
 ap.add_argument("--mode",type=int,choices=(0,1),default=0,help="ternary old radical: 0 zero, 1 nonzero")
 ap.add_argument("--ternary",action="store_true");ap.add_argument("--pair",nargs=2,type=int,default=(2,5))
 a=ap.parse_args();s=importlib.util.spec_from_file_location("wing_data",a.data);mod=importlib.util.module_from_spec(s);s.loader.exec_module(mod);data=mod.data
 run_receipt(a.mask,a.mode,a.exe,a.ternary,*a.pair)
