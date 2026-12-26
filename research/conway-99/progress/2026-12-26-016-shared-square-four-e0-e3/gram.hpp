// Rank-independent test of an induced 35-site core. C++17 with signed __int128.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <vector>


namespace ext3 {
using namespace std;
using Mask = uint64_t;
using Int = int64_t;
using Wide = __int128_t;
constexpr int core = 28, room = 56;
using Column = array<Int, room>;
using Demand = array<array<int, room>, room>;
void require(bool condition) {
    if (!condition)
        throw runtime_error("unexpected state or insufficient search space");
}
inline int size_of(Mask x) { return __builtin_popcountll(x); }
inline int first(Mask x) { return __builtin_ctzll(x); }
constexpr Mask bit(int i) { return Mask(1) << i; }
constexpr Int cap = Int(1) << 50;
Int exact(Wide n, Int d) {
    require(d > 0 && n % d == 0);
    Wide z = n / d;
    require(-cap < z && z < cap);
    return Int(z);
}

// The faster quotient guess is always checked by signed multiplication.
struct Divide {
    Int d;
    Mask inverse = 1;
    int shift = 0;
    Divide(Int n) : d(n) {
        require(d > 0 && d < cap);
#ifndef SIMPLE
        shift = __builtin_ctzll(d);
        Mask x = Mask(d) >> shift;
        inverse = (3 * x) ^ 2;
        for (int j = 0; j < 4; ++j)
            inverse *= 2 - x * inverse;
#endif
    }
    inline Int operator()(Wide a) const {
#ifdef SIMPLE
        return exact(a, d);
#else
        Int q = Int(Mask(__uint128_t(a) >> shift) * inverse);
        require(q > -cap && q < cap && Wide(q) * d == a);
        return q;
#endif
    }
};
Int sum_on(const Column &v, Mask m) {
    Int answer = 0;
    while (m) {
        answer += v[first(m)];
        m &= m - 1;
    }
    return answer;
}

// For M=3I-A+J/9 keep a positive definite principal block.
// d=9 det(M_block), B=d M_block^{-1}, padded by zeros on omitted indices.
struct Frame {
    int k = 0;
    Int d = 9;
    Column B[room], sums;
    Int border(Mask m, Column &u, Int &r) const {
        require(size_of(m) <= 14 && (m >> k) == 0);
        Int s = 0;
        for (int i = 0; i < k; ++i) {
            u[i] = sums[i] - sum_on(B[i], m);
            s += u[i];
        }
        require((d - s) % 9 == 0);
        r = (d - s) / 9;
        return 3 * d + r + sum_on(u, m);
    }
    void extend(Frame &child, Int a, const Column &u) const {
        require(k + 1 < room && 0 <= a && a < cap);
        Divide divide(d);
        child.k = k + 1;
        child.d = a ? a : d;
        for (int i = 0; i < k; ++i) {
            for (int j = 0; j <= i; ++j)
                child.B[i][j] = child.B[j][i] =
                    a ? divide(Wide(a) * B[i][j] + Wide(u[i]) * u[j]) : B[i][j];
            Int off = a ? -u[i] : 0;
            require(-cap < off && off < cap);
            child.B[i][k] = child.B[k][i] = off;
        }
        child.B[k][k] = a ? d : 0;
        for (int i = 0; i <= k; ++i) {
            Int s = accumulate(child.B[i].begin(), child.B[i].begin() + k + 1, Int(0));
            require(s % 9 == 0);
            child.sums[i] = s / 9;
        }
    }
};

struct Option {
    Mask m;
    Int a;
};
struct Test {
    Mask adj[room]{};
    Frame frame[room];
    vector<Option> choices[room];
    long long nodes = 0;
    int largest = 0;

    int e024=-1; Mask H24plus=0,H24support=0;int y24[room]{};
    static int cd(int a,int d){return a>=0?(a+d-1)/d:-((-a)/d);}
    static int fd(int a,int d){return a>=0?a/d:-((-a+d-1)/d);}
    bool uncertain=false; int limit=20000,FX[2],PX[2]; using H2=array<int,2>;H2 ht[room];int fc[room][2];
    // Compute all remaining common-neighbour counts. Upper triangle only.
    void demands(int k, Demand &D) const {
        for (int i = 0; i < k; i++) {
            require(!(adj[i] & bit(i)) && (adj[i] >> k) == 0);
            for (int j = i; j < k; j++) {
                D[i][j] = (i == j ? 14 : 2 - int((adj[i] >> j) & 1)) - size_of(adj[i] & adj[j]);
                require(D[i][j] >= 0);
            }
        }
    }


