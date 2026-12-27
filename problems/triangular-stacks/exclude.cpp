// Exact exclusions for T17, T22, T23, T24 and T29. C++20. Keep assertions enabled.
#ifdef NDEBUG
#error Assertions are part of this check
#endif
#include <algorithm>
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <utility>
#include <vector>
using namespace std;

using Mask = bitset<841>;
using Cell = array<int,3>;
using Shape = vector<int>;
struct Tile { Mask cells; int loss; };
struct Board {
    int n, N;
    vector<Cell> pos;
    map<Cell,int> index;
    vector<Tile> tiles;
    Mask up, full;

    Mask tip(int a, int rows) const {
        Mask m;
        for (int i=0; i<N; ++i) if (pos[i][a]>=n-rows) m.set(i);
        return m;
    }
    Mask band(int a, int rows) const { // side opposite a
        Mask m;
        for (int i=0; i<N; ++i) if (pos[i][a]<rows) m.set(i);
        return m;
    }
    Mask turn(Mask m) const {
        Mask out;
        for (int i=0; i<N; ++i) if (m[i]) {
            auto [x,y,z]=pos[i];
            out.set(index.at({z,x,y}));
        }
        return out;
    }
    explicit Board(int side): n(side), N(n*n) {
        for (int r=0; r<n; ++r) for (int j=0; j<=2*r; ++j) {
            Cell c={n-1-r,j/2,r-(j+1)/2};
            int v=int(pos.size());
            index[c]=v;
            pos.push_back(c);
            full.set(v);
            if (j%2==0) up.set(v);
        }
        assert(int(index.size())==N);
        vector<Shape> edges(N);
        for (int i=0; i<N; ++i) if (!up[i]) {
            for (int a=0; a<3; ++a) {
                auto c=pos[i];
                ++c[a];
                int j=index.at(c);
                edges[i].push_back(j);
                edges[j].push_back(i);
            }
        }
        // Split at the last move from j to i. Each set is rooted at i.
        vector<vector<set<Shape>>> rooted(9, vector<set<Shape>>(N));
        for (int i=0; i<N; ++i) rooted[1][i].insert(Shape{i});
        for (int s=2; s<=8; ++s) for (int i=0; i<N; ++i)
            for (int j:edges[i]) for (int t=1; t<=s/2; ++t)
                for (auto &x:rooted[s-t][i]) for (auto &y:rooted[t][j]) {
                    Shape z(s);
                    auto end=set_union(x.begin(),x.end(),y.begin(),y.end(),z.begin());
                    if (end==z.end()) rooted[s][i].insert(z);
                }
        for (int s=8; s>=1; --s) {
            set<Shape> seen;
            for (auto &group:rooted[s]) for (auto &p:group)
                if (seen.insert(p).second) {
                    Mask m;
                    for (int i:p) m.set(i);
                    int d=4-int((m&up).count());
                    assert(d>=0);
                    tiles.push_back({m,d});
                }
        }
        cout<<"T"<<n<<" distinct footprints "<<tiles.size()<<endl;
    }

    // Record the whole union of footprints touching the tip. Equality
    // of a union AND loss makes two partial partitions interchangeable.
    vector<vector<Mask>> profiles(int rows,int limit) const {
        // Bits are relative to the next cell to scan. Check the window
        // against every actual placement before the search.
        using Window=__uint128_t;  // g++ two-word integer
        int area=rows*rows;
        vector<vector<pair<Window,int>>> start(area);
        for (const auto &[p,d]:tiles) {
            for (int i=0; i<area; ++i) if (p[i]) {
                Window m=0;
                for (int j=i; j<N; ++j) if (p[j]) {
                    assert(j-i<128);
                    m|=Window(1)<<(j-i);
                }
                start[i].emplace_back(m,d);
                break;
            }
        }
        using Levels=vector<vector<Window>>;
        Levels states(limit+1);
        states[0].push_back(0);
        for (int i=0; i<area; ++i) {
            Levels next(limit+1);
            for (int d=0; d<=limit; ++d) for (const auto &m:states[d]) {
                if (m&1) next[d].push_back(m>>1);
                else for (const auto &[p,w]:start[i])
                    if (d+w<=limit && !(p&m)) next[d+w].push_back((p|m)>>1);
            }
            for (auto &v:next) {
                sort(v.begin(),v.end());
                v.erase(unique(v.begin(),v.end()),v.end());
            }
            states.swap(next);
        }
        vector<vector<Mask>> ans(limit+1);
        Mask prefix=tip(0,rows);
        for (int d=0; d<=limit; ++d) for (const auto &m:states[d]) {
            Mask p=prefix;
            for (int i=0; i<128; ++i) if ((m>>i)&1) {
                assert(i+area<N);
                p.set(i+area);
            }
            ans[d].push_back(p);
        }
        return ans;
    }
};

