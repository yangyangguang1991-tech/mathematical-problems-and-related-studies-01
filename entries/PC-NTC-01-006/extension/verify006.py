"""Finite parts of the four-point inequality. Python 3.10 or later."""
from collections import defaultdict
from itertools import combinations
from math import comb

def require(test):
    if not test:
        raise ArithmeticError("a finite assertion failed")

def patterns(c):
    # The key is the number of unordered collisions.
    result = defaultdict(list)
    for n4 in range(c + 1):
        for n3 in range((4*c - 4*n4)//3 + 1):
            for n2 in range((4*c - 4*n4 - 3*n3)//2 + 1):
                n1 = 4*c - 4*n4 - 3*n3 - 2*n2
                n = n1 + n2 + n3 + n4
                if n1 < 2 or n1+n2 < 4 or n1+n2+n3 < 6 or n < c+3:
                    continue
                result[n2 + 3*n3 + 6*n4].append((n,n4,n3))
    return result

def moment_test():
    # The stronger inequality 2*y - x >= 8 also suffices for h below 8.
    survivors = set()
    for c in range(6,17):
        for k,records in patterns(c).items():
            for h in (8,9,10):
                if k > (1 if h == 10 else 2)*comb(c,2):
                    continue
                for x,t,j in records:
                    if t >= 2 and c < t+4:
                        continue
                    if h == 10 and any(c < 4*r-comb(r,2) for r in range(2,t+1)):
                        continue
                    if h == 10 and t >= 1 and j > comb(c-4,2):
                        continue
                    for y,u,_ in records:
                        if t and y < t+h-1 and h != 8:
                            continue
                        if u and x < u+h-1 and h != 8:
                            continue
                        if 2*y-x < h:
                            survivors.add((h,c,t,j))
    print("Moment candidates (h, c, full, triple)", sorted(survivors))
    require(survivors == {(9,6,2,j) for j in (0,1,2,3)}
                         | {(9,7,3,j) for j in (0,1)}
                         | {(9,8,4,j) for j in (0,1)}
                         | {(10,6,1,1)}
                         | {(10,7,2,j) for j in (0,1,2)})

def direct_test():
    # Translate the first full sum to zero. The second sum is a difference of E.
    count = defaultdict(int)
    least = {}
    for triple in combinations(range(1,28),3):
        E = (0,) + triple
        h = len({u+v for u in E for v in E})
        if h not in (9,10):
            continue
        for z in sorted({u-v for u in E for v in E if u != v}):
            for length in ((4,) if h == 9 else (3,4)):
                for F in combinations(E,length):
                    C = {-u for u in E} | {z-v for v in F}
                    if len(C) != length+3-(h == 9):
                        continue
                    X = {u+v for u in C for v in E}
                    Y = {u-v for u in C for v in E}
                    key = h,len(C)
                    slack = 2*len(Y)-len(X)-h
                    require(slack >= 0)
                    count[key] += 1
                    least[key] = min(least.get(key,slack),slack)
    print("Configurations (h, c), count, minimum slack")
    for key in sorted(count):
        print(key,count[key],least[key])
    require(count == {(9,6):1544, (10,6):82512, (10,7):27504})
    require(least == {(9,6):0, (10,6):0, (10,7):1})

if __name__ == "__main__":
    moment_test()
    direct_test()