    void visit(int k){
     if(uncertain)return;
     ++nodes;largest=max(largest,k);
     if((limit&&nodes>limit)||k>48||choices[k].size()>(1UL<<20)){uncertain=true;return;}
     
     Demand D,cc{};demands(k,D);auto &old=choices[k]; vector<int> lb(old.size(),0),ub(old.size(),73); int rid[room][room];vector<vector<pair<int,int>>> R;vector<int>rhs;
     auto add=[&](int z){R.emplace_back();rhs.push_back(z);return int(rhs.size()-1);};
     add(99-k);for(int j=0;j<k;j++)for(int i=0;i<=j;i++)rid[i][j]=add(D[i][j]);
     int hr[2][3],wrel[2][room];for(int a=0;a<2;a++){int num[3]={11,64,8};for(int j=0;j<k;j++)if(ht[j][a]>=0)--num[ht[j][a]];for(int t=0;t<3;t++){if(num[t]<0)return;hr[a][t]=add(num[t]);}
      for(int j=0;j<k;j++){int d=3*max(0,ht[j][a])-2;for(Mask v=adj[j];v;v&=v-1){int h0=ht[first(v)][a];d-=(h0==0);d+=(h0==2);}wrel[a][j]=add(d);}}
     int hsum=120-4*e024,hm=60-9*e024,anom=15-5*e024,rem[room];for(int i=0;i<k;i++){
      if(i>=core||!(H24support&bit(i))){int y=y24[i];require(y>=0&&y<=4);hsum-=y;hm-=y*(y-1)/2;anom-=(y-1)*(y-2)/2;}
      int u=3*y24[i]-10;for(Mask v=adj[i];v;v&=v-1){int a=first(v);u-=int(!(H24support&bit(a)))-y24[a];}rem[i]=add(u);}
     if(anom<0||hsum<0||hm<0)return;int rh=add(hsum),rm=add(hm),ra=add(anom);
     for(int j=0;j<(int)old.size();j++){Mask w=old[j].m;int y=size_of(w&H24plus),wt=size_of(w);require(y<=4);
      ub[j]=wt>2?1:wt==2?2:wt?14:73;if((y-1)*(y-2)/2>anom)ub[j]=0;
      if(y)R[rh].push_back({j,y});if(y>1)R[rm].push_back({j,y*(y-1)/2});if((y-1)*(y-2))R[ra].push_back({j,(y-1)*(y-2)/2});
      if(y!=1)for(Mask v=w;v;v&=v-1)R[rem[first(v)]].push_back({j,1-y});
      R[0].push_back({j,1});
      for(Mask v=w;v;v&=v-1)for(Mask z=v;z;z&=z-1)R[rid[first(v)][first(z)]].push_back({j,1});
      for(int a=0;a<2;a++){int h=size_of(w&PX[a]);R[hr[a][h]].push_back({j,1});if(h!=1)for(Mask v=w;v;v&=v-1)R[wrel[a][first(v)]].push_back({j,h==0?1:-1});}
     }
     for(bool ch=true;ch;){ch=false;
      for(int i=R.size()-1;i>=0;i--){int lo=0,hi=0;for(const auto &v:R[i]){int j=v.first;lo+=v.second*(v.second>0?lb[j]:ub[j]);hi+=v.second*(v.second>0?ub[j]:lb[j]);}
       int g=rhs[i];if(lo>g||hi<g)return;
       for(const auto&v:R[i]){int j=v.first,L=lb[j],U=ub[j],l=L,u=U;if(v.second>0)l=max(l,U+cd(g-hi,v.second)),u=min(u,L+fd(g-lo,v.second));else l=max(l,U+cd(lo-g,-v.second)),u=min(u,L+fd(hi-g,-v.second));if(l>u)return;if(l!=L||u!=U){ch=true;lb[j]=l;ub[j]=u;}}
      }
      for(int i=0;i<(int)old.size();i++)if(lb[i])for(int j=0;j<(int)old.size();j++)if(i!=j&&ub[j]&&size_of(old[i].m&old[j].m)>2){if(lb[j])return;ub[j]=0;ch=true;}
     }
     Mask mandatory=0;bool hasmand=false;
     for(int j=0;j<(int)old.size();j++)if(lb[j]&&(!hasmand||size_of(mandatory)<size_of(old[j].m)))mandatory=old[j].m,hasmand=true;
     vector<Option> clean; for(int j=0;j<(int)old.size();j++)if(ub[j])clean.push_back(old[j]);old.swap(clean);

     // upper supply by footprints; a size-two mask can occur twice, a blank mask can repeat
     int hs[2][3]{},uses[room][2][3]{},ch[2][3]{},vuse[room][2][3]{},hl[2][3]{},total=0;
     for(int j=0;j<k;j++)for(int a=0;a<2;a++)if(ht[j][a]>=0)hl[a][ht[j][a]]++;
     for(const auto&o:old){int wt=size_of(o.m);int mult=wt>2?1:wt==2?2:wt?14:73;total+=mult;
      for(Mask x=o.m;x;x&=x-1)for(Mask y=x;y;y&=y-1)cc[first(x)][first(y)]+=mult;
      for(int a=0;a<2;a++){int h=size_of(o.m&PX[a]);hs[a][h]+=mult;ch[a][h]++;
       for(Mask x=o.m;x;x&=x-1)uses[first(x)][a][h]+=mult,vuse[first(x)][a][h]++;}
     } if(total<99-k)return;
     int hfilter=-1,level=-1,best=1<<29;Mask request=0,last=0;
     auto sel=[&](Mask req,int a,int h,int supply,int need,int choices=0){
      if(need<=0)return true;if(supply<need)return false;int price=choices?choices:supply;if(price<best){best=price;request=req;hfilter=a;level=h;}return true;
     };
     for(int i=0;i<k;i++){if(D[i][i]==1)last|=bit(i);
      for(int j=i;j<k;j++)if(!sel(bit(i)|bit(j),-1,-1,cc[i][j],D[i][j]))return;
      for(int a=0;a<2;a++){int d=3*max(0,ht[i][a])-2;
       for(Mask v=adj[i];v;v&=v-1){int hj=ht[first(v)][a];d-=hj==0;d+=hj==2;}
       int h=d>0?0:2;if(!sel(bit(i),a,h,uses[i][a][h],abs(d),vuse[i][a][h]))return;
      }
     }
     for(int a=0;a<2;a++)for(int h=0;h<3;h++){int T=h==0?11:h==1?64:8;
      if(hl[a][h]>T)return;
      if(!sel(0,a,h,hs[a][h],T-hl[a][h],ch[a][h]))return;
     }
     if(best==1<<29){uncertain=true;return;}
     const Frame &s=frame[k];const Divide divide(s.d);
     vector<Mask> used;for(const auto&y:old){if(hasmand ? y.m!=mandatory : ((y.m&request)!=request||(hfilter>=0&&size_of(y.m&PX[hfilter])!=level)))continue;
      H2 hy={size_of(y.m&PX[0]),size_of(y.m&PX[1])};
      if(hl[0][hy[0]]==(hy[0]?hy[0]==1?64:8:11)||hl[1][hy[1]]==(hy[1]?hy[1]==1?64:8:11))continue;
      Column u;Int r;require(s.border(y.m,u,r)==y.a);
      Mask full=0;
      for(int i=0;i<k;i++){int v=size_of((adj[i]|bit(i))&y.m);require(v<=2);if(v==2)full|=bit(i);}
      auto&next=choices[k+1];next.clear();
      for(const auto&q:old){if(find(used.begin(),used.end(),q.m)!=used.end())continue;Mask common=q.m&y.m;int c=size_of(common);if(c>2||(common&last))continue;
       if(c==2&&D[first(common)][first(common&(common-1))]<2)continue;
       int hq[2]={size_of(q.m&PX[0]),size_of(q.m&PX[1])};
       bool stockok=true;for(int a=0;a<2;a++)if(hl[a][hq[a]]+(hy[a]==hq[a])>=(hq[a]==0?11:hq[a]==1?64:8))stockok=false;
       if(!stockok)continue;
       Int prod=r+sum_on(u,q.m);
       auto append=[&](bool ed){Int w=prod-(ed?s.d:0);Wide det=Wide(y.a)*q.a-Wide(w)*w;if(det<0)return;Int a=y.a?divide(det):q.a;next.push_back({q.m|(ed?bit(k):0),a});};
       append(false);if(c==2||(q.m&full)||size_of(q.m)==14||size_of(y.m)==14)continue;
       if((hy[0]==2&&hq[0]==2)||(hy[1]==2&&hq[1]==2))continue;
       bool ok=true;for(Mask x=y.m;x;x&=x-1){int i=first(x);if(size_of((adj[i]|bit(i))&q.m)>=2){ok=false;break;}}
       if(ok)append(true);
      }
      s.extend(frame[k+1],y.a,u);adj[k]=y.m;ht[k]=hy;y24[k]=size_of(y.m&H24plus);
      for(Mask x=y.m;x;x&=x-1)adj[first(x)]|=bit(k);visit(k+1);
      for(Mask x=y.m;x;x&=x-1)adj[first(x)]^=bit(k);if(uncertain)return;used.push_back(y.m);
     }
    }
    void run(const vector<int>&ww){H24plus=(PX[0]&~FX[1])|((FX[1]^PX[1])&~FX[0]);H24support=FX[0]^FX[1];Mask hn=H24support^H24plus;require(size_of(H24plus)==12&&size_of(hn)==12);
     for(int k=0;k<core;k++){int yp=size_of(adj[k]&H24plus);if(hn&bit(k))yp-=4;require(yp>=0&&yp<=4);y24[k]=yp;}for(int k=0;k<core;k++){Column u;Int r;Int a=frame[k].border(adj[k]&(bit(k)-1),u,r);if(a<0)return;frame[k].extend(frame[k+1],a,u);for(int v=0;v<2;v++)ht[k][v]=(FX[v]&bit(k))?-1:size_of(adj[k]&PX[v]);}
     for(int w:ww){Column u;Int r;Int a=frame[core].border(w,u,r);if(a>=0)choices[core].push_back({Mask(w),a});}
     visit(core);
    }
};

}
