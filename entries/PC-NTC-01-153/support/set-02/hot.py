E = {0}
for r in range(6):
    E = {2*x + i*3**r for x in E for i in (0, 1)}
B = sorted(x for x in E if 140 <= x <= 525)
assert (B[0], B[-1]) == (140, 525)
assert max(y-x for x,y in zip(B, B[1:])) <= 19

def check(K, n, steps):
    states = {tuple(range(n))}
    total = 0
    for _ in range(steps):
        total += len(states)
        nxt = set()
        for S in states:
            for b in range(3):
                P = {2*x + K*i + b - j for x in S
                     for i in (0,1) for j in (0,1)}
                Q = sorted(y//3 for y in P if y % 3 == 0)
                assert Q
                t = K//2
                if any(Q[h+t-1] == Q[h] + t-1
                       for h in range(len(Q)-t+1)):
                    continue
                nxt.add(tuple(x-Q[0] for x in Q))
        states = nxt
    assert not states
    return total

for K,n,steps,total in [(16,3,13,966), (32,9,8,128),
                        (64,20,6,77), (128,41,6,153),
                        (256,84,6,144)]:
    assert check(K,n,steps) == total

print('Recovery checks passed')
