// C++17, standard library. Enumerate connected suppressed multigraphs,
// subdivide them and test the minimal polynomial degree using integers.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <numeric>
#include <utility>
#include <vector>
namespace {
using Edge=std::pair<int,int>;
using Edges=std::vector<Edge>;
constexpr int limit=41; // 5 branch vertices + 7*5 internal vertices + 1 leaf
int k,leaf,degree[limit],adj[limit][limit],dist[limit][limit],length[7];
int kernels,checked,hits;
Edges pairs,edges;

bool canonical() {
    std::vector<int> p(k);
    std::iota(p.begin(),p.end(),0);
    do {
        Edges renamed;
        for (auto [u,v]:edges) renamed.push_back(std::minmax(p[u],p[v]));
        std::sort(renamed.begin(),renamed.end());
        if (renamed<edges) return false;
    } while (std::next_permutation(p.begin()+leaf,p.end()));
    return true;
}

bool kernel() {
    int deg[5]={leaf,0,0,0,0};
    bool seen[5]={true};
    for (auto [u,v]:edges) { ++deg[u]; ++deg[v]; }
    for (int v=0;v<k;++v) if (deg[v]<3) return false;
    for (int i=0;i<k;++i)
        for (auto [u,v]:edges) if (seen[u]||seen[v]) seen[u]=seen[v]=true;
    for (int v=0;v<k;++v) if (!seen[v]) return false;
    return canonical();
}

void join(int u,int v) {
    adj[u][degree[u]++]=v;
    adj[v][degree[v]++]=u;
}

int expand() {
    int n=k;
    std::fill_n(degree,limit,0);
    if (leaf) join(0,n++);
    for (int i=0;i<k+2;++i) {
        auto [u,v]=edges[i];
        for (int j=1;j<length[i];++j) { join(u,n); u=n++; }
        join(u,v);
    }
    assert(n<=limit);
    for (int start=0;start<n;++start) {
        int q[limit]={start},end=1;
        int *d=dist[start];
        std::fill_n(d,n,-1);
        d[start]=0;
        for (int i=0;i<end;++i) {
            int u=q[i];
            for (int j=0;j<degree[u];++j) {
                int v=adj[u][j];
                if (d[v]<0) { d[v]=d[u]+1; q[end++]=v; }
            }
        }
        assert(end==n);
    }
    return n;
}

bool three(int n) {
    // For D^3 = a D^2 + b D + c I, eliminate c at (0,0) and b
    // at an edge (0,w). Every remaining equation is y = a x.
    long long X=0,Y=0;
    int sq0=0,cu0=0,sqw=0,cuw=0;
    const int w=adj[0][0];
    for (int i=0;i<n;++i) {
        int sq[limit]={},cu[limit]={};
        for (int t=0;t<n;++t)
            for (int j=0;j<n;++j) sq[j]+=dist[i][t]*dist[t][j];
        for (int t=0;t<n;++t)
            for (int j=0;j<n;++j) cu[j]+=sq[t]*dist[t][j];
        if (i==0) { sq0=sq[0]; cu0=cu[0]; sqw=sq[w]; cuw=cu[w]; }
        for (int j=i;j<n;++j) {
            long long x=sq[j]-(i==j?sq0:1LL*sqw*dist[i][j]);
            long long y=cu[j]-(i==j?cu0:1LL*cuw*dist[i][j]);
            if (x==0) {
                if (y!=0) return false;
            } else if (X==0) {
                X=x; Y=y;
            } else if (x*Y!=y*X) return false;
        }
    }
    return X!=0;
}

void subdivide(int i) {
    if (i<k+2) {
        // Parallel paths have unordered lengths. At most one can be an edge.
        int lo=(i && edges[i-1]==edges[i])?std::max(2,length[i-1]):1;
        for (int t=lo;t<=6;++t) {length[i]=t;subdivide(i+1);}
        return;
    }
    ++checked;
    int n=expand();
    if (three(n)) {
        ++hits;
        std::cout<<"Hit with leaf flag "<<leaf<<" and paths";
        for (int j=0;j<k+2;++j)
            std::cout<<" "<<edges[j].first<<edges[j].second<<"/"<<length[j];
        std::cout<<"\n";
    }
}

void enumerate(int a) {
    if (edges.size()==std::size_t(k+2)) {
        if (kernel()) { ++kernels; subdivide(0); }
        return;
    }
    for (int i=a;i<int(pairs.size());++i) {
        edges.push_back(pairs[i]);
        enumerate(i);
        edges.pop_back();
    }
}
}
int main() {
    for (leaf=0;leaf<=1;++leaf) {
        for (k=2;k<=4+leaf;++k) {
            pairs.clear();
            for (int i=0;i<k;++i) for (int j=i+1;j<k;++j) pairs.emplace_back(i,j);
            kernels=checked=hits=0;
            enumerate(0);
            std::cout<<"leaf "<<leaf<<"  k "<<k<<"  kernels "<<kernels
                     <<"  checked "<<checked<<"  hits "<<hits<<std::endl;
        }
    }
}
