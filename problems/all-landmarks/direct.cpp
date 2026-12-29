// Independent check of the 16 direct graphs. Run from this directory.
// c++ -O3 -std=c++20 direct.cpp -o /tmp/check-landmarks && /tmp/check-landmarks
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Mask = std::uint32_t;
using Row = std::array<Mask, 3>;

void require(bool ok) {
    if (!ok) throw std::runtime_error("Invalid graph or failed resolution test");
}

Mask check(std::string line, int n) {
    std::istringstream tokens(line);
    int size;
    require(bool(tokens >> size) && size == n);
    std::vector<std::vector<int>> d(n, std::vector<int>(n, n+1));
    for (int i = 0; i < n; ++i) d[i][i] = 0;
    for (std::string e; tokens >> e;) {
        require(e.size() == 2);
        const int i = e[0]-'a', j = e[1]-'a';
        require(0 <= i && i < j && j < n && d[i][j] > n);
        d[i][j] = d[j][i] = 1;
    }
    for (int k = 0; k < n; ++k)
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < n; ++j)
                d[i][j] = std::min(d[i][j], d[i][k]+d[k][j]);

    std::vector<Row> layers(n, Row{});
    for (int i = 0; i < n; ++i)
        for (int j = 0; j < n; ++j) {
            require(d[i][j] <= 3);
            if (d[i][j] < 3) layers[i][d[i][j]] |= Mask(1) << j;
        }
    // Most candidates fail already on the vertices with eccentricity two.
    std::sort(layers.begin(), layers.end(), [](Row x, Row y) {
        return std::popcount(x[1] | x[2]) > std::popcount(y[1] | y[2]);
    });
    const Mask end = Mask(1) << n;
    std::vector<Mask> seen(2*(n+1)*(n+1));
    for (Mask s = 0; s < end; ++s) {
        bool resolved = true;
        for (const auto& row : layers) {
            // Keep counts at 0, 1 and 2. Subtract from |s| to recover 3.
            const int key = (std::popcount(row[0] & s)*(n+1)
                           + std::popcount(row[1] & s))*(n+1)
                           + std::popcount(row[2] & s);
            if (seen[key] == s+1) {
                resolved = false;
                break;
            }
            seen[key] = s+1;
        }
        require(resolved == (s+1 == end));
    }
    return end;
}

int main() {
    std::ifstream first("blocks.txt"), other("examples.txt");
    std::uint64_t count = 0;
    std::string line;
    for (int n = 11; n <= 26; ++n) {
        require(bool(std::getline(n == 11 ? first : other, line)));
        count += check(line, n);
    }
    require(count == 134215680);
    std::cout << "Only the full sets resolve. Checked " << count << " subsets.\n";
}
