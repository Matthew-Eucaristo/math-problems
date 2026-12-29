// Independent replay for q=5,6. C++17, no graph library or external data.
// Run from the directory containing blocks.txt, without -DNDEBUG.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <utility>
#include <vector>
using namespace std;
#ifdef NDEBUG
#error Keep assertions enabled
#endif

using Mask = uint64_t;
using Edge = pair<int, int>;
using List = vector<int>;
Mask bit(int i) { assert(0 <= i && i < 64); return Mask(1) << i; }
int size_of(Mask x) {
    int s = 0;
    for (; x; x &= x-1) ++s;
    return s;
}
int first(Mask x) {
    assert(x);
    int i = 0;
    while (!(x & 1)) { x >>= 1; ++i; }
    return i;
}
struct Graph {
    int n;
    array<Mask, 64> a{};
    explicit Graph(int order = 0): n(order) { assert(n >= 0 && n <= 64); }
    bool has(int i, int j) const { return a[i] & bit(j); }
    int deg(int i) const { return size_of(a[i]); }
    void add(int i, int j) {
        assert(i < n && j < n && i != j && !has(i,j));
        a[i] |= bit(j);
        a[j] |= bit(i);
    }
    void remove(int i, int j) {
        assert(has(i,j));
        a[i] ^= bit(j);
        a[j] ^= bit(i);
    }
    int attach(int v) { int u = n++; add(v,u); return u; }
};

// List paths of the cubic graph, keeping their full vertex sets.
struct Route { int start, last, len; Mask set; };
void paths(const Graph& g, Route r, vector<Route>& out, int q, bool& too_long) {
    if (r.len > q) { too_long = true; return; }
    out.push_back(r);
    for (Mask x = g.a[r.last] & ~r.set; x && !too_long; x &= x-1) {
        int i = first(x);
        paths(g, {r.start,i,r.len+1,r.set|bit(i)}, out, q, too_long);
    }
}
vector<Route> collect(const Graph& g, int q, bool& too_long) {
    vector<Route> out;
    for (int i=0; i<g.n && !too_long; ++i) paths(g,{i,i,1,bit(i)},out,q,too_long);
    return out;
}
struct Census {
    int q;
    long long total = 0, plain = 0, mixed = 0;
    explicit Census(int threshold): q(threshold) {}
    void verify(const Graph& g, const vector<Route>& routes, const List& low, Mask up, bool upper) {
        int n = g.n;
        List best(n);
        vector<List> avoid(n,List(n));
        for (Route r: routes) {
            int k = low[r.start]+r.len;
            int b = r.last;
            if (k+int(bool(up & bit(b))) > q) return;
            best[b] = max(best[b],k);
            for (int i=0; i<n; ++i)
                if (!(r.set & bit(i))) avoid[i][b] = max(avoid[i][b],k);
        }
        for (int i=0; i<n; ++i) {
            if (upper && low[i]==2 && best[i]<q-1) return;
            if (up & bit(i)) continue;
            if (upper && best[i]!=q) return;
            for (int j=0; j<n; ++j) if (j != i) {
                if (low[j]==2 && avoid[i][j]<q-1) return;
                if (!(up & bit(j)) && !g.has(i,j) && max(avoid[i][j],avoid[j][i])<q) return;
            }
        }
        int pairs = count(low.begin(),low.end(),2);
        if (!upper) {
            ++plain;
            for (int i=0; i<n; ++i) assert(g.deg(i)==n-1 && low[i]==low[0]);
            assert(n==1 || (n==2 && !pairs) || (n==3 && (!pairs || q==5)) || n==4);
            return;
        }
        ++mixed;
        if (size_of(up) < n) {
            assert(q==5 && !up && n==3 && pairs==3);
            for (int i=0; i<n; ++i) assert(g.deg(i)==2);
        } else if (pairs) {
            assert(pairs==2 && n==q-3);
            for (int i=0; i<n; ++i) assert(g.deg(i)==(low[i]==2 ? 1 : 2));
        }
    }
    void label(const Graph& g, const vector<Route>& routes, const List& bound, List& low,
               int i, Mask up, bool upper) {
        if (i==g.n) { verify(g,routes,low,up,upper); return; }
        int slots = 3-g.deg(i);
        // Assign the actual number of each sort of outside neighbor.
        for (int large=0; large<=(upper ? slots : 0); ++large)
            for (int doubles=0; doubles<=slots-large; ++doubles) {
                low[i] = doubles ? 2 : (slots>large ? 1 : 0);
                if (low[i]<=bound[i]) label(g,routes,bound,low,i+1,up|(large ? bit(i) : 0),upper);
            }
    }
    void bfs(Graph g, int v) {
        bool too_long = false;
        auto routes = collect(g,q,too_long);
        if (too_long) return;
        if (v==g.n) {
            ++total;
            List bound(g.n,q), low(g.n);
            for (Route e: routes) bound[e.start] = min(bound[e.start],q-e.len);
            for (bool u: {false,true}) label(g,routes,bound,low,0,0,u);
            return;
        }
        // Breadth-first naming. Connect v to any subset of vertices
        // still in the queue, then append all newly discovered neighbors.
        neighbors(g,v,v+1);
    }
    void neighbors(Graph& g, int v, int start) {
        int n = g.n;
        for (int i=start; i<n && g.deg(v)<3; ++i) if (g.deg(i)<3) {
            g.add(v,i);
            neighbors(g,v,i+1);
            g.remove(v,i);
        }
        bfs(g,v+1);
        while (g.deg(v)<3) {
            g.attach(v);
            bfs(g,v+1);
        }
        while (g.n>n) { g.remove(v,g.n-1); --g.n; }
    }
    void run() {
        bfs(Graph(1),0);
        assert(total==(q==5 ? 219 : 1619));
        assert(plain==(q==5 ? 8 : 7) && mixed==(q==5 ? 22 : 36));
        cout<<"q="<<q<<" BFS shapes "<<total<<", accepted assignments "<<plain<<", "<<mixed<<endl;
    }
};

