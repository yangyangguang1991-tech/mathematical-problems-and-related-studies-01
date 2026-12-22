"""Independent common-parameter check via partition counts and exact Descartes tests."""
from math import comb

def reverse_shift(a):
    # Coefficients of p(1+x).
    a = list(a)
    for j in range(len(a)-2,-1,-1):
        for i in range(j,len(a)-1):
            a[i] += a[i+1]
    return a

def roots(a):
    v = [x > 0 for x in a if x]
    assert v
    changes = sum(x != y for x,y in zip(v,v[1:]))
    if changes < 2:
        return changes
    assert sum(a)
    return roots(reverse_shift(a))+roots(reverse_shift(a[::-1])[::-1])

# For a partition into k blocks, store the distribution of the number
# of crossing pairs with weight (k-1)! and sign (-1)**(k-1).
# First peel an indicated block. The remaining k-1 blocks can be
# cyclically ordered, and marking their first block adds k-1 choices.
table = [{}]
for n in range(1,27):
    t = {(1,0):1}
    for j in range(1,n):
        c = comb(n-1,j-1)
        for (k,i),v in table[n-j].items():
            key = k+1,i+j*(n-j)
            t[key] = t.get(key,0)-k*c*v
    table.append(t)
    a = [0]*(comb(n,2)+1)
    for (k,i),v in t.items():
        a[i] += v*(-1)**i
    z = roots(a)
    assert z == int(n%4 in [0,3])
    print(n,z)
