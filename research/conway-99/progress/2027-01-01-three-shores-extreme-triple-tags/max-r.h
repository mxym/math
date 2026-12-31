// Named triples are exactly the large singleton sites in the maximal triple-tag case.
// For partial boards only their known mutual nonedges are already compulsory.
bool rcheck(){
 int q=3,edge=0;U roots=0;for(int i=39;i<n;i++)if(pc(g[i]&DM)==3){roots|=bit(i);q++;}
 for(int i=21;i<28;i++)edge+=pc(g[i]&DM);edge/=2;
 if(roots){for(U p=roots;p;p&=p-1)if(roots&g[at(p)])return false;}
 if(pc(roots)!=3-edge)return true;int r=pc(roots),cost=81-9*r+2*r*r-14*edge;U C=DM|roots;
 int rs=-11*q,ss=cost,rr[60];int dlt=(cost-11*q)/2,npos=0,pay=0;
 for(int i=0;i<n;i++){int Y=i<21?int(i%7==0)-1:i<28?1:i<39?-1:0;
 rr[i]=3*int(C>>i&1)-pc(C&g[i])-2*Y;
 rs-=rr[i];ss-=rr[i]*rr[i];npos+=rr[i]>0;pay+=rr[i]*(rr[i]+1)/2;if(rr[i]>1)return false;}
 if(rs>0||ss<bal(rs,ext)||pay>dlt||npos>1)return false;
 for(int i=0;i<n;i++){int deg=M[i][i],tot=-4*rr[i]-2*q;
 for(U u=g[i];u;u&=u-1)tot-=rr[at(u)];
 if(tot>0||rs-tot>0||bal(tot,deg)+bal(rs-tot,ext-deg)>ss)return false;
 if(rr[i]==1)for(U u=g[i];u;u&=u-1)if(rr[at(u)]>=0)return false;
 if(npos&&rr[i]<=-2){bool ok=false;for(U u=g[i];u;u&=u-1)if(rr[at(u)]==1)ok=true;if(!ok)return false;}
 }return true;
}