// A relaxed cover of target. The footprints must be disjoint even on
// cells outside target. Permanent occupied cells are filtered once.
struct Search {
    vector<int> order;
    vector<vector<Tile>> opts;
    template<class Allowed>
    Search(const Board &b,Mask occupied,Mask target,Allowed allowed):opts(b.N) {
        target &= ~occupied;
        for (int i=0; i<b.N; ++i) if (target[i]) order.push_back(i);
        for (auto t:b.tiles) if ((t.cells&occupied).none() && allowed(t))
            for (int i:order) if (t.cells[i]) opts[i].push_back(t);
        sort(order.begin(),order.end(),[&](int i,int j){return opts[i].size()<opts[j].size();});
    }
    bool possible(const Mask &used,int budget=0) const {
        int best=1000000, pivot=-1;
        for (int i:order) if (!used[i]) {
            int count=0;
            for (auto &[p,d]:opts[i]) if (d<=budget && (p&used).none())
                if (++count==best) break;
            if (!count) return false;
            if (count<best) { best=count; pivot=i; }
        }
        if (pivot<0) return true;
        for (auto &[p,d]:opts[pivot])
            if (d<=budget && (p&used).none() && possible(used|p,budget-d)) return true;
        return false;
    }
};

void check22() {
    Board b(22);
    assert(b.tiles.size()==26141);
    for (auto &v:b.profiles(11,3)) assert(v.empty());
    for (auto &v:b.profiles(8,2)) assert(v.empty());
    auto lists=b.profiles(9,3);
    for (int i=0; i<3; ++i) assert(lists[i].empty());
    assert(lists[3].size()==8);
    auto core=b.tip(0,9)|b.tip(1,9);
    auto req=b.tip(0,12)|b.tip(1,12);
    Search fill(b,core,req,[](Tile t){return t.loss<=1;});
    int shared=0, tried=0;
    for (auto [p,d]:b.tiles) if (d) {
        if ((p&b.tip(0,9)).any()) assert((p&b.tip(1,11)).none());
        if ((p&req).any()) assert((p&b.tip(2,8)).none());
        if ((p&b.tip(0,11)).none() || (p&b.tip(1,11)).none()) continue;
        assert((p&b.tip(2,11)).none() && (p&core).none());
        ++shared;
        for (auto &x:lists[3]) for (auto &y:lists[3]) {
            auto z=b.turn(y);
            if ((x&z).any() || ((x|z)&p).any()) continue;
            ++tried;
            assert(!fill.possible(x|z|p,1)); // even granting 1 for either shared cost
        }
    }
    assert(shared==19 && tried==1216);
    cout<<"T22 shared choices "<<shared<<", failed tests "<<tried<<endl;
}

