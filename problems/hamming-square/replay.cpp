// C++17. Recompute the two-coordinate enumeration by group counts and
// recursive row fillings. Integer arithmetic only. This file is independent
// of the bit sets and intermediate tables in verify.py.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <map>
#include <set>
#include <utility>
#include <vector>

namespace {
int q,n,rho,a,bound,total;
std::vector<int> labels;
int low(int x,int y) { return std::max(1,(std::abs(x-y)+bound-1)/bound); }
int high(int x,int y) { return std::min(2*a*x*y/(rho+q),rho*(x+y)/total); }

struct Row {
    int x;
    std::vector<int> others;
    std::set<int> sums;
    // Within each equal-label group, distances may be sorted for a single row.
    void visit(int p,int sq,int weighted,int sum,int last) {
        if (p<0) {
            if (sq==0 && weighted==0) sums.insert(sum);
            return;
        }
        int lo2=0,hi2=0,loW=0,hiW=0;
        for (int j=0;j<=p;++j) {
            int y=others[j],l=low(x,y),h=high(x,y);
            if (y==others[p]) l=std::max(l,last);
            lo2+=l*l; hi2+=h*h;
            loW+=l*y; hiW+=h*y;
        }
        if (sq<lo2 || sq>hi2 || weighted<loW || weighted>hiW) return;
        int y=others[p];
        for (int d=std::max(last,low(x,y)); d<=high(x,y); ++d) {
            visit(p-1,sq-d*d,weighted-d*y,sum+d,(p && others[p-1]==y) ? d : 1);
        }
    }
};

int range_count, row_count, final_count;
void inspect() {
    if (labels.front()==labels.back()) return;
    std::map<int,int> freq;
    for (int v:labels) ++freq[v];
    for (const auto& item:freq) {
        int x=item.first, minimum=0;
        for (const auto& col:freq) {
            int y=col.first, f=col.second-(x==y);
            if (f && low(x,y)>high(x,y)) return;
            minimum+=f*y*low(x,y);
        }
        if (minimum>rho*x) return;
    }
    // In the nonconstant case at least one pair is three or more apart.
    if (rho*(labels[n-1]+labels[n-2])<3*total) return;
    ++range_count;
    std::map<int,std::set<int>> options;
    for (const auto& item:freq) {
        int x=item.first;
        Row row{x,labels,{}};
        row.others.erase(std::find(row.others.begin(),row.others.end(),x));
        row.visit(n-2,a*x*x,rho*x,0,1);
        if (row.sums.empty()) return;
        options[x]=row.sums;
    }
    ++row_count;
    std::set<std::pair<int,int>> sums{{0,0}};
    for (int x:labels) {
        std::set<std::pair<int,int>> next;
        for (int r:options[x]) for (auto [s,t]:sums)
            next.emplace(s+r*x,t+r*(r+q));
        sums.swap(next);
    }
    if (sums.count({rho*total,a*total*total})) {
        ++final_count;
        std::cout << "q=" << q << " a=" << a;
        for (auto [x,f]:freq) std::cout << "  label " << x << " occurs " << f << " times";
        std::cout << '\n';
        if (q==4) assert(a==2 && freq[4]==12 && freq[6]==4);
        else assert(q==5 && a==3 && freq[4]==15 && freq[6]==10);
    }
}

// Pick an occupied label and the number of its occurrences in one step.
void profiles(int next,int size,int squares) {
    if (!size) {
        if (!squares) inspect();
        return;
    }
    for (int x=next; size*x*x<=squares; ++x) {
        if (!labels.empty() && x>labels.back()+bound) break;
        if (a*x*x<n-1) continue;
        if (size*(x+bound*(size-1))*(x+bound*(size-1))<squares) continue;
        if (!labels.empty() && total+size*x>(rho+1)*labels.front()) break;
        for (int k=1;k<=size;++k) {
            labels.push_back(x);
            total+=x;
            profiles(x+1,size-k,squares-k*x*x);
        }
        labels.resize(labels.size()-size);
        total-=size*x;
    }
}
}

int main() {
    for (q=3;q<=5;++q) {
        n=q*q;
        rho=2*q*(q-1);
        range_count=row_count=final_count=0;
        for (a=1;a<=n-2*q;++a) {
            if (rho*(rho+q)%a) continue;
            bool squarefree=true;
            for (int d=2;d*d<=a;++d) if (a%(d*d)==0) squarefree=false;
            if (!squarefree) continue;
            bound=0;
            while (a*(bound+1)*(bound+1)<=n-2*q) ++bound;
            profiles(1,n,rho*(rho+q)/a);
        }
        std::cout << "Stage counts for q=" << q << "  " << range_count << "  "
                  << row_count << "  " << final_count << '\n';
        assert(final_count==(q==3 ? 0 : 1));
    }
}
