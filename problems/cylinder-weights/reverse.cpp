// Second check. Reverse the row order in the input. Compute prefix costs
// at each cell, then test returns by meeting in the middle.
#include "transfer.hpp"
#include <numeric>

Costs prefix;
using List = std::vector<Id>;

void forward() {
    for (int r=0; r<period; ++r) prefix[r].assign(layers[r].offsets.size()-1,0);
    for (int lap=0; lap<=120; ++lap) {
        bool changed=false;
        for (int r=0; r<period; ++r) {
            const auto& a=layers[r];
            auto& next=prefix[(r+1)%period];
            for (Id i=0; i<prefix[r].size(); ++i) {
                int val=prefix[r][i]+3*int(a.offsets[i]>>31)-7*int(r==period-1);
                Id end=a.offsets[i+1] & ~start;
                for (Id p=a.offsets[i] & ~start; p<end; ++p) {
                    auto& cost=next[a.edges[p]];
                    if (lap==120) assert(cost<=val);
                    if (cost>val) {
                        cost=val;
                        changed=true;
                    }
                }
            }
        }
        if (!changed) {
            std::cout << "All forward inequalities verified at sweep " << lap+1 << std::endl;
            return;
        }
    }
    assert(false);
}

template<class Callback>
void tight(int r, Id i, Callback yield) {
    const Layer& a=layers[r];
    const auto& next=prefix[(r+1)%period];
    int val=prefix[r][i]+3*int(a.offsets[i]>>31)-7*int(r==period-1);
    for (Id p=a.offsets[i]&~start; p<(a.offsets[i+1]&~start); ++p)
        if (next[a.edges[p]]==val) yield(a.edges[p]);
}

// Remove vertices having no surviving tight successor. This is safe for
// walks of every length, and differs from the predecessor test in nine.cpp.
std::array<List,period> live;
std::array<std::vector<unsigned char>,period> alive;
void trim() {
    for (int r=0; r<period; ++r) {
        live[r].resize(prefix[r].size());
        std::iota(live[r].begin(), live[r].end(), 0);
        alive[r].assign(live[r].size(),1);
    }
    for (;;) {
        bool changed=false;
        for (int r=period-1; r>=0; --r) {
            Id n=0;
            for (Id i:live[r]) {
                bool keep=false;
                tight(r,i,[&](Id j) { keep |= alive[(r+1)%period][j]!=0; });
                if (keep) live[r][n++]=i;
                else {alive[r][i]=0; changed=true;}
            }
            live[r].resize(n);
        }
        if (!changed) break;
    }
}

using Graph = std::vector<List>;
Graph compress() {
    Graph graph(live[0].size());
    List names(prefix[0].size());
    for (Id i=0; i<graph.size(); ++i) names[live[0][i]]=i;
    for (Id i=0; i<graph.size(); ++i) {
        List v{live[0][i]};
        for (int r=0; r<period; ++r) {
            List w;
            for (Id j:v) tight(r,j,[&](Id k) {
                if (alive[(r+1)%period][k]) w.push_back(k);
            });
            std::sort(w.begin(),w.end());
            w.erase(std::unique(w.begin(),w.end()),w.end());
            v.swap(w);
        }
        for (Id j:v) graph[i].push_back(names[j]);
    }
    return graph;
}

void advance(List& v,const Graph& g,List& marks,Id index) {
    List out;
    for (Id i:v) for (Id j:g[i]) if (marks[j]!=index) {
        marks[j]=index;
        out.push_back(j);
    }
    v.swap(out);
}

int main() {
    build();
    forward();
    trim();
    auto g=compress();
    Graph rev(g.size());
    for (Id i=0; i<g.size(); ++i) for (Id j:g[i]) rev[j].push_back(i);
    std::cout << g.size() << " surviving cuts in the reversed scan" << std::endl;
    List in(g.size()),out(g.size());
    for (Id m:{3,6,9,12,15}) {
        Id count=0, id=0;
        for (Id i=0; i<g.size(); ++i) {
            List a{i},b{i};
            for (Id l=0; l<m/2; ++l) advance(a,g,out,++id);
            for (Id l=m/2; l<m; ++l) advance(b,rev,in,++id);
            for (Id j:a) if (in[j]==id) {++count; break;}
        }
        std::cout << "Length " << m << ", returning cuts " << count << std::endl;
        assert((count>0)==(m==9 || m==12));
    }
}