void check17() {
    Board b(17);
    assert(b.tiles.size()==14516);
    auto lists=b.profiles(7,4);
    for (int i=0; i<3; ++i) assert(lists[i].empty());
    auto &a=lists[3], &c=lists[4];
    assert(a.size()==40 && c.size()==5242);
    auto A=b.tip(0,7), B=b.tip(1,7), C=b.tip(2,7);
    auto AB=b.band(2,2);
    for (auto [p,d]:b.tiles) {
        if ((p&A).any()) assert((p&B).none() && (p&b.band(0,3)).none());
        if (d && (p&(A|B|C)).none() && (p&AB).any())
            assert((p&(b.band(0,3)|b.band(1,3)|b.tip(2,9))).none());
    }
    auto zero=[](Tile t){return t.loss==0;};
    Search pair33(b,A|B,AB,zero);
    for (auto &x:a) for (auto &y:a) assert(!pair33.possible(x|b.turn(y)));
    // Every 4-tip can extend to nine rows with only zero tiles
    // or footprints meeting another tip (given free here).
    Search extend(b,A,b.tip(0,9),[&](Tile t){
        return t.loss==0 || (t.cells&(B|C)).any();
    });
    erase_if(c,[&](Mask x){return !extend.possible(x,4*17*17);});
    assert(c.size()==980);
    Search mixed(b,A|B,b.band(2,3),zero);
    Search all0(b,A|B|C,b.full,zero);
    Search all1(b,A|B|C,b.full,[&](Tile t){
        return t.loss==0 || (t.loss==1 && (t.cells&AB).any());
    });
    // Put the unique cost (4 or 3) at C. For a C profile z in
    // canonical A coordinates, test CA and BC after cyclic rotation.
    for (bool extra:{true,false}) {
        auto &single=extra?c:a;
        auto &twins=extra?a:c;
        int left=0, right=0, triples=0;
        for (auto &z:single) {
            vector<Mask> xs,ys;
            Mask rz=b.turn(z), atC=b.turn(rz);
            for (auto &w:twins) {
                Mask rw=b.turn(w);
                if (mixed.possible(z|rw)) xs.push_back(w);
                if (mixed.possible(w|rz)) ys.push_back(rw);
            }
            left+=int(xs.size());
            right+=int(ys.size());
            for (auto &x:xs) for (auto &y:ys) {
                ++triples;
                auto used=x|y|atC;
                if (extra) assert(!all1.possible(used,1));
                else assert(!all0.possible(used));
            }
        }
        cout<<"T17 "<<(extra?"334":"344")<<" pairs "<<left<<","<<right
            <<", rejected triples "<<triples<<endl;
        assert(left==1564 && right==1564 && triples==(extra?880:36708));
    }
}

// A trace retains exactly those occupied cells which a side test sees.
struct Traces {
    unordered_map<Mask,int> index;
    vector<Mask> masks;
    int id(const Mask &p) {
        auto [it,fresh]=index.emplace(p,int(masks.size()));
        if (fresh) masks.push_back(p);
        return it->second;
    }
};

// Test AB, BC, CA in cyclic order. Each test may choose its own extension.
void sides(int n, size_t numTiles, const vector<size_t> &expected) {
    Board b(n);
    assert(b.tiles.size()==numTiles);
    Mask A=b.tip(0,11), B=b.tip(1,11), C=b.tip(2,11);
    auto core=A|B|C;
    for (const auto &t:b.tiles) {
        if ((t.cells&A).any()) assert((t.cells&B).none());
        if ((t.cells&C).any()) assert((t.cells&b.band(2,6)).none());
    }
    auto lists=b.profiles(11,4);
    for (int d=0; d<4; ++d) assert(lists[d].empty());
    using Oriented=pair<Mask,Mask>;
    vector<Oriented> live;
    for (const auto &m:lists[4]) live.emplace_back(m,b.turn(m));
    assert(live.size()==70372);
    int width=2;
    for (size_t count:expected) {
        Mask band=b.band(2,++width)&~core;
        Search fill(b,core,band,[](Tile t){return t.loss==0;});
        Mask view=band;
        for (int i:fill.order) for (const auto &t:fill.opts[i]) view|=t.cells;
        Traces out,in;
        vector<pair<int,int>> labels;
        for (const auto &[a,r]:live)
            labels.emplace_back(out.id(a&view),in.id(r&view));

        // Row i of fits lists the incoming traces compatible with
        // outgoing trace i. The capacity is checked, never a cutoff.
        using Row=bitset<2048>;
        int m=int(out.masks.size()), k=int(in.masks.size());
        assert(m<=int(Row().size()) && k<=int(Row().size()));
        vector<Row> fits(m), turns(k), back(m);
        for (auto [x,y]:labels) { turns[y].set(x); back[x].set(y); }
        vector<Row> next(m),prev(k);
        for (int x=0; x<m; ++x) for (int y=0; y<k; ++y) {
            const auto &u=out.masks[x], &v=in.masks[y];
            if ((u&v).any() || !fill.possible(u|v)) continue;
            fits[x].set(y);
            next[x]|=turns[y];
            prev[y]|=back[x];
        }

        // For fixed profile i, choose the outgoing trace of j among
        // successors of i. It must fit an incoming trace of some k
        // that can precede i. Repeated indices are allowed.
        vector<Oriented> keep;
        for (size_t i=0; i<labels.size(); ++i) {
            auto [x,y]=labels[i];
            for (int j=0; j<m; ++j)
                if (next[x][j] && (fits[j]&prev[y]).any()) {
                    keep.push_back(live[i]);
                    break;
                }
        }
        live.swap(keep);
        cout<<"T"<<n<<" width "<<width<<", trace counts "<<m<<"/"<<k
            <<", surviving profiles "<<live.size()<<endl;
        assert(live.size()==count);
    }
    assert(live.empty());
}

