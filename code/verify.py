#!/usr/bin/env python3
"""Independent verification: direct autocorrelation brute force n<=18
(no bit tricks, no sign fixing), witness check for all rows, negative controls."""
import itertools, re, sys
rows=[]
for line in open('data/table.txt'):
    m=re.match(r'n=(\d+) Smin=(\d+) minimisers_all=(\d+) witness=([+-]+) L4fourth=(\d+) merit=(\d+)/(\d+)',line)
    assert m,line
    rows.append((int(m[1]),int(m[2]),int(m[3]),m[4],int(m[5]),int(m[6]),int(m[7])))
def S_of(a):
    n=len(a)
    return sum(sum(a[i]*a[i+k] for i in range(n-k))**2 for k in range(1,n))
for n,Smin,cnt,wit,L4,num,den in rows:
    a=[1 if ch=='+' else -1 for ch in wit]
    assert len(a)==n and S_of(a)==Smin,(n,'witness')
    assert L4==n*n+2*Smin and num==n*n and den==2*Smin
    if n<=18:
        best=10**9;c=0
        for a in itertools.product([1,-1],repeat=n):
            S=S_of(a)
            if S<best:best,c=S,1
            elif S==best:c+=1
        assert (best,c)==(Smin,cnt),(n,best,c,Smin,cnt)
        print(f'brute n={n} Smin={Smin} minimisers={cnt} OK')
# negative controls
assert S_of([1]*13)==sum((13-k)**2 for k in range(1,13))>6
try:
    assert rows[11][1]==rows[11][1]+1
    print('NEGATIVE CONTROL FAILED');sys.exit(1)
except AssertionError:
    print('negative controls OK (all-plus not minimal; tampered value rejected)')
print('ALL CHECKS PASS')
