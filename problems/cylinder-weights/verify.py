from functools import cache
@cache
def sets(k,z):
 x,y,d=z
 if k==1: return {frozenset([z])}
 t=1-2*d
 return {A|B for j in range(1,k//2+1) for A in sets(k-j,z)
  for w in ((x,y,1-d),(x-t,y,1-d),(x,y-t,1-d))
  for B in sets(j,w) if not A&B}
def profiles(h):
 V=set()
 for k in range(1,9):
  for d in range(2):
   for A in sets(k,(0,0,d)):
    a=min(y for x,y,c in A)
    b=max(y for x,y,c in A)
    for z in range(-a,h-b):
     v=[0]*(2*h)
     for x,y,c in A:
      v[2*(y+z)+c]+=1
     V.add(tuple(v))
 return V
def check(h,dual,cap,den,rows):
 V=profiles(h)
 counts=[0]*(2*h)
 total=0
 for line in rows.splitlines():
  s,m=line.split()
  t=tuple(map(int,s))
  assert t in V
  m=int(m)
  counts=[a+m*b for a,b in zip(counts,t)]
  total+=m
 assert counts==[den]*(2*h)
 assert total*cap==den*sum(dual)
 assert max(sum(a*b for a,b in zip(t,dual)) for t in V)==cap
 print(f'Height {h}: {len(V)} distinct profiles. Tight ratio {total}/{den}.')
if __name__=='__main__':
 check(5,[9,0,4,-2,4,4,-2,4,0,9],22,44,"""0000000112 4
0000002222 6
0000012122 12
0000221200 4
0000221210 4
0121220000 8
2110000000 3
2122000000 6
2212100000 12
2310000000 1""")
 check(7,[13,0,8,-4,8,3,3,3,3,8,-4,8,0,13],34,34,"""00000000000132 2
00000000002212 6
00000000002222 3
00000000012122 6
00000000221210 4
00000022220000 4
00000121220000 6
00002212100000 6
00002222000000 4
01212200000000 4
21220000000000 6
22121000000000 6
22220000000000 3
23100000000000 2""")