// If the budget is 13, some side must run between two tips of
// loss four with no outside positive footprint touching that side.
void cleanSide(int n, int h, size_t total, const vector<size_t> &counts) {
    Board b(n);
    int last=3+int(counts.size());
    Mask A=b.tip(0,h), B=b.tip(1,h), C=b.tip(2,h), core=A|B|C;
    auto ab=b.band(2,last), bc=b.band(0,last), ca=b.band(1,last);
    for (const auto &[p,d]:b.tiles) {
        assert((p&A).none() || (p&B).none());
        assert((p&C).none() || (p&ab).none());
        if (d && (p&core).none())
            assert((p&ab).none() || (p&bc).none() || (p&ca).none());
    }
    auto lists=b.profiles(h,4);
    for (int d=0; d<4; ++d) assert(lists[d].empty());
    auto &tips=lists[4];
    assert(tips.size()==total);
    cout<<"T"<<n<<" profiles at "<<h<<" rows "<<total<<endl;
    vector<Mask> rotated;
    rotated.reserve(total);
    for (auto &p:tips) rotated.push_back(b.turn(p));

    // Each trace on the wider view has a unique restriction to the
    // previous one. Refine only pairs that passed the narrower test.
    Mask old;
    vector<pair<Mask,Mask>> live={{Mask(),Mask()}};
    int width=3;
    for (size_t count:counts) {
        Mask band=b.band(2,++width)&~core;
        Search fill(b,core,band,[](Tile t){return t.loss==0;});
        Mask view=band;
        for (int i:fill.order) for (const auto &t:fill.opts[i]) view|=t.cells;
        assert((old&~view).none());
        using Groups=unordered_map<Mask,unordered_set<Mask>>;
        Groups left,right;
        for (size_t i=0; i<total; ++i) {
            left[tips[i]&old].insert(tips[i]&view);
            right[rotated[i]&old].insert(rotated[i]&view);
        }
        vector<pair<Mask,Mask>> keep;
        for (const auto &[x,y]:live)
            for (const auto &u:left.at(x)) for (const auto &v:right.at(y))
                if ((u&v).none() && fill.possible(u|v)) keep.emplace_back(u,v);
        live.swap(keep);
        cout<<"T"<<n<<" width "<<width<<", surviving trace pairs "<<live.size()<<endl;
        assert(live.size()==count);
        old=view;
    }
    assert(live.empty());
}

int main() {
    check22();
    check17();
    sides(23,28874,{7327,984,0});
    sides(24,31743,{10967,1205,653,0});
    cleanSide(29,14,871760,{1252,1876,1008,0});
}
