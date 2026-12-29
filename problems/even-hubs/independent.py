"""A second construction from the desired hub increments, without edge generation."""
from collections import Counter
from itertools import accumulate


def test(h):
    n=2*h
    # Order the cycle in the natural hub order for these sums.
    cycle=[i//2+1 if i%2==0 else n-i//2 for i in range(n)]
    delta=[n+1+(-1)**i*(h-1)-cycle[i]-cycle[i-1] for i in range(n)]
    running=list(accumulate(delta))
    assert running[-1]==0
    offset=sum(running)//n
    wanted=Counter(x-offset for x in running)
    # Sum the displacement distributions of three interval reflections.
    spectrum=Counter()
    for length in [h,h-1,1]:
        spectrum.update(range(1-length,length,2))
    assert wanted==spectrum
    assert wanted[0]==2


if __name__=='__main__':
    for h in range(2,1001):
        test(h)
    print('All even lengths from 4 through 2000.')
