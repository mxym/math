struct sixbank{
 struct FF {int lo,hi;U P,N,Z,iso,coreNdeg2;};vector<FF> fs;
 bool core(G39&g){
  for(int side=0;side<2;side++){
   U os=side?(3|(63ULL<<8)):(3|(63ULL<<2)),on=side?((63ULL<<2)|(1ULL<<14)|(4095ULL<<27)):((63ULL<<8)|(1ULL<<14)|(4095ULL<<15));
   for(U sa=os;sa;sa&=sa-1){int a=bit(sa);U bmask=(sa&(sa-1))&g[a];if(!bmask)continue;if(pc(bmask)!=1)return false;int b=bit(bmask);
    if(a==0&&b==1)continue;
    FF f{a,b,0,0,0,0,0};int charge[39];
    for(int j=0;j<39;j++){int c=3*((j==a)+(j==b))-int(g[j]>>a&1)-int(g[j]>>b&1)-int(os>>j&1)+int(on>>j&1);if(c< -1||c>1)return false;charge[j]=c;(c<0?f.N:c>0?f.P:f.Z)|=1ULL<<j;}
    if(pc(f.P)!=8||pc(f.N)>19)return false;
    for(U q=f.P;q;q&=q-1){int j=bit(q);int k=pc(g[j]&f.P);if(k>1)return false;if(!k)f.iso|=1ULL<<j;}if(pc(f.iso)!=2)return false;
    for(int j=0;j<39;j++){int c=charge[j],p=pc(g[j]&f.P),n=pc(g[j]&f.N),i=pc(g[j]&f.iso);
     int dn=2+4*c+p;if(n>dn)return false;
     if(!c&&p>=2&&(p!=2||i!=2))return false;
     if(c<0){if(p<2||p>4||((p==4)!=(i==2))||(p==2&&i))return false;if(p==4)f.coreNdeg2|=1ULL<<j;}
    }if(pc(f.coreNdeg2)>2)return false;
    fs.push_back(f);
   }
  }return fs.size()==4;
 }
 bool ext(U v){for(auto &f:fs){
   int c=-(int(v>>f.lo&1)+int(v>>f.hi&1));if(c< -1)return false;
   int p=pc(v&f.P),i=pc(v&f.iso);if(pc(v&f.N)>2+4*c+p)return false;
   if(!c){if(p>=2&&(p!=2||i!=2))return false;}else if(p<2||p>4||((p==4)!=(i==2))||(p==2&&i)||(p==4&&pc(f.coreNdeg2)>=2))return false;
  }return true;}
};
