// Independent type-table elimination for a=6,7,8,9. No degree iteration.
#include <algorithm>
#include <array>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
using Counts = std::array<std::array<int, 3>, 4>;
int a, n, L, size[4];
Counts r{};
std::vector<Counts> options[4];

void generate(int type, int target) {
    if (target < 4) {
        int s = size[target] - (type == target);
        for (int x = 0; x <= s; x++) for (int y = 0; y <= s-x; y++) {
            r[target] = {x, y, s-x-y};
            generate(type, target+1);
        }
        return;
    }
    int d[3]{};
    for (int k = 0; k < 3; k++) {
        for (int t = 0; t < 4; t++) d[k] += r[t][k];
        if ((d[k] >= n-1-a) != (type == k)) return;
    }
    for (int c = 0; c < 3; c++) for (int k = c+1; k < 3; k++) {
        if (c == type || k == type) continue;
        int p = r[k][c], q = r[c][k];
        if (L*(d[c]-p+d[k]-q) > d[c]*d[k]-p*q) return;
    }
    options[type].push_back(r);
}

bool possible() {
    for (int t = 0; t < 4; ++t) {
        options[t].clear();
        if (!size[t]) continue;
        generate(t, 0);
        if (options[t].empty()) return false;
    }
    for (;;) {
        int cap[4][3][4]{};
        for (int t = 0; t < 4; ++t) for (int k = 0; k < 3; ++k) {
            for (int s = 0; s < 4; ++s) cap[t][k][s] = -1;
            for (const auto& m : options[t]) {
                int reach = -1 + L*(t != k);
                for (int j = 0; j < 4; ++j) if (j != k) reach += m[j][k];
                for (int s = 0; s < 4; ++s)
                    if (s != k && m[s][k])
                        cap[t][k][s] = std::max(cap[t][k][s], reach);
            }
        }
        bool changed = false;
        for (int s = 0; s < 4; ++s) if (size[s]) {
            auto fails = [s, &cap](const Counts& m) {
                for (int k = 0; k < 3; ++k) if (k != s) {
                    int total = 0;
                    for (int t = 0; t < 4; ++t) if (m[t][k]) {
                        if (cap[t][k][s] < 0) return true;
                        total += m[t][k]*cap[t][k][s];
                    }
                    if (total < L*(n-size[k]-1)) return true;
                }
                return false;
            };
            auto& list = options[s];
            auto old = list.size();
            list.erase(std::remove_if(list.begin(), list.end(), fails), list.end());
            if (list.empty()) return false;
            if (list.size() < old) changed = true;
        }
        if (!changed) break;
    }
    // The two endpoint counts for each colored cut must agree.
    for (int i = 0; i < 4; ++i) for (int j = 0; j < 4; ++j) {
        if (i == j || !size[i] || !size[j]) continue;
        for (int c = 0; c < 3; ++c) {
            int lo = n, hi = 0;
            for (const auto& m : options[i]) lo = std::min(lo, m[j][c]);
            for (const auto& m : options[j]) hi = std::max(hi, m[i][c]);
            if (lo*size[i] > hi*size[j]) return false;
        }
    }
    return true;
}
}  // namespace

int main() {
    for (a = 6; a <= 9; ++a) {
        n = a == 6 ? 15 : 2*a+4;
        L = n-2*a-1;
        int count = 0;
        for (int x = 0; 3*x <= n; x++)
            for (int y = x; x+2*y <= n; y++)
                for (int z = std::max(y, 1); x+y+z <= n; z++) {
                    size[0] = x;
                    size[1] = y;
                    size[2] = z;
                    size[3] = n-x-y-z;
                    ++count;
                    if (possible()) {
                        std::cerr << a << " " << x << " " << y << " " << z << "\n";
                        throw std::runtime_error("Inspect this profile");
                    }
                }
        std::cout << "a = " << a << ", " << count << " nonempty profiles excluded\n";
    }
}
