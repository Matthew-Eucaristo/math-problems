"""Slice the cone with integer inequalities and reconstruct both series."""
from math import comb


def simplex(k):
    # At last coordinate j, z_i is bounded below by -a_i*j/20,
    # and sum(z_i)+11*j/20 <= k. Count all integral z_i above their floors.
    for j in range(20*k+1):
        lo = [-(j//20)]*4+[-(6*j//20)]
        room = (20*k-11*j)//20-sum(lo)
        if room>=0:
            yield comb(room+5,5)


def main():
    Q=[sum(simplex(k)) for k in range(22)]
    totals=[]
    fixed=[]
    for k in range(len(Q)):
        totals.append(sum((u+1)**2*Q[k-u] for u in range(k+1)))
        fixed.append(sum((u+1)*Q[k-u] for u in range(0,k+1,2)))
    assert totals[:2]==[1,12] and fixed[:2]==[1,8]
    for counts,sign in ((totals,1),(fixed,-1)):
        for factor in [1]*9+[sign]:
            counts[:]=[counts[0]]+[b-factor*a for a,b in zip(counts,counts[1:])]
    assert sum(totals)==40 and totals[2]==6
    assert all(a==b==0 for a,b in zip(totals[8:],fixed[8:]))
    assert all((a-b)%2==0 for a,b in zip(totals,fixed))
    assert (totals[4]-fixed[4])//2==-1
    print("First 22 coefficients by slices. Degree four",totals[4],fixed[4])


if __name__=='__main__':
    main()
