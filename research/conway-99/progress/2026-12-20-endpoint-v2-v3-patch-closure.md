# Necessary simultaneous extension of several nongrid double-square patches

Research progress, 2026-12-20. Zhang, Yongxian. Conditional exclusion of g=54, V=2,3 at n=1605 only.

Inputs: charge identities and profile bounds in the [six-double line budget](2026-12-20-endpoint-v6-lines.md), including its `line_budgets.py` and `hist_lines.py`. For n=1605,g=54, U=12+V. Restrict to rows that satisfy the whole charge <=300/13. The maximum support y among all of those rows for V=2,3,4,5 is respectively 19,21,24,25 (8,28,102,144 admissible histogram/E rows, respectively). To recover the support maxima, run:

```python
from hist_lines import calc
for v in (2,3,4,5):
    rows=calc(54,v)[2]; print(v,len(rows),max(r[8] for r in rows))

```

Row field 8 is y, a necessary upper bound; integer bins need not correspond to actual graphs. Every vertex used by the following search belongs to some uncovered face, so this y is an upper bound on its labels.
Fix a first double since V>0. Name its 12 distinct sites 0,...,11, of which its 4 cores are P_ij=2i+j, its row and column tips are Ri=4+i and Cj=6+j, and its four extra sites are Zij=8+2i+j, each meeting only Ri,Cj within the first 8. Initialize the four marked uncovered faces M_ij=(P_ij,Ri,Zij,Cj) and their four active corners P_ij. A partial search state consists of a labeled partial adjacency assignment with mandatory edges and mandatory nonedges, a set of marked 4-cycles, and a list of such injected 12-site patches. Missing adjacencies not previously forced are left undecided. The states permit other extensions beyond 99 graphs, not fewer. For all installed K's use the local positive-site condition: an exterior site has <=2 known neighbors in K and, if two, both are tips, and the sites with two contacts have at most one known edge between them. These are consequences of the [punctured-grid unit-mark theorem](../unpublished-neighbor-sieve/nongrid-squares-fano-unconditional.md), also summarized in the [g=53 prerequisites](2026-12-20-endpoint-g53/README.md), not extra symmetry assumptions.
For every marked face and selected corner x:
* If it is a switched M in an installed K at its core, no local partner is required.
* If another already marked face has the same edge xp and its other neighbor at x is the (proven) triangle mate of the first face's other neighbor v, there is already a same-cell partner. These can never also be active in an actual graph: in the nongrid cell a double arises from two touching flips, giving a unique uncovered site diagonally opposite to it. Untouched zeros occur in 0-flip or 1-flip cells.
* Otherwise select one unmet corner. Use exactly the same two orientations of unmatched pairing as in replay_small_supports.py, adding its mate and the second common neighbor that closes the new U if necessary. If not all allowed V patches have yet been installed, also consider the corner being active. This alternative can be implemented by the following forced pattern. Write the known uncovered face as (x,p,q,v), with q opposite x. Assign 0=x,4=p,6=v,8=q in the new 12-template. Under the fixed choice of whether p is first, there is no further orientation to try, since swapping the row and column names is an automorphism of the template. Assign the other sites in the following order, choosing the known forced common neighbor when its budget is already exhausted, and otherwise all existing possibilities or a fresh label, at most one fresh name per successive choice:
1=cap(0,4); 2=cap(0,6); 3=the other common neighbor of 1,2 besides 0; 5=cap(2,3); 7=cap(1,3); 9=the other common neighbor of 4,7 besides 1; 10=the other common neighbor of 5,6 besides 2; 11=the other common neighbor of 5,7 besides 3.
All twelve in this new map are distinct, but arbitrary intersections with previous patches are allowed. Impose all induced edges/nonedges of the eight-site K (a punctured 3x3 rook grid); each site 8..11 has its exact two-tip trace on 0..7. The mutual adjacency of 8..11 is not prescribed a priori. Reject a duplicate core square, including via a different naming. Once all twelve are fixed, add the four M faces, mark their four switched corners, and recheck that active corners have no existing same-cell partner. Any genuinely new V switched from the selected U at the selected corner has exactly such a labeling; any fresh vertices of an actual completion can be relabeled in the order first encountered.
Every state rejects contrary edge/nonedge facts, ordinary SRG codegree upper bounds, a visible prism on any marked U, >the known support limit or >U marked faces; newly provable impossible edges can be forbidden by the monotone single-edge codegree test. At an unmet corner choose the one with the fewest unmatched extensions, irrespective of its active alternative. This is simply a search order: both the unmatched and the new-active possibilities are always considered at that chosen corner. If true V count is already reached, no new-active alternative is possible there. Never require an actual 99-point completion in order to accept a local leaf.
If all marked corners close but some V has not yet been installed, no further true V can use any marked U. At an active corner, the inverse V is already unique; at a paired corner, another switch is impossible. Each additional V would need four distinct as-yet-unmarked U, so if fewer than four slots remain reject, and otherwise accept the relaxed leaf without demanding that further V even exist. Thus a full hypothetical graph would have some branch accepted; failure of the relaxed search is sufficient only for this conditional endpoint exclusion.
Build with `c++ -std=c++17 -O3 double_attach.cpp -o double_attach`. Exact C++ runs of `double_attach.cpp` (first arguments N,number of U,stop after first survivor,number of V):
* ./double_attach 17 13 1 1 : 90 nodes, zero new attachments, zero relaxed survivors (the one-V control).
* ./double_attach 19 14 1 2 : 1117 nodes incl. 103 fully pasted legal extensions, zero relaxed survivors.
* ./double_attach 21 15 1 3 : 24388 nodes incl. 2234 fully pasted legal extensions, zero relaxed survivors.
“Fully pasted” counts labeled DFS visits, not distinct patches up to isomorphism and not extendible 99-graphs. Repeated identities are not silently divided out except ignoring a duplicate core already in the same state. The independent pure-Python generator replay_multi_supports.py uses replay_small_supports.py (stdlib only). The second implementation actually returned (1117, 103, 0) for V=2. This initial record uses C++ for V=3; it does not claim a completed Python replay for V=3, or any V=4,5 exclusion.


