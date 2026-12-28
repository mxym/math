// Same physical opposite-diagonal 230. Its positive and negative signs are known on this full union.
  int wp[36]={},ra=tz(agr),rb=tz(agr&(agr-1)),extra[2],sz=0;U negp=0,pp=agr;
  for(int i=0;i<N;i++){
    if((k[i]&agr)!=agr)abort();
    wp[i]=3*bit(agr,i)-pc(g[i]&agr)+3*(i<2)-pc(g[i]&3)-w[i];
    if(wp[i]==1){if(!bit(agr,i)){if(sz==2)return false;extra[sz++]=i;pp|=bb(i);}}else if(wp[i]==-1)negp|=bb(i);else if(wp[i]!=0)return false;
  }
  if(sz!=2)return false;
  if(negp&neg)return false; // Any common negative must be an exterior cap of a square edge.
  vector<pair<int,int>> req;
  for(int s=0;s<2;s++)for(int a=0;a<2;a++)if(!bit(native[s],extra[a]))req.emplace_back(s,extra[a]);
  U G[36],K[36];copy(g,g+N,G);copy(k,k+N,K);
  const int jold=t.j; bool ok=false;
  auto testboth=[&]()->bool{
    duo[1]++;int ij=bit(G[extra[0]],extra[1]);if(ij+jold!=1)return false;
    int x[4]={ra,rb,extra[0],extra[1]};
    int wcN[16]={},wcZ[16]={},ma[36]={},oldmask[36]={};
    for(int i=0;i<N;i++){
      if((K[i]&pp)!=pp)return false;for(int u=0;u<4;u++)ma[i]|=int(bit(G[i],x[u]))<<u;
      if(wp[i]<0)wcN[ma[i]]++;if(!wp[i])wcZ[ma[i]]++;
      oldmask[i]=G[i]&15;
      int ds=pc(G[i]);if(ds>14||pc(G[i]&negp)>4*wp[i]+4+pc(ma[i])||pc(G[i]&neg)>4*w[i]+4+pc(oldmask[i]))return false;
      for(int h=0;h<i;h++)if(pc(G[i]&G[h])>2-bit(G[i],h))return false;
    }
    for(const auto& row:ops)if(row.j==ij){
      bool a=true;for(int i=0;i<16;i++)if(wcN[i]>row.n[i]||wcZ[i]>row.z[i]){a=false;break;}
      if(!a)continue;
      // Check complete exterior population: outside both mothers, old w=−old root degree and W=−new root degree.
      for(int i=0;i<16&&a;i++){
        if(t.n[i]>countN[i] && pc(i&3)!=1)a=false;
        if(t.z[i]>countZ[i] && pc(i&3)!=0)a=false;
        if(row.n[i]>wcN[i] && pc(i&3)!=1)a=false;
        if(row.z[i]>wcZ[i] && pc(i&3)!=0)a=false;
      }
      if(!a)continue;
      // Actual exterior vertices: the two native nonzero supports are empty there.
      int left0[32],left1[32];for(int h=0;h<16;h++){
        left0[h]=t.n[h]-countN[h];left0[h+16]=t.z[h]-countZ[h];
        left1[h]=row.n[h]-wcN[h];left1[h+16]=row.z[h]-wcZ[h];
      }
      U deny[36]={};int capped[36][36];for(int u=0;u<N;u++)for(int v0=0;v0<u;v0++){
        int cap=2-bit(G[u],v0)-pc(G[u]&G[v0]);capped[u][v0]=cap;
        if(!cap){deny[u]|=bb(v0);deny[v0]|=bb(u);}
      }
      U full=0;for(int i0=0;i0<N;i0++)if(K[i0]==all)full|=bb(i0);
      vector<U> m1,m2,ex;vector<int> lab0,lab1,capx;int capCell[32][32]={},ncand=0;
      if(!full)abort();
      for(int s=0;s<2;s++)for(int wm:word){U lm=0;for(int m=wm;m;m&=m-1)lm|=bb(v[s][__builtin_ctz(m)]);(s?m2:m1).push_back(lm);}
      for(auto m:m1)for(auto n:m2){if(((m^n)&native[0]&native[1])!=0)continue;
        U h=m|n;int da=pc(h&3),db=pc(h&agr);if(da>1||db>1)continue;
        int s0=h&15,s1=0;for(int u=0;u<4;u++)s1|=int(bit(h,x[u]))<<u;
        int l0=s0+16*(1-da),l1=s1+16*(1-db);
        if(!left0[l0]||!left1[l1])continue;
        if(pc(h&neg)>4-4*da+pc(s0)||pc(h&negp)>4-4*db+pc(s1))continue;
        bool good=true;int size=pc(h),cap=size>=3?1:size==2?2:size?14:99;
        for(U s0b=h;s0b;s0b&=s0b-1){int iu=tz(s0b);
          if(h&deny[iu]){good=false;break;}
          if(da&&bit(neg,iu)&&(G[iu]&neg&h)){good=false;break;}
          if(db&&bit(negp,iu)&&(G[iu]&negp&h)){good=false;break;}
          if(size==2){U oth=h^bb(iu);int jv=tz(oth);cap=min(cap,capped[max(iu,jv)][min(iu,jv)]);}
        }
        if(!good)continue;
        for(int iu=0;iu<N;iu++)if(pc(G[iu]&h)>2-bit(h,iu)){good=false;break;}
        if(!good)continue;
        ex.push_back(h);lab0.push_back(l0);lab1.push_back(l1);capx.push_back(cap);capCell[l0][l1]+=cap;ncand++;
      }
      // Bipartite class transport of literal outside sites; integral max flow.
      int flow[66][66]={};int need=0;
      for(int h=0;h<32;h++){flow[64][h]=left0[h];flow[32+h][65]=left1[h];need+=left0[h];for(int k0=0;k0<32;k0++)flow[h][32+k0]=capCell[h][k0];}
      int amt=0;while(amt<need){int p[66],q[66]={64},qe=1,qd=0;fill(p,p+66,-1);p[64]=64;
        while(qd<qe&&p[65]<0){int u=q[qd++];for(int h=0;h<66;h++)if(p[h]<0&&flow[u][h]){p[h]=u;q[qe++]=h;}}
        if(p[65]<0)break;int incr=100;for(int u=65;u!=64;u=p[u])incr=min(incr,flow[p[u]][u]);
        for(int u=65;u!=64;u=p[u]){flow[p[u]][u]-=incr;flow[u][p[u]]+=incr;}amt+=incr;
      }
      if(amt!=need)continue;
      // Necessary range of an incidence indicator on fixed complete rows, by either physical population.
      auto range=[&](int tar,U S,int f0,int f1)->bool{
        if(tar<0)return false;
        int su[2][32][2]={};for(int l=0;l<ncand;l++){bool hit=((ex[l]&S)==S)&&(f0<0||(lab0[l]<16)==f0)&&(f1<0||(lab1[l]<16)==f1);
           su[0][lab0[l]][hit]+=capx[l];su[1][lab1[l]][hit]+=capx[l];}
        for(int s=0;s<2;s++){int lo=0,hi=0;const int *L=s?left1:left0;for(int i=0;i<32;i++){lo+=max(0,L[i]-su[s][i][0]);hi+=min(L[i],su[s][i][1]);}if(tar<lo||tar>hi)return false;}
        return true;
      };
      bool rr=true;
      for(U iS=full;iS&&rr;iS&=iS-1){
        int i0=tz(iS);
        if(!range(14-pc(G[i0]),bb(i0),-1,-1)
          ||!range(4*w[i0]+4+pc(G[i0]&15)-pc(G[i0]&neg),bb(i0),1,-1)
          ||!range(4*wp[i0]+4+pc(ma[i0])-pc(G[i0]&negp),bb(i0),-1,1)){rr=false;break;}
        for(U jS=full&(bb(i0)-1);jS&&rr;jS&=jS-1){int h=tz(jS);if(!range(capped[i0][h],bb(i0)|bb(h),-1,-1))rr=false;}
      }
      if(!rr)continue;
      duo[2]++;
      static FILE* out=fopen("work_b22_ledgers.dat","w");if(!out)abort();
      auto ii=[&](long long q){fprintf(out,"%lld ",q);};
      ii(t.j);ii(t.ix);ii(t.a);ii(t.b);ii(row.j);ii(row.i);ii(N);ii(ra);ii(rb);ii(extra[0]);ii(extra[1]);ii(ncand);
      for(const auto& nV:v)for(int v0:nV)ii(v0);
      for(int i=0;i<N;i++)ii(G[i]);for(int i=0;i<N;i++)ii(K[i]);
      for(int i=0;i<N;i++)ii(w[i]);for(int i=0;i<N;i++)ii(wp[i]);
      for(int i=0;i<32;i++)ii(left0[i]);for(int i=0;i<32;i++)ii(left1[i]);
      for(int i=0;i<ncand;i++){ii(ex[i]);ii(lab0[i]);ii(lab1[i]);ii(capx[i]);}
      fputc(10,out);
      continue;
    }
    return false;
  };
  auto ass=[&](auto&& me,int l)->bool{
    if(l==(int)req.size())return testboth();
    auto [s,u]=req[l];int A=0,C=0;for(int i=0;i<16;i++){A|=int(bit(G[u],v[s][i]))<<i;C|=int(bit(K[u],v[s][i]))<<i;}
    for(int wordmask:word)if((wordmask&C)==A){
      U added=0;for(int i=0;i<16;i++)if(!bit(C,i)){int h=v[s][i];added|=bb(h);K[u]|=bb(h);K[h]|=bb(u);if(bit(wordmask,i)){G[u]|=bb(h);G[h]|=bb(u);}}
      bool res=me(me,l+1);
      while(added){int h=tz(added);added&=added-1;K[u]&=~bb(h);K[h]&=~bb(u);G[u]&=~bb(h);G[h]&=~bb(u);}
      if(res)return true;
    }return false;
  };
  duo[0]++;
  if(!ass(ass,0))return false;
