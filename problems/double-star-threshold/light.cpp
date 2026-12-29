// All three colors light everywhere. C++20, no graph library.
#include <array>
#include <bit>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
constexpr int limit = 12;
using Graph = std::array<int, limit>;
int n, all, degree[limit], sizes[1 << limit], degree_sum[1 << limit];
Graph row{}, red{}, blue{}, moved{}, image{}, allowed{};
std::vector<Graph> shapes;
long long placements;

int bit(int v) { return 1 << v; }
int first(int mask) { return std::countr_zero(unsigned(mask)); }

// Generate one color with a prescribed nonincreasing degree list.
// Among degree-preserving relabelings choose a lexicographically maximal
// upper triangle. Local tests may leave more than one copy.
void generate(int i) {
    if (i == n) {
        shapes.push_back(row);
        return;
    }
    const int need = degree[i] - sizes[row[i]];
    int can = 0, must = 0, tied = 0;
    for (int j = i + 1; j < n; j++) {
        const int left = degree[j] - sizes[row[j]];
        if (left < 0 || left > n-i-1) return;
        if (left) can |= bit(j);
        if (left == n-i-1) must |= bit(j);
        if (j > i+1 && degree[j-1] == degree[j] && row[j-1] == row[j])
            tied |= bit(j);
    }
    if (sizes[can] < need || sizes[must] > need) return;
    for (int x = can; x >= 0; x = x ? (x-1) & can : -1) {
        const int neighbors = row[i] | x;
        if (sizes[x] != need || (x & must) != must) continue;
        if (x & tied & ~(x << 1)) continue;
        if (degree_sum[neighbors] < n-1) continue;
        if (i && degree[i] == degree[i-1]) {
            int diff = (neighbors ^ row[i-1]) & ~(bit(i) | bit(i-1));
            if (diff && (neighbors & bit(first(diff)))) continue;
        }
        bool ok = true;
        for (int j = 0; j < i; j++)
            if (!(neighbors & (row[j] | bit(j)))) ok = false;
        if (!ok) continue;

        row[i] ^= x;
        for (int y = x; y; y &= y-1) row[first(y)] ^= bit(i);
        generate(i+1);
        for (int y = x; y; y &= y-1) row[first(y)] ^= bit(i);
        row[i] ^= x;
    }
}

// Embed blue into the complement of red by trying all bijections.
void fit(int i, int free) {
    if (i == n) {
        placements++;
        Graph green{};
        for (int v = 0; v < n; v++) green[v] = all ^ bit(v) ^ red[v] ^ moved[v];
        for (int v = 0; v < n; v++)
            for (int w = 0; w < v; w++)
                if (!(green[v] & (green[w] | bit(w)))) return;
        throw std::runtime_error("Surviving placement. Inspect its green degrees.");
    }
    const int past = blue[i] & (bit(i)-1);
    int choices = free & allowed[i];
    for (int y = past; y; y &= y-1)
        choices &= ~red[image[first(y)]];
    for (int x = choices; x; x &= x-1) {
        const int v = first(x);
        image[i] = v;
        moved[v] = 0;
        for (int y = past; y; y &= y-1) {
            const int w = image[first(y)];
            moved[v] |= bit(w);
            moved[w] |= bit(v);
        }
        fit(i+1, free ^ bit(v));
        for (int y = past; y; y &= y-1)
            moved[image[first(y)]] ^= bit(v);
    }
}

void check(int order) {
    n = order;
    all = bit(n)-1;
    shapes.clear();
    placements = 0;
    const int min_edges = n == 10 ? 15 : 21;
    const int max_edges = n == 10 ? 15 : 22;
    int at_min = 0;
    for (int m = 0; m <= all; m++) sizes[m] = std::popcount(unsigned(m));
    for (int high = 0; high <= n; high++) {
        for (int middle = 0; middle + high <= n; middle++) {
            const int twice = 3*n + 2*high + middle;
            if (twice % 2 || twice > 2*max_edges) continue;
            for (int i = 0; i < n; i++)
                degree[i] = i < high ? 5 : i < high+middle ? 4 : 3;
            if (degree[0] > n/2-1) continue;
            for (int m = 1; m <= all; m++)
                degree_sum[m] = degree_sum[m & (m-1)] + degree[first(m)];
            const int before = int(shapes.size());
            generate(0);
            const int count = int(shapes.size()) - before;
            if (count && twice < 2*min_edges)
                throw std::runtime_error("Unexpected sparser graph");
            if (twice == 2*min_edges) at_min += count;
        }
    }
    // Swapping the two colors and inverting a placement gives the reverse order.
    for (int u = 0; u < int(shapes.size()); u++) {
        red = shapes[u];
        for (int v = 0; v <= u; v++) {
            blue = shapes[v];
            for (int i = 0; i < n; i++) {
                allowed[i] = 0;
                for (int j = 0; j < n; j++)
                    if (sizes[blue[i]] + sizes[red[j]] <= n-1-3)
                        allowed[i] |= bit(j);
            }
            fit(0, all);
        }
    }
    std::cout << n << " vertices, " << at_min << " at " << min_edges << " edges, "
              << shapes.size() << " shapes, " << placements << " placements, no survivor\n";
}
}  // namespace

int main() {
    check(10);
    check(12);
}
