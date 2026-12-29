// Check every placement of the top label in a separate, reproducible search.
#include <algorithm>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <memory>
#include <stdexcept>
#include <string>
#include <vector>

using Word = std::uint64_t;
constexpr unsigned minimums[] = {
    1,1,2,4,8,17,36,75,160,351,726,1600,3365,7326,15731,33817
};
constexpr int bits = 27;
struct Entry {
    Word key;
    unsigned value;
};
std::unique_ptr<Entry[]> table;
unsigned sums[17];
int last, top;
unsigned cap;
long long nodes=0;
std::vector<Word> ties;

unsigned bound(int n, int k, Word w) {
    if (!k) return 1;
    if (!w) return minimums[k];
    Word key = w | (Word(n)<<60) | (Word(k)<<56);
    Word h = ((key ^ (key >> 32)) * 0x9e3779b97f4a7c15ULL) >> (64-bits);
    Entry& entry = table[h];
    if (k<=14 && entry.key==key) return entry.value;
    unsigned total = 0;
    Word small=0,power=1,hole=0;
    for (int i=0; i<k; ++i) {
        int digit=(w >> (4*i)) & 15;
        total+=bound(n-1,i,small+digit*hole);
        if (digit==n) hole=power;
        else small+=power*digit;
        power<<=4;
    }
    if (!hole) total+=bound(n-1,k,w);
    total=std::max(total,minimums[k]);
    if (k<=14) entry={key,total};
    return total;
}

// The top car is stored separately, so the other labels fit in four bits.
void search(int next, Word w, unsigned free) {
    ++nodes;
    unsigned score=0;
    Word small=0,power=1,hole=0;
    for (int i=0; i<last; ++i) {
        Word digit=(w >> (4*i)) & 15;
        score+=bound(last-1,i,small+digit*hole);
        if (score+sums[last]-sums[i+1]>cap) return;
        if (i==top) hole=power;
        else small+=power*digit;
        power<<=4;
    }
    if (!next) {
        if (score<cap) {cap=score;ties.clear();}
        ties.push_back(w);
        return;
    }
    for (unsigned mask=free;mask;mask&=mask-1) {
        int pos=__builtin_ctz(mask);
        search(next-1,w | (Word(next) << (4*pos)),free^(1u<<pos));
    }
}

int main(int argc, char** argv) {
    if (argc!=4) throw std::runtime_error("need length, top position (1-based), cap");
    last=std::stoi(argv[1]);
    top=std::stoi(argv[2])-1;
    cap=std::stoul(argv[3]);
    if (last<2 || last>16 || top<0 || top>=last)
        throw std::runtime_error("invalid arguments");
    for (int j=1;j<=last;++j) sums[j]=sums[j-1]+minimums[j-1];
    table=std::make_unique<Entry[]>(Word{1}<<bits);
    search(last-1,0,((1u<<last)-1)^(1u<<top));
    std::cout<<last<<" place "<<top+1<<" bound "<<cap<<" count "<<ties.size()
             <<" nodes "<<nodes<<" seconds "<<double(std::clock())/CLOCKS_PER_SEC<<std::endl;
    for (Word w:ties) {
        for (int i=0;i<last;++i)
            std::cout<<(i==top?last:int((w>>(4*i))&15))<<(i+1==last?'\n':' ');
    }
}