## `double_attach.cpp`

```cpp
#include <bits/stdc++.h>
using namespace std;using u=uint32_t;
constexpr int M=30; int N=M,FMAX=12,VGoal=2; unsigned long long nodes=0,done=0;bool stop=false;int target=1;
struct Sq{array<unsigned char,4> a;bool operator<(const Sq&b)const{return a<b.a;}};
Sq norm(int x,int y,int z,int t){array<int,4>s={x,y,z,t};Sq best{{40,40,40,40}};for(int dir:{1,-1})for(int j=0;j<4;j++){Sq q;for(int i=0;i<4;i++)q.a[i]=s[(j+dir*i+8)%4];if(q<best)best=q;}return best;}
struct G{int n=0;array<u,M>e{},bad{};vector<Sq>s; vector<array<int,12>> V;};
bool has(const array<u,M>&a,int i,int j){return (a[i]>>j)&1;}
bool mark(G&g,int i,int j,bool v){if(i==j)return !v;if(has(v?g.bad:g.e,i,j))return false;auto &a=v?g.e:g.bad;a[i]|=u(1<<j);a[j]|=u(1<<i);return true;}
bool valid(const G&g){for(int a=0;a<g.n;a++)for(int b=0;b<a;b++)if(__builtin_popcount((unsigned)(g.e[a]&g.e[b]))>2-int(has(g.e,a,b)))return false;return true;}
bool imp(G&g,int i,int j){if(has(g.bad,i,j))return true;if(has(g.e,i,j))return false;if(__builtin_popcount((unsigned)(g.e[i]&g.e[j]))>1)return true;for(int x=0;x<g.n;x++){if(has(g.e,i,x)&&x!=j&&__builtin_popcount((unsigned)(g.e[x]&g.e[j]))>=2-int(has(g.e,x,j)))return true;if(has(g.e,j,x)&&x!=i&&__builtin_popcount((unsigned)(g.e[x]&g.e[i]))>=2-int(has(g.e,x,i)))return true;}return false;}
bool insert(G&g,int x,int y,int z,int t){if(__builtin_popcount((1<<x)|(1<<y)|(1<<z)|(1<<t))!=4)return false;auto r=norm(x,y,z,t);if(!mark(g,x,y,1)||!mark(g,y,z,1)||!mark(g,z,t,1)||!mark(g,t,x,1)||!mark(g,x,z,0)||!mark(g,y,t,0))return false;if(!binary_search(g.s.begin(),g.s.end(),r)){g.s.insert(lower_bound(g.s.begin(),g.s.end(),r),r);if((int)g.s.size()>FMAX)return false;}return true;}
bool refine(G&g){if(!valid(g))return false;int cnt=0;for(auto s:g.s){for(auto i:s.a)cnt+=i==0;for(int j=0;j<2;j++){int a=s.a[j],b=s.a[j+1],c=s.a[j+2],d=s.a[(j+3)%4];u e=g.e[a]&g.e[b], f=g.e[c]&g.e[d];if(e&&f&&!mark(g,__builtin_ctz(e),__builtin_ctz(f),0))return false;}}for(const auto &m:g.V){
 unsigned K=0,core=0;for(int i=0;i<8;i++){K|=1u<<m[i];if(i<4)core|=1u<<m[i];}
 unsigned pos=0;for(int i=0;i<g.n;i++)if(!((K>>i)&1)){
  unsigned nn=g.e[i]&K;int d=__builtin_popcount(nn);
  if(d>2||(d==2&&(nn&core)))return false;
  if(d==2)pos|=1u<<i;
 }
 int epos=0;for(int i=0;i<g.n;i++)if((pos>>i)&1)epos+=__builtin_popcount(pos&g.e[i]);if(epos>2)return false;
}for(int i=0;i<g.n;i++)for(int j=0;j<i;j++)if(!has(g.bad,i,j)&&!has(g.e,i,j)&&imp(g,i,j))mark(g,i,j,0);return true;}
int go(int n,int v){return v==n?n+1:n;}
vector<int> cand(const G&g,int a,int b,int ex){u uab=g.e[a]&g.e[b];if(ex>=0)uab&=~(1<<ex);vector<int>v;if(uab){v.push_back(__builtin_ctz(uab));return v;}for(int k=0;k<min(g.n+1,N);k++){if(k==a||k==b||k==ex)continue;if(has(g.bad,k,a)||has(g.bad,k,b))continue;v.push_back(k);}return v;}
bool covered(const G&g,int x,int p,int v){auto r=g.e[x]&g.e[v];if(!r)return false;int a=__builtin_ctz(r);for(auto t:g.s)for(int j=0;j<4;j++)if(t.a[j]==x&&((t.a[(j+1)%4]==p&&t.a[(j+3)%4]==a)||(t.a[(j+1)%4]==a&&t.a[(j+3)%4]==p)))return true;return false;}
vector<G> extend(const G&g,int x,int p,int v){vector<G>out;for(int w:cand(g,x,v,-1)){G h=g;h.n=go(h.n,w);if(!mark(h,x,w,1)||!mark(h,v,w,1)||!valid(h)||w==p)continue;for(int z:cand(h,w,p,x)){G k=h;k.n=go(k.n,z);if(!insert(k,x,p,z,w)||!refine(k))continue;out.push_back(k);}}return out;}
int tpl[12][12];
void maketpl(){G h;h.n=12;for(int c=0;c<4;c++){int r=4+c/2,j=6+c%2;for(int v:{c^1,c^2,r,j})mark(h,c,v,1);mark(h,r,8+c,1);mark(h,j,8+c,1);}mark(h,4,5,1);mark(h,6,7,1);
 for(int a=0;a<12;a++)for(int b=0;b<12;b++)tpl[a][b]=(a==b?0:(a>=8&&b>=8?-1:int(has(h.e,a,b))));}
bool active(const G&g,const Sq&s,int v){
 for(auto &m:g.V)for(int i=0;i<4;i++)if(v==m[i]&&s.a==norm(m[i],m[4+i/2],m[8+i],m[6+i%2]).a)return true;return false;
}
bool duplicate(const G&g,const array<int,12>&m){
 unsigned mask=0;for(int i=0;i<4;i++)mask|=1u<<m[i];
 for(auto &t:g.V){unsigned u=0;for(int i=0;i<4;i++)u|=1u<<t[i];if(mask==u)return true;}
 return false;
}
void dfs(G);
unsigned long long maps=0;
void paste(G g,array<int,12>m,int dep){
 // 1,2 adjacent to selected root 0; missing core 3; remaining tips; switch sites.
 const int ord[8]={1,2,3,5,7,9,10,11};const int aa[8]={0,0,1,2,1,4,5,5},bb[8]={4,6,2,3,3,7,6,7},ee[8]={-1,-1,0,-1,-1,1,2,3};
 if(dep==8){if(duplicate(g,m))return;for(int i=0;i<4;i++)if(!insert(g,m[i],m[4+i/2],m[8+i],m[6+i%2]))return;
  g.V.push_back(m);if(!refine(g))return;
  for(auto &q:g.s)for(int j=0;j<4;j++)if(active(g,q,q.a[j])&&(covered(g,q.a[j],q.a[(j+1)%4],q.a[(j+3)%4])||covered(g,q.a[j],q.a[(j+3)%4],q.a[(j+1)%4])))return;
  maps++;dfs(g);return;}
 int s=ord[dep];for(int a:cand(g,m[aa[dep]],m[bb[dep]],ee[dep]<0?-1:m[ee[dep]])){
  if(find(m.begin(),m.end(),a)!=m.end())continue;
  G h=g;h.n=go(h.n,a);bool ok=true;
  for(int j=0;j<12;j++)if(m[j]>=0&&tpl[s][j]>=0)ok&=mark(h,m[j],a,tpl[s][j]);
  if(!ok||!refine(h))continue;m[s]=a;
  if(dep<2||!duplicate(h,m))paste(h,m,dep+1);
  m[s]=-1;if(stop)return;
 }}
void dfs(G g){if(stop)return;nodes++;if(nodes%50000==0)cerr<<"nodes "<<nodes<<" closed "<<done<<"\n";vector<G>best;bool unmet=false;int cx=-1,cp=-1,cv=-1,cq=-1;for(auto s:g.s)for(int j=0;j<4;j++){int x=s.a[j],p=s.a[(j+1)%4],v=s.a[(j+3)%4];if(active(g,s,x))continue; if(covered(g,x,p,v)||covered(g,x,v,p))continue;auto a=extend(g,x,p,v),b=extend(g,x,v,p);a.insert(a.end(),b.begin(),b.end());if(a.empty()&&(int)g.V.size()==VGoal)return;if(!unmet||a.size()<best.size()){unmet=true;best=move(a);cx=x;cp=p;cv=v;cq=s.a[(j+2)%4];}}
if(!unmet){if((int)g.V.size()<VGoal && FMAX-(int)g.s.size()<4)return;done++;cout<<"RELAXED SURVIVOR "<<g.n<<" points "<<g.s.size()<<" U\n";for(auto s:g.s)cout<<(int)s.a[0]<<","<<(int)s.a[1]<<","<<(int)s.a[2]<<","<<(int)s.a[3]<<" ";cout<<"\n";for(int i=0;i<g.n;i++)for(int j=0;j<i;j++)if(has(g.e,i,j))cout<<j<<"-"<<i<<" ";cout<<"\n";if(done>=target)stop=true;return;}for(auto &k:best)dfs(k);
 if((int)g.V.size()<VGoal && !stop){array<int,12>m;m.fill(-1);m[0]=cx;m[4]=cp;m[6]=cv;m[8]=cq;paste(g,m,0);}}
int main(int argc,char**argv){if(argc>1)N=atoi(argv[1]);if(argc>2)FMAX=atoi(argv[2]);if(argc>3)target=atoi(argv[3]);if(argc>4)VGoal=atoi(argv[4]);maketpl();G g;g.n=12; array<int,12>orig; iota(orig.begin(),orig.end(),0);g.V.push_back(orig);
 for(int i=0;i<2;i++)for(int j=0;j<2;j++){int c=2*i+j;mark(g,c,2*i+(1-j),1);mark(g,c,2*(1-i)+j,1);mark(g,c,4+i,1);mark(g,c,6+j,1);}
 mark(g,4,5,1);mark(g,6,7,1);
 for(int i=0;i<8;i++)for(int j=0;j<i;j++)if(!has(g.e,i,j))mark(g,i,j,0);
 for(int c=0;c<4;c++){int R=4+c/2,C=6+c%2,z=8+c;insert(g,c,R,z,C);for(int j=0;j<8;j++)if(j!=R&&j!=C)mark(g,j,z,0);}
 if(!refine(g))throw logic_error("bad starting patch");dfs(g);cout<<"N "<<N<<" FMAX "<<FMAX<<" nodes "<<nodes<<" completed-attachments "<<maps<<" survivors "<<done<<"\n";}

```