bool visit(const Mask* next, Mask choices, Mask used, int needed) {
    if (needed==1) return choices!=0;
    for (Mask x=choices; x; x &= x-1) {
        int i = first(x);
        if (visit(next,next[i]&~used,used|bit(i),needed-1)) return true;
    }
    return false;
}
bool six(const Graph& g) {
    Mask next[64]{};
    int d[64];
    for (int i=0; i<g.n; ++i) d[i] = g.deg(i);
    for (int i=0; i<g.n; ++i) {
        for (Mask x=g.a[i]; x; x &= x-1) {
            int j = first(x);
            if (d[j]>=d[i]) next[i] |= bit(j);
        }
    }
    return visit(next,g.n==64 ? ~Mask(0) : bit(g.n)-1,0,6);
}
bool insertion(Graph& g, int i, int j) {
    if (g.has(i,j)) return true;
    g.add(i,j);
    bool ok=six(g);
    g.remove(i,j);
    return ok;
}
bool test(Graph& g, int visible) {
    if (six(g)) return false;
    for (int i=0; i<visible; ++i)
        for (int j=0; j<i; ++j) if (!insertion(g,i,j)) return false;
    return true;
}

// An alternative high graph enumeration. First give each mixed cubic
// vertex one designated upper neighbor. Put in the pair-bearing edges.
// Fill all other high edges as an unrestricted subset of allowed pairs.
struct Residual {
    long long labeled=0, screened=0, finished=0;
    bool tri;
    int n, s, leaf, loop, b, h, r, extra, singles;
    List deg, full, slots;
    Graph core;
    vector<Edge> possible;
    int first_other() const { return h+2*r; }

