// Direct enumeration of labelled polygon dissections through order 13.
// g++ -std=c++17 -O3 -Wall -Wextra -pedantic minimal.cpp -o /tmp/outer-min
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <set>
#include <stdexcept>
#include <utility>
#include <vector>
using namespace std;

using Edge = pair<int, int>;
using Mask = uint32_t;
constexpr Mask bit(int x) { return Mask(1) << x; }
constexpr int maximum = 13;
struct Search {
    array<Mask, maximum> graph{};
    array<Mask, 24> conflict{};
    array<Mask, 5> colors{};
    vector<Edge> edges, diagonals;
    int n;
    size_t total=0, rejected=0;
    set<vector<Edge>> bad;

    bool color(Mask todo, int used) {
        if (!todo) return true;
        int chosen=-1, limit=6;
        Mask options=0;
        for (Mask left=todo; left; left&=left-1) {
            int i=__builtin_ctz(left);
            Mask avail=0;
            for (int j=0; j<5; ++j) if (!(conflict[i]&colors[j])) avail |= bit(j);
            if (!avail) return false;
            int count=__builtin_popcount(avail);
            if (count<limit || (count==limit && __builtin_popcount(conflict[i])>
                                                   __builtin_popcount(conflict[chosen]))) {
                limit=count;
                chosen=i;
                options=avail;
            }
        }
        for (int j=0; j<min(used+1,5); ++j) if (options&bit(j)) {
            colors[j] |= bit(chosen);
            bool ok=color(todo^bit(chosen), max(used,j+1));
            colors[j] ^= bit(chosen);
            if (ok) return true;
        }
        return false;
    }

    void test() {
        ++total;
        int m=int(edges.size());
        if (m>2*n-3) throw runtime_error("crossing");
        conflict.fill(0);
        for (int i=0; i<m; ++i) for (int j=0; j<i; ++j) {
            auto [a,b]=edges[i];
            auto [c,d]=edges[j];
            if (a==c || a==d || b==c || b==d ||
                ((graph[a]&bit(c)) && (graph[b]&bit(d))) ||
                ((graph[a]&bit(d)) && (graph[b]&bit(c)))) {
                conflict[i] |= bit(j);
                conflict[j] |= bit(i);
            }
        }
        if (!color(bit(m)-1,0)) {
            ++rejected;
            bad.insert(edges);
        }
    }

    void add(int i, int j) {
        graph[i] |= bit(j);
        graph[j] |= bit(i);
        edges.emplace_back(i,j);
    }

    void enumerate(int start) {
        test();
        for (int i=start; i<int(diagonals.size()); ++i) {
            auto [u,v]=diagonals[i];
            if (__builtin_popcount(graph[u])==5 || __builtin_popcount(graph[v])==5) continue;
            bool legal=true;
            for (int j=n; j<int(edges.size()); ++j) {
                auto [a,b]=edges[j];
                // The candidates are lexicographically ordered, so a <= u.
                if (a<u && u<b && b<v) { legal=false; break; }
            }
            if (!legal) continue;
            add(u,v);
            enumerate(i+1);
            graph[u] ^= bit(v);
            graph[v] ^= bit(u);
            edges.pop_back();
        }
    }

    void run(int size) {
        n=size;
        for (int i=0; i<n-1; ++i) add(i,i+1);
        add(0,n-1);
        for (int i=0; i<n; ++i) for (int j=i+2; j<n; ++j)
            if (i || j<n-1) diagonals.emplace_back(i,j);
        enumerate(0);
        set<vector<Edge>> expected;
        if (n==13) {
            const vector<Edge> model={{0,2},{0,3},{0,4},{4,6},{4,8},{6,8},{8,12},{9,12},{10,12}};
            for (int sign : {-1,1}) for (int k=0; k<n; ++k) {
                auto copy=edges;
                for (auto [u,v]:model) {
                    int a=(k+sign*u+n)%n, b=(k+sign*v+n)%n;
                    copy.emplace_back(min(a,b),max(a,b));
                }
                sort(copy.begin()+n,copy.end());
                expected.insert(copy);
            }
        }
        cout << n << " vertices, " << total << " dissections, " << rejected << " rejected\n" << flush;
        if (bad!=expected || bad.size()!=rejected) throw runtime_error("unexpected obstruction");
    }
};

int main() {
    for (int n=3; n<=13; ++n) Search{}.run(n);
}