## `replay_multi_supports.py`

```python
"""Second implementation of the multi-switch closure. Needs replay_small_supports.py.
Returns a relaxed survivor if an attachable but not globally proven component closes.
No third-party solver or graph samples.
"""
from itertools import combinations
from replay_small_supports import (State,cycle,edge,neighbors,codegrees_legal,
    refine as base_refine,partner_present,candidates,extend_facts,seed_double)

template,_=seed_double()
def patch_legal(st,maps):
    ne=neighbors(st)
    for m in maps:
        core=set(m[:4]); eight=set(m[:8]); pos=[]
        for x in range(st.n):
            if x in eight:continue
            within=eight & ne[x]
            if len(within)>2 or (len(within)==2 and (within&core)):return False
            if len(within)==2:pos.append(x)
        if sum(y in ne[x] for x,y in combinations(pos,2))>1:return False
    return True

def run(N,F,VG,stop_first=True):
    setup=dict(N=N,faces=F,low=False,double=True)
    nodes=attachments=closed=0
    def verify(st,maps):
        if st is None or len(st.faces)>F:return None
        if not patch_legal(st,maps):return None
        return base_refine(st,setup)
    def active(maps):
        return {(cycle(m[c],m[4+c//2],m[8+c],m[6+c%2]),m[c])
                for m in maps for c in range(4)}
    def paired(st,x,p,v,maps):
        out=[];ne=neighbors(st)
        for b in candidates(st,ne,x,v,None,N):
            if b==p:continue
            h=extend_facts(st,edges=((x,b),(v,b)),n=max(st.n,b+1))
            if h is None:continue
            nh=neighbors(h)
            if not codegrees_legal(h.n,nh):continue
            for z in candidates(h,nh,b,p,x,N):
                k=verify(extend_facts(h,faces=((x,p,z,b),),n=max(h.n,z+1)),maps)
                if k is not None:out.append(k)
        return out
    def attach(start,maps,corner):
        nonlocal attachments,closed
        x,p,q,v=corner
        init={0:x,4:p,6:v,8:q}
        # (new template site, two forced neighbors, already-known common neighbor if nonadjacent)
        seq=[(1,0,4,None),(2,0,6,None),(3,1,2,0),
             (5,2,3,None),(7,1,3,None),(9,4,7,1),(10,5,6,2),(11,5,7,3)]
        def put(st,mp,idx):
            nonlocal attachments
            if closed and stop_first:return
            if idx==8:
                f=tuple(mp[i] for i in range(12));ext=maps+(f,)
                ff=[(f[i],f[4+i//2],f[8+i],f[6+i%2]) for i in range(4)]
                k=verify(extend_facts(st,faces=ff),ext)
                if k is None:return
                ne=neighbors(k)
                for u,v in active(ext):
                    j=u.index(v);t,s=u[(j+1)%4],u[(j+3)%4]
                    if partner_present(k,ne,v,t,s) or partner_present(k,ne,v,s,t):return
                attachments+=1;visit(k,ext);return
            l,a,b,e=seq[idx]
            for site in candidates(st,neighbors(st),mp[a],mp[b],None if e is None else mp[e],N):
                if site in mp.values():continue
                ee=[];zz=[]
                for j,vj in mp.items():
                    if l>=8 and j>=8:continue
                    (ee if edge(l,j) in template.edges else zz).append((site,vj))
                h=verify(extend_facts(st,edges=ee,nonedges=zz,n=max(site+1,st.n)),maps)
                if h is None:continue
                nxt={**mp,l:site}
                if idx>=2 and any(set(t[:4])=={nxt[i]for i in range(4)}for t in maps):continue
                put(h,nxt,idx+1)
        put(start,init,0)
    def visit(st,maps):
        nonlocal nodes,closed
        if closed and stop_first:return
        nodes+=1;ne=neighbors(st);aa=active(maps)
        best=None;corner=None
        for face in sorted(st.faces):
            for i,x in enumerate(face):
                p,q,v=face[(i+1)%4],face[(i+2)%4],face[(i+3)%4]
                if (face,x)in aa or partner_present(st,ne,x,p,v) or partner_present(st,ne,x,v,p):continue
                choices=paired(st,x,p,v,maps)+paired(st,x,v,p,maps)
                if not choices and len(maps)==VG:return
                if best is None or len(choices)<len(best):
                    best=choices;corner=(x,p,q,v)
        if best is None:
            if len(maps)<VG and F-len(st.faces)<4:return
            closed+=1;return
        for k in best:visit(k,maps)
        if len(maps)<VG:attach(st,maps,corner)
    m=tuple(range(12));visit(verify(template,(m,)),(m,))
    return nodes,attachments,closed

if __name__=='__main__':
    import sys
    v=tuple(map(int,sys.argv[1:])) if len(sys.argv)>1 else (19,14,2)
    out=run(*v)
    print(v,'nodes, legal new patches, relaxed closures:',out,flush=True)
    if v==(17,13,1):assert out==(90,0,0)
    if v==(19,14,2):assert out==(1117,103,0)

```

