"""Compute all fibers of each iterate by modular powering."""
from collections import Counter
def v2(x):
    return (x&-x).bit_length()-1
cases=0
inputs=0
for b in range(4,66,2):
    for m in range(1,9):
        M=b**m
        if M>85000:
            break
        v=v2(b)
        u=v2(b-2)
        c=b>>v
        f=[pow(b-1,x,M) for x in range(M)]
        it=list(range(M))
        for j in range(m+2):
            size=(2**max(1,m*v-j*(u+v-1))*c**(m-j) if j<=m else 1)
            counts=Counter(it)
            assert len(counts)==size and set(counts.values())=={M//size}
            assert all(z==it[i%size] for i,z in enumerate(it))
            it=[f[x] for x in it]
            cases+=1
            inputs+=M
print("Images verified",cases)
print("Individual values",inputs)
