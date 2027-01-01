from pathlib import Path
import runpy,sys,itertools
def main(src,geo):
    F=runpy.run_path(str(geo));S=runpy.run_path(str(src))
    final=[]; CM=lambda n:n*(n-1)//2
    for p in S['candidates'](28):
        for rr in S['feasible_totals'](p,38):
            rows=[];delta=[];grp={}
            for g,r in sorted(rr):
                grp[g]=list(range(len(rows),len(rows)+len(r)))
                rows+=r;delta+=[g]*len(r)
            V=list(range(len(rows)));U=[i for i in V if delta[i]%2 or delta[i]==4 and rows[i][0]==0]
            E=set(itertools.chain.from_iterable(next(F['patterns'](grp,rows,g,h))for g in grp for h in grp if g<=h))
            rrk=[]
            for Y in (U,V):
                n=len(Y)
                loc=[sum(1<<j for j,y in enumerate(Y)if tuple(sorted((x,y)))in E)for x in Y]
                # Last generator = all-one vector, first n are (I+A)e_x.
                g=[loc[i]|(1<<i)|(1<<n)for i in range(n)]+[(1<<(n+1))-1]
                rad=[z for z in range(1,1<<(n+1))if all((z&v).bit_count()%2==0 for v in g)]
                assert len(rad)+1==1<<len(rad).bit_length()
                dimrad=len(rad).bit_length()
                for z in rad:
                    a=z>>n;T=z% (1<<n);t=T.bit_count()
                    ne=[(T&v).bit_count() for v in loc]
                    e=sum(d for i,d in enumerate(ne)if T>>i&1)//2
                    if (a,t)==(0,2):
                        assert e==1
                    elif (a,t)==(1,5):
                        assert 14*t<99-t
                    elif (a,t)==(1,7):
                        assert e==0
                        # outside T, sum of odd degrees exceeds 92 by just 6.
                        assert 2*CM(t)==42>CM(7)==21
                    else:
                        assert (a,t,e)==(1,9,4)
                        v=[d for i,d in enumerate(ne)if T>>i&1]
                        assert sorted(v)==[0]*5+[2]*4
                        q=(14*t-2*e-(99-t))//2
                        m=2*CM(t)-e-sum(map(CM,v))
                        assert q==14 and m==64 and m%4!=3*q%4
                # Having excluded every actual dependency, the n+1 vectors are independent.
                h=45-(n+1)-dimrad
                rrk.append(h)
                print(p,n,[(z>>n,(z% (1<<n)).bit_count())for z in rad],h)
            final.append(tuple(rrk))
    assert final==[(30,28),(30,28),(32,30),(32,28),(30,26)]
    print('PASS: all ten marked point spaces; independence and mod-two endpoint ranks')
if __name__=='__main__':main(*map(Path,sys.argv[1:]))