    void attach_stubs(Graph& g, List& stubs) {
        for (int i=h; i<first_other(); ++i) {
            int x=g.attach(i);
            g.attach(x);
            stubs.push_back(x);
        }
        if (tri) {
            int u=g.n;
            g.n+=3;
            for (int i=0; i<3; ++i) {
                g.add(u+i,u+(i+1)%3);
                g.attach(g.attach(u+i));
            }
        }
    }
    void finish(Graph g, List unused) {
        if (unused.empty()) {
            ++finished;
            assert(g.n==n);
            for (int i=0; i<b; ++i) assert(g.deg(i)==deg[i]);
            assert(!test(g,n));
            return;
        }
        int v=unused.back();
        unused.pop_back();
        for (int j=0; j<int(unused.size()); ++j) {
            Graph next=g;
            int a=next.attach(v);
            int b_end=next.attach(unused[j]);
            next.add(a,b_end);
            List left=unused;
            left.erase(left.begin()+j);
            finish(next,left);
        }
    }
    void fill(Graph g, int start) {
        int i=0;
        while (i<b && !slots[i]) ++i;
        if (i<b) {
            for (int j=max(i+1,start); j<b; ++j) if (slots[j]) {
                Graph next=g;
                next.add(next.attach(i),j);
                --slots[i]; --slots[j];
                fill(next,slots[i] ? j : 0);
                ++slots[i]; ++slots[j];
            }
            return;
        }
        if (leaf) g.attach(0);
        if (loop) { int x=g.attach(0); g.add(x,g.attach(0)); }
        int visible=g.n;
        Graph approximate=g;
        List stubs;
        attach_stubs(approximate,stubs);
        for (int k=0; k<b; ++k) assert(approximate.deg(k)==deg[k]);
        // Each two-vertex pendant path copies the incoming prefix
        // of a pair. Raising its inner vertex can only overestimate
        // availability at the other owner.
        if (!test(approximate,visible)) return;
        if (tri) {
            int first_tri=visible+2*int(stubs.size());
            for (int k=0; k<visible; ++k)
                if (!insertion(approximate,k,first_tri)) return;
            for (int x:stubs) for (int k=0; k<b; ++k)
                if (!insertion(approximate,k,x)) return;
            assert(false);
        }
        List owners;
        for (int j=h; j<first_other(); ++j) owners.push_back(j);
        finish(g,owners);
    }
    void screen() {
        if (leaf || loop)
            for (int i=1; i<h; ++i) {
                bool rises=false;
                for (int j=0; j<i; ++j) if (deg[j]>deg[i] && core.has(i,j)) rises=true;
                if (!rises) return;
            }
        ++labeled;
        slots=full;
        for (int i=0; i<b; ++i) slots[i]-=core.deg(i);
        assert(*min_element(slots.begin(),slots.end())>=0);
        assert(accumulate(slots.begin(),slots.end(),0)==2*singles);
        if (*max_element(slots.begin(),slots.end())>singles) return;
        Graph high=core;
        for (int i=0; i<b; ++i) for (int k=0; k<slots[i]; ++k) high.attach(i);
        if (leaf) high.attach(0);
        if (loop) { int x=high.attach(0); high.add(x,high.attach(0)); }
        List stubs;
        attach_stubs(high,stubs);
        for (int k=0; k<b; ++k) assert(high.deg(k)==deg[k]);
        if (!test(high,b)) return;
        ++screened;
        fill(core,0);
    }
    void edges(int pos, int need) {
        if (!need) { screen(); return; }
        for (int k=pos; k+need<=int(possible.size()); ++k) {
            auto [i,j]=possible[k];
            if (core.deg(i)<full[i] && core.deg(j)<full[j]) {
                core.add(i,j);
                edges(k+1,need-1);
                core.remove(i,j);
            }
        }
    }
    void designate(int v, int minimum) {
        if (v==b) {
            possible.clear();
            for (int i=0; i<b; ++i) if (full[i]>core.deg(i))
                for (int j=i+1; j<b; ++j) if (full[j]>core.deg(j) && !core.has(i,j))
                    possible.emplace_back(i,j);
            edges(0,extra);
        } else if (v<first_other()) {
            for (int k=minimum; k<h*h; ++k) {
                int i=k/h, j=k%h;
                if (i>j || core.deg(i)>=full[i] || core.deg(j)+int(i==j)>=full[j]) continue;
                core.add(i,v);
                core.add(j,v+1);
                designate(v+2,v+2==first_other() ? 0 : k);
                core.remove(i,v);
                core.remove(j,v+1);
            }
        } else {
            for (int i=minimum; i<h; ++i) if (core.deg(i)<full[i]) {
                core.add(i,v);
                designate(v+1,i);
                core.remove(i,v);
            }
        }
    }
    void degree_lists(int v, int sum, int cap) {
        if (v<h) {
            for (int x=4; x<=cap && sum-x>=4*(h-v-1); ++x) {
                if ((leaf || loop) && v==1 && x==cap) continue;
                deg[v]=x;
                degree_lists(v+1,sum-x,x);
            }
            return;
        }
        if (sum) return;
        for (r=0; h+2*r<=b; ++r) {
            singles=n-b-2*r-leaf-2*loop;
            if (singles<0) break;
            int high_edges=s+b-singles-r-loop;
            extra=high_edges-(b-h)-r;
            if (extra<0 || ((leaf || loop) && extra<h-1)) continue;
            core=Graph(b);
            full=deg;
            full[0]-=leaf+2*loop;
            for (int i=h; i<first_other(); i+=2) {
                core.add(i,i+1);
                --full[i]; --full[i+1];
            }
            designate(h,0);
        }
    }
    void run() {
        // Read the proposed answer as starting edge counts, without
        // using the defect table or enumerating pieces by cost.
        const int first_size[]={12,13,14,27,16,17,18,19,8,9,10,11};
        const int first_edges[]={15,19,20,36,21,24,24,27,12,12,15,16};
        for (int flag=0; flag<2; ++flag) {
            tri=flag;
            for (n=tri ? 5 : 6; n<=35; ++n) {
                int i=n%12;
                int limit=first_edges[i]+15*((n-first_size[i])/12);
                if (!tri && n==6) limit=14;
                if (!tri && n==7) limit=13;
                if (!tri && n==15) limit=20;
                for (s=1; n+s<limit; ++s) {
                    for (leaf=0; leaf<=1-flag; ++leaf) for (loop=0; loop<=1-flag-leaf; ++loop)
                        for (b=1; b<=min(n-leaf-2*loop,2*s+leaf-1); ++b)
                            for (h=1; h<=min(b,2*s+leaf-b); ++h) {
                                deg.assign(b,3);
                                degree_lists(0,2*s+leaf-b+3*h,n-1);
                            }
                }
            }
        }
        assert(labeled==668857 && screened==9445 && finished==23);
        cout<<"Designated cores "<<labeled<<", high tests passed "<<screened
            <<", full completions "<<finished<<endl;
    }
};
Graph combine(Graph a, const Graph& b) {
    int start=a.n;
    a.n+=b.n;
    for (int v=0; v<b.n; ++v)
        for (int u=0; u<v; ++u) if (b.has(u,v)) a.add(start+u,start+v);
    return a;
}
void blocks() {
    ifstream input("blocks.txt");
    array<Graph,16> x;
    int sizes[]={4,6,7,8,9,10,11,12,13,14,15};
    int counts[]={6,14,13,12,12,15,16,15,19,20,20};
    string row;
    for (int i=0; i<11; ++i) {
        int n=sizes[i];
        assert(getline(input,row));
        istringstream line(row);
        int key;
        assert(line>>key && key==n);
        Graph g(n);
        int k=0;
        for (int code; line>>hex>>code; ++k) g.add(code/16,code%16);
        assert(k==counts[i] && test(g,n));
        x[n]=g;
    }
    for (int n:sizes) {
        auto g=combine(x[n],x[12]);
        assert(test(g,g.n)==(n!=15));
    }
    for (int n:{8,9,10}) {
        auto g=combine(x[n],x[9]);
        assert(test(g,g.n));
    }
    cout<<"Blocks and every required pair passed."<<endl;
}
int main() {
    blocks();
    Census(5).run();
    Census(6).run();
    Residual().run();
}
