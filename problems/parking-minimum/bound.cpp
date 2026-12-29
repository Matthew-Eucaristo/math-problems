// Exact search for minimum fibre sizes in the reverse-bumping scheme. C++17.
#include <algorithm>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint64_t;
struct Entry {
    Word key;
    unsigned value;
};
constexpr int limit = 15;
constexpr Word table_size = Word{1} << 26;
std::unique_ptr<Entry[]> table;
unsigned minimums[limit+1] = {1};
long long nodes = 0;
std::vector<Word> winners;
int length;
unsigned best;
bool descending;

unsigned bound(int n, int k, Word w) {
    if (!k) return 1;
    if (!w) return k < length ? minimums[k] : 0;
    // The last word of length 15 is never stored.
    Word key = w | (Word(n) << 60) | (Word(k) << 56);
    Word h = ((key ^ (key >> 32)) * 0x9e3779b97f4a7c15ULL) >> (64-26);
    Entry& entry = table[h];
    if (k <= limit-1 && entry.key == key) return entry.value;
    unsigned total = 0;
    Word small = 0, power = 1, hole = 0;
    bool complete = true;
    for (int i = 0; i < k; ++i) {
        int digit = (w >> (4*i)) & 15;
        if (digit == 0) complete = false;
        total += bound(n-1, i, small + digit*hole);
        if (digit == n) hole = power;
        else small += power*digit;
        power <<= 4;
    }
    if (!hole && (complete || descending)) total += bound(n-1,k,w);
    if (k < length) total = std::max(total, minimums[k]);
    if (k <= limit-1) entry = {key,total};
    return total;
}

void search(int m, Word w, unsigned used) {
    ++nodes;
    unsigned score = bound(length,length,w);
    if (score > best) return;
    if (m == length) {
        if (score < best) {best = score; winners.clear();}
        winners.push_back(w);
    } else {
        for (int i=1; i<=length; ++i) {
            if (used & (1U<<i)) continue;
            Word digit = descending ? length-m : i;
            int shift = descending ? i-1 : m;
            search(m+1, w | (digit << (4*shift)), used | (1U<<i));
        }
    }
}

int main(int argc, char** argv) {
    int last = argc > 1 ? std::stoi(argv[1]) : 12;
    if (last<1 || last>limit) throw std::runtime_error("N out of range");
    descending = argc > 2 && std::string(argv[2]) == "descending";
    table = std::make_unique<Entry[]>(table_size);
    // Upper bounds only. Each bound must be witnessed, or the run fails.
    const unsigned caps[] = {1,1,2,4,8,17,36,75,160,351,726,1600,3365,7326,15731,33817};
    for (length=1;length<=last;++length) {
        nodes = 0;
        best = caps[length];
        winners.clear();
        search(0,0,0);
        if (winners.empty()) throw std::runtime_error("missing witness");
        minimums[length] = best;
        std::sort(winners.begin(),winners.end());
        std::cout << length << "  " << best;
        for (Word w : winners) {
            std::cout << "  ";
            for (int i=0; i<length; ++i)
                std::cout << "0123456789ABCDEF"[(w >> (4*i)) & 15];
        }
        std::cout << "  nodes " << nodes << "  seconds " << double(std::clock())/CLOCKS_PER_SEC << std::endl;
    }
}
