// g++ -std=c++17 -O3 scan.cpp -o scan && ./scan 250
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <unordered_map>
#include <vector>
using namespace std;

struct Result {
    int g, outcome, period;
    bool high_y;
};

Result analyze(int x, int y, int z) {
    vector<unsigned char> g;
    unordered_multimap<uint64_t, int> saved;
    uint64_t h = 0, base = 239, factor = 1;
    for (int i = 0; i < z; ++i) factor *= base;
    for (int n = 0; ; ++n) {
        if (n >= 50000000) {
            cerr << "state limit exceeded: " << x << ' ' << y << ' ' << z << endl;
            exit(3);
        }
        int mask = 0;
        for (int s : {x,y,z}) if (n >= s) mask |= 1 << g[n-s];
        int value = 0;
        while (mask & (1 << value)) ++value;
        g.push_back(value);
        h = h*base + value;
        if (n >= z) h -= g[n-z]*factor;
        // Sparse sampling saves memory. Always take every z-th complete state.
        if (n+1 < z || ((h & 31) && (n+1)%z)) continue;
        auto range = saved.equal_range(h);
        for (auto it = range.first; it != range.second; ++it) {
            int a = it->second;
            // Compare all z labels even when fingerprints coincide.
            if (!equal(g.begin()+a-z+1, g.begin()+a+1, g.begin()+n-z+1)) continue;
            int shift = n-a;
            int i = a-z;
            while (i >= 0 && g[i] == g[i+shift]) --i;
            int grundy = i+1;
            while (i >= 0 && (g[i] == 0) == (g[i+shift] == 0)) --i;
            int outcome = i+1;
            bool edge = false;
            for (int j = a+1; j <= n; ++j)
                if (g[j] >= 2 && g[j-y] >= 2) edge = true;
            return {grundy, outcome, shift, edge};
        }
        saved.emplace(h, n);
    }
}

int main(int argc, char** argv) {
    int limit = argc == 2 ? atoi(argv[1]) : 50;
    if (limit < 3 || limit > 250) return 2;
    int total = 0, transient = 0, delta = 0, denom = 1;
    for (int z = 3; z <= limit; ++z)
        for (int y = 2; y < z; ++y)
            for (int x = 1; x < y; ++x) {
                Result r = analyze(x,y,z);
                ++total;
                transient += r.g > 0;
                if (r.high_y) {
                    cout << "high y-edge in tail " << x << ' ' << y << ' ' << z << endl;
                    return 1;
                }
                int gap = r.g - r.outcome;
                if (int64_t(gap)*denom > int64_t(delta)*z) {
                    delta = gap;
                    denom = z;
                    cout << "record " << x << ' ' << y << ' ' << z << " preperiods "
                         << r.g << ' ' << r.outcome << " gap " << delta << '/' << z << endl;
                }
            }
    cout << total << " triples, " << transient << " positive Grundy preperiods, "
         << "no high y-edge on a cycle" << endl;
    auto r = analyze(4099,8204,8220);
    cout << "larger example: " << r.g << ' ' << r.outcome << " gap "
         << r.g-r.outcome << ", certified shift " << r.period << endl;
    return 0;
}