## `replay_small_supports.py`

```python
"""Finite support closure for two endpoint slices of the Conway 99-graph problem.
Pure Python >=3.10.  This is a necessary-condition search, not a graph generator.
The vertices adjoined by the search must lie on actual uncovered squares.
"""
from dataclasses import dataclass
from itertools import combinations

def edge(a, b):
    assert a != b
    return (min(a,b), max(a,b))

def cycle(a,b,c,d):
    v = (a,b,c,d)
    return min(tuple(v[(j+t*i)%4] for i in range(4)) for j in range(4) for t in (1,-1))

@dataclass(frozen=True)
class State:
    n: int
    edges: frozenset
    nonedges: frozenset
    faces: frozenset

def extend_facts(state, edges=(), nonedges=(), faces=(), n=None):
    positive, negative = set(state.edges), set(state.nonedges)
    choices = set(state.faces)
    for f in faces:
        if len(set(f)) != 4:
            return None
        choices.add(cycle(*f))
        positive.update(edge(f[i],f[(i+1)%4]) for i in range(4))
        negative.update((edge(f[0],f[2]), edge(f[1],f[3])))
    positive.update(edge(i,j) for i,j in edges)
    negative.update(edge(i,j) for i,j in nonedges)
    if positive & negative: return None
    return State(state.n if n is None else n, frozenset(positive),
                 frozenset(negative), frozenset(choices))

def neighbors(state):
    result = [set() for i in range(state.n)]
    for a,b in state.edges:
        result[a].add(b); result[b].add(a)
    return result

def codegrees_legal(n, ne):
    return all(len(ne[i] & ne[j]) <= 2-int(j in ne[i]) for i,j in combinations(range(n),2))

def refine(st, setup):
    if st is None or len(st.faces)>setup['faces']: return None
    ne = neighbors(st)
    if not codegrees_legal(st.n,ne): return None
    negatives=set(st.nonedges)
    for f in st.faces:
        for i in range(2):
            cap0=ne[f[i]] & ne[f[i+1]]
            cap1=ne[f[i+2]] & ne[f[(i+3)%4]]
            if cap0 and cap1:
                a,b=next(iter(cap0)),next(iter(cap1))
                if a==b or b in ne[a]:return None
                negatives.add(edge(a,b))
    if setup['low'] and sum(0 in f for f in st.faces)!=2:return None
    if setup['double'] and sum(edge(i,j) in st.edges for i,j in combinations(range(8,12),2))>1:
        return None
    # Monotone propagation: forbidden if the single edge already exceeds a codegree cap.
    for a,b in combinations(range(st.n),2):
        if b in ne[a] or (a,b) in negatives: continue
        ne[a].add(b);ne[b].add(a)
        if not codegrees_legal(st.n,ne):negatives.add((a,b))
        ne[a].remove(b);ne[b].remove(a)
    return State(st.n,st.edges,frozenset(negatives),st.faces)

def candidates(st,ne,a,b,exclude,limit):
    fixed=(ne[a] & ne[b]) - ({exclude} if exclude is not None else set())
    if fixed:return list(sorted(fixed))
    vals=[]
    for x in range(min(st.n+1,limit)):
        if x in (a,b,exclude):continue
        if edge(a,x) in st.nonedges or edge(b,x) in st.nonedges:continue
        vals.append(x)
    return vals

def partner_present(st,ne,x,p,v):
    cap=ne[x] & ne[v]
    if not cap:return False
    w=next(iter(cap))
    for f in st.faces:
        if x not in f:continue
        i=f.index(x)
        if {f[(i+1)%4],f[(i+3)%4]}=={p,w}:return True
    return False

def partner_extensions(st,x,p,v,setup):
    out=[];ne=neighbors(st)
    for w in candidates(st,ne,x,v,None,setup['N']):
        if w==p:continue
        h=extend_facts(st,edges=((x,w),(v,w)),n=max(st.n,w+1))
        if h is None:continue
        nh=neighbors(h)
        if not codegrees_legal(h.n,nh):continue
        for z in candidates(h,nh,p,w,x,setup['N']):
            k=extend_facts(h,faces=((x,p,z,w),),n=max(h.n,z+1))
            k=refine(k,setup)
            if k is not None:out.append(k)
    return out

def tree(start,setup):
    nodes=survivors=0
    def visit(st):
        nonlocal nodes,survivors
        nodes+=1; ne=neighbors(st); cheapest=None
        for f in sorted(st.faces):
            for i,x in enumerate(f):
                if (f,x) in setup['active']:continue
                p,v=f[(i+1)%4],f[(i+3)%4]
                if partner_present(st,ne,x,p,v) or partner_present(st,ne,x,v,p):continue
                branches=partner_extensions(st,x,p,v,setup)+partner_extensions(st,x,v,p,setup)
                if not branches:return
                if cheapest is None or len(branches)<len(cheapest):cheapest=branches
        if cheapest is None:survivors+=1;return
        for new in cheapest:visit(new)
    check=refine(start,setup);assert check is not None
    visit(check)
    return nodes,survivors

def seed_low():
    empty=State(11,frozenset(),frozenset(),frozenset())
    return extend_facts(empty,edges=((0,10),(1,10)),
        nonedges=((4,5),(4,10),(5,10)),
        faces=((0,1,4,2),(0,1,5,3),(2,3,6,4),(3,2,7,5),(2,3,9,8)))

def seed_double():
    K=set()
    for c in range(4):
        for j in (c^1,c^2,4+c//2,6+c%2):K.add(edge(c,j))
    K.update(((4,5),(6,7)))
    no=set(combinations(range(8),2))-K
    ff=[];active=set()
    for c in range(4):
        r,j,z=4+c//2,6+c%2,8+c
        ff.append((c,r,z,j));active.add((cycle(*ff[-1]),c))
        no.update(edge(i,z) for i in range(8) if i not in (r,j))
    return extend_facts(State(12,frozenset(),frozenset(),frozenset()),edges=K,nonedges=no,faces=ff),active

def control():
    # A real counterexample to the *relaxed* inference "local pairing by itself forbids a low".
    # No SRG can contain this graph: 39 edges on 16 vertices violate the standard spectral bound.
    data='0,1,4,2 0,1,5,3 1,4,6,10 1,5,7,12 1,5,11,10 1,12,9,15 2,3,5,7 2,3,6,4 2,3,9,8 2,4,12,7 2,7,11,13 3,5,11,6 3,5,15,9 4,6,9,12 4,6,11,13 6,9,14,11 7,8,9,12 7,11,14,12'
    es='0-1 0-2 0-3 2-3 1-4 2-4 1-5 3-5 3-6 4-6 2-7 5-7 2-8 7-8 3-9 6-9 8-9 0-10 1-10 6-10 5-11 6-11 7-11 10-11 1-12 4-12 7-12 9-12 2-13 4-13 11-13 9-14 11-14 12-14 13-14 1-15 5-15 8-15 9-15'
    ff=[tuple(map(int,q.split(',')))for q in data.split()]
    edges=[tuple(map(int,q.split('-')))for q in es.split()]
    st=extend_facts(State(16,frozenset(),frozenset(),frozenset()),edges=edges,faces=ff)
    out=tree(st,dict(N=16,faces=18,low=True,double=False,active=set()))
    assert out==(1,1)
    assert len(st.edges)==39 and 27*st.n+st.n**2-18*len(st.edges)<0
    print('Positive relaxation control: 16 sites, 18 faces, 39 edges, one closed leaf.')
    # Independently verify that a square of a fully displayed triangular prism is rejected.
    g=extend_facts(State(6,frozenset(),frozenset(),frozenset()),edges=[(0,1),(1,2),(0,2),(3,4),(4,5),(3,5),(0,3),(1,4),(2,5)],faces=[(0,1,4,3)])
    assert refine(g,dict(faces=2,low=False,double=False)) is None
    print('Negative control: an exposed prism on a proposed uncovered face is rejected.')
if __name__=='__main__':
    control()
    one,active=seed_double()
    for st,params,expected in [
        (seed_low(),dict(N=15,faces=12,low=True,double=False,active=set()),(85,0)),
        (one,dict(N=17,faces=13,low=False,double=True,active=active),(90,0))]:
        actual=tree(st,params)
        print('site cap',params['N'],'face cap',params['faces'],'nodes, survivors',actual)
        assert actual==expected

```
