// Exact exclusions for T17 and T22. C++20. Keep assertions enabled.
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
#include <utility>
#include <vector>
using namespace std;

using Mask = bitset<484>;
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
        int area=rows*rows;
        vector<vector<Tile>> start(area);
        for (auto &t:tiles) for (int i=0; i<area; ++i) if (t.cells[i]) {
            start[i].push_back(t);
            break;
        }
        // Exact keys even when the masks extend beyond one machine word.
        using State=pair<string,int>;
        set<State> states={{Mask().to_string(),0}};
        for (int i=0; i<area; ++i) {
            set<State> next;
            for (auto &[key,d]:states) {
                Mask m(key);
                if (m[i]) next.emplace(key,d);
                else for (auto &[p,w]:start[i])
                    if (d+w<=limit && (p&m).none()) next.emplace((p|m).to_string(),d+w);
            }
            states.swap(next);
        }
        vector<vector<Mask>> ans(limit+1);
        for (auto &[key,d]:states) ans[d].emplace_back(key);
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

int main() {
    check22();
    check17();
}
