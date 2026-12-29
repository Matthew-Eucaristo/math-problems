// At least one heavy vertex. C++20, deterministic row search.
// A mask is a set of vertices. A row is its three neighbor sets.
#include <algorithm>
#include <bit>
#include <functional>
#include <iostream>
#include <stdexcept>

namespace {
constexpr int limit = 12;
int n, a, all, size_of[1 << limit], adj[limit][3], flag[limit], light[3];
int lower[limit][3], upper[limit][3];
long long nodes;

int bit(int i) { return 1 << i; }
int first(int s) { return std::countr_zero(unsigned(s)); }

bool degree_bounds() {
    for (int v = 0; v < n; ++v)
        for (int c = 0; c < 3; ++c)
            lower[v][c] = flag[v] == c ? a+1 : 0;
    for (;;) {
        for (int v = 0; v < n; ++v) {
            int slack = n-1 - lower[v][0] - lower[v][1] - lower[v][2];
            if (slack < 0) return false;
            for (int c = 0; c < 3; ++c)
                upper[v][c] = std::min(lower[v][c] + slack, flag[v] == c ? n-1 : a);
        }
        bool changed = false;
        for (int v = 0; v < n; ++v) for (int c = 0; c < 3; ++c) {
            if (flag[v] == c) continue;
            // A c-neighbor y reaches at most d_c(y)-1 further vertices.
            // Count y itself only if it is light.
            int reach[limit]{};
            for (int y = 0; y < n; ++y)
                if (v != y) reach[y] = upper[y][c] - (flag[y] == c);
            std::sort(reach, reach+limit, std::greater<int>());
            int need = size_of[light[c]]-1, d = 0;
            while (need > 0 && d < n) need -= reach[d++];
            if (need > 0 || d > upper[v][c]) return false;
            if (d > lower[v][c]) {
                lower[v][c] = d;
                changed = true;
            }
        }
        if (!changed) return true;
    }
}

// A complete candidate c-neighborhood of i, before committing row i.
bool possible(int i, int c, int neighbors) {
    if (size_of[neighbors] < lower[i][c] || size_of[neighbors] > upper[i][c])
        return false;
    if (flag[i] == c) return true;
    const int past = bit(i)-1;
    int targets = light[c] & ~(neighbors | bit(i));
    for (int s = neighbors & past; s && targets; s &= s-1)
        targets &= ~adj[first(s)][c];
    if (!targets) return true;
    const int via = neighbors & ~past;
    // All previous rows are known, even their edges to future vertices.
    for (int s = targets & past; s; s &= s-1)
        if (!(adj[first(s)][c] & via)) return false;
    int capacity = 0;
    for (int s = via; s; s &= s-1) {
        const int y = first(s);
        capacity += upper[y][c] - size_of[adj[y][c]] - 1;  // include iy now
    }
    return capacity >= size_of[targets & ~past];
}

// Every edge incident to the prefix has been committed. Use only necessary
// conditions on the complete graph induced by the remaining set.
bool feasible(int rem) {
    const int past = all ^ rem;
    int forced[limit][3]{};
    for (int c = 0; c < 3; ++c) {
        for (int s = past & light[c]; s; s &= s-1) {
            const int neighbors = adj[first(s)][c];
            int targets = light[c] & rem & ~neighbors;
            for (int t = neighbors & past; t && targets; t &= t-1)
                targets &= ~adj[first(t)][c];
            if (!targets) continue;
            // Each remaining neighbor must make up the deficit left if
            // all the other neighbors use every available edge.
            int spare = -size_of[targets];
            for (int t = neighbors & rem; t; t &= t-1) {
                const int y = first(t);
                spare += upper[y][c] - size_of[adj[y][c]];
            }
            if (spare < 0) return false;
            for (int t = neighbors & rem; t; t &= t-1) {
                const int y = first(t);
                forced[y][c] = std::max(forced[y][c], upper[y][c] - spare);
            }
        }
    }
    int require[3]{}, supply[3]{}, heavy[3]{};
    for (int s = rem; s; s &= s-1) {
        const int v = first(s);
        int need[3], slack = size_of[rem]-1;
        for (int c = 0; c < 3; ++c) {
            const int known = adj[v][c], d = size_of[known];
            if (d > upper[v][c]) return false;
            need[c] = std::max({0, forced[v][c]-d, lower[v][c]-d});
            if (flag[v] != c) {
                // Every earlier light non-neighbor still out of reach
                // requires a hit in its remaining neighborhood.
                int common = rem & ~bit(v);
                for (int t = past & light[c] & ~known; t; t &= t-1) {
                    const int row = adj[first(t)][c];
                    if (row & known) continue;
                    if (!(row & rem)) return false;
                    common &= row;
                    need[c] = std::max(need[c], common ? 1 : 2);
                }
            }
            if (d + need[c] > upper[v][c]) return false;
            slack -= need[c];
        }
        if (slack < 0) return false;
        for (int c = 0; c < 3; ++c) {
            if (flag[v] == c) {
                require[c] += need[c];
                ++heavy[c];
            } else {
                supply[c] += std::min(need[c]+slack, upper[v][c]-size_of[adj[v][c]]);
            }
        }
    }
    // An edge can meet two heavy demands only inside one heavy class.
    int twice = size_of[rem] * (size_of[rem]-1);
    for (int c = 0; c < 3; ++c) {
        const int internal = heavy[c] * (heavy[c]-1);
        if (require[c] > internal + supply[c]) return false;
        twice += internal - 2*require[c];
    }
    return twice >= 0;
}

int color(int j, int x, int y) {
    return (x & bit(j)) ? 0 : (y & bit(j)) ? 1 : 2;
}

void search(int i) {
    ++nodes;
    if (i == n) throw std::runtime_error("Surviving coloring");
    const int rem = all ^ (bit(i+1)-1);
    int tied = 0;
    for (int j = i+2; j < n; ++j)
        if (flag[j-1] == flag[j] && adj[j-1][0] == adj[j][0] && adj[j-1][1] == adj[j][1])
            tied |= bit(j);
    // Within tied groups the new colors must be nondecreasing.
    for (int x = rem; x >= 0; x = x ? (x-1) & rem : -1) {
        if (x & tied & ~(x << 1)) continue;
        const int X = adj[i][0] | x;
        if (!possible(i, 0, X)) continue;
        const int rest = rem ^ x;
        for (int y = rest; y >= 0; y = y ? (y-1) & rest : -1) {
            if (y & tied & ~((x | y) << 1)) continue;
            const int z = rest ^ y, Y = adj[i][1] | y;
            if (!possible(i, 1, Y) || !possible(i, 2, adj[i][2] | z)) continue;
            if (i && flag[i-1] == flag[i]) {
                const int diff = ((X ^ adj[i-1][0]) | (Y ^ adj[i-1][1])) & ~(bit(i) | bit(i-1));
                if (diff && color(first(diff), X, Y) < color(first(diff), adj[i-1][0], adj[i-1][1]))
                    continue;
            }
            auto toggle = [&]() {
                adj[i][0] ^= x;
                adj[i][1] ^= y;
                adj[i][2] ^= z;
                for (int j = i+1; j < n; j++) adj[j][color(j, x, y)] ^= bit(i);
            };
            toggle();
            if (feasible(rem)) search(i+1);
            toggle();
        }
    }
}

void check(int order) {
    n = order;
    a = n/2-1;
    all = bit(n)-1;
    nodes = 0;
    int profiles = 0;
    for (int m = 0; m <= all; m++) size_of[m] = std::popcount(unsigned(m));
    for (int x = 0; 3*x <= n; x++)
        for (int y = x; 2*y+x <= n; y++)
            for (int z = std::max(y, 1); z+y+x <= n; z++) {
                ++profiles;
                for (int c = 0; c < 3; ++c) light[c] = all;
                for (int v = 0; v < n; ++v) {
                    flag[v] = v < x ? 0 : v < x+y ? 1 : v < x+y+z ? 2 : -1;
                    if (flag[v] != -1) light[flag[v]] ^= bit(v);
                }
                if (degree_bounds() && feasible(all)) search(0);
            }
    std::cout << n << " vertices, " << profiles << " profiles, " << nodes
              << " nodes, no survivor" << std::endl;
}
}  // namespace

int main() {
    for (int order : {6, 8, 10, 12}) check(order);
}
