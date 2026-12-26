from collections import Counter
from dataclasses import dataclass
from functools import lru_cache
from itertools import chain

@dataclass(frozen=True)
class Source:
    blocks: tuple

    @property
    def degree(self):
        return len(self.blocks)

    @property
    def sign(self):
        return (-1) ** sum((t for _, t in self.blocks))

@dataclass(frozen=True)
class Model:
    triangles: tuple
    marks: tuple

    @property
    def degree(self):
        return 2 * len(self.marks) + int(bool(self.triangles))

def partition(parts):
    return tuple(sorted(parts, reverse=True))

def bead_coordinates(shape, charge=0):
    depth = len(shape) + abs(charge) + 2
    beads = {(shape[i] if i < len(shape) else 0) - 1 - i + charge for i in range(depth)}
    return ({v for v in beads if v >= 0}, {v for v in range(charge - depth, 0) if v not in beads})

def read_beads(particles, holes):
    charge = len(particles) - len(holes)
    floor = min(holes, default=0) - abs(charge) - 2
    beads = sorted(particles | {i for i in range(floor, 0) if i not in holes}, reverse=True)
    shape = tuple((b + i + 1 - charge for i, b in enumerate(beads) if b + i + 1 - charge > 0))
    return (charge, shape)

def two_quotient(shape):
    particles, holes = bead_coordinates(shape)
    runners = [read_beads({(b - r) // 2 for b in particles if b % 2 == r}, {(b - r) // 2 for b in holes if b % 2 == r}) for r in (0, 1)]
    d, first = runners[0]
    assert runners[1][0] == -d
    staircase = 2 * d - 1 if d > 0 else -2 * d
    return (staircase, first, runners[1][1])

def from_quotient(staircase, first, second):
    d = (staircase + 1) // 2 if staircase % 2 else -staircase // 2
    p0, h0 = bead_coordinates(first, d)
    p1, h1 = bead_coordinates(second, -d)
    charge, shape = read_beads({2 * b for b in p0} | {2 * b + 1 for b in p1}, {2 * b for b in h0} | {2 * b + 1 for b in h1})
    assert charge == 0
    return shape

def conjugate(shape):
    return tuple((sum((row >= i for row in shape)) for i in range(1, 1 + max(shape, default=0))))

def diagonal_hooks(shape):
    assert shape == conjugate(shape)
    return tuple(sorted((2 * (v - i - 1) + 1 for i, v in enumerate(shape) if v >= i + 1)))

def self_conjugate(hooks):
    arms = {(s - 1) // 2 for s in hooks}
    return read_beads(arms, {-1 - a for a in arms})[1]

def signed_side_of_fock(charge, shape):
    particles, holes = bead_coordinates(shape, charge)
    plus = {2 * r + 1 for r in particles}
    minus = {-2 * v - 1 for v in holes}
    common = plus & minus
    singles = sorted(plus ^ minus)
    obj = Source(tuple(((s, 0) for s in singles)))
    word = tuple((1 if s in plus else -1 for s in singles))
    return (obj, word, tuple(sorted(common)))

def positive_side_of_fock(charge, shape):
    if charge % 2 == 0:
        common = []
        left_counts = Counter()
        right_counts = Counter()
        small_shape = []
        for s, count in Counter(shape).items():
            if s % 2:
                if count % 2:
                    common.append(s)
                left_counts[s] = count // 2
            elif s % 4 == 2:
                right_counts[s // 2] = count
            else:
                small_shape.extend([s // 4] * count)
        particles, holes = bead_coordinates(partition(small_shape), charge // 2)
        plus = {2 * p + 1 for p in particles}
        minus = {-2 * h - 1 for h in holes}
        triangles = ()
        colors = []
    else:
        first_stair, alpha, beta = two_quotient(shape)
        l0, left_extra, right_extra = two_quotient(alpha)
        l1, shifted_shape, hook_runner = two_quotient(beta)
        hook_shape = from_quotient(first_stair, hook_runner, conjugate(hook_runner))
        common = list(diagonal_hooks(hook_shape))
        left_counts, right_counts = (Counter(left_extra), Counter(right_extra))
        particles, holes = bead_coordinates(shifted_shape, (charge - 1) // 2)
        plus = {r + 1 for r in particles}
        right = {-1 - h for h in holes}
        colors = [-1 if 0 in right else 1]
        minus = right - {0}
        triangles = (l0, l1)
    marks = []
    for r in sorted(plus | minus | set(left_counts) | set(right_counts)):
        i, j = (left_counts[r], right_counts[r])
        x, y = (int(r in plus), int(r in minus))
        height = i + j + x + y
        if not height:
            continue
        if x != y:
            color = 1 if x else -1
            colors.extend((color, color))
            mark = i
        elif x:
            colors.extend((-1, 1))
            mark = i + 1
        elif j:
            colors.extend((1, -1))
            mark = i
        else:
            colors.extend((-1, 1))
            mark = 0
        marks.append((r, height, mark))
    return (Model(triangles, tuple(marks)), tuple(colors), tuple(sorted(common)))

def fock_from_positive(obj, word, aux):
    odd = bool(obj.triangles)
    offset = int(odd)
    left = []
    right = []
    plus = set()
    minus = set()
    for index, (r, height, mark) in enumerate(obj.marks):
        a, b = word[offset + 2 * index:offset + 2 * index + 2]
        if a == b:
            (plus if a == 1 else minus).add(r)
            i, j = (mark, height - 1 - mark)
        elif a == 1:
            i, j = (mark, height - mark)
        elif mark:
            plus.add(r)
            minus.add(r)
            i, j = (mark - 1, height - mark - 1)
        else:
            i, j = (height, 0)
        left.extend([r] * i)
        right.extend([r] * j)
    if not odd:
        half, small_shape = read_beads({(s - 1) // 2 for s in plus}, {-(s + 1) // 2 for s in minus})
        shape = partition(chain(aux, left, left, (2 * r for r in right), (4 * s for s in small_shape)))
        return (2 * half, shape)
    if word[0] < 0:
        minus.add(0)
    half, shifted_shape = read_beads({r - 1 for r in plus}, {-1 - r for r in minus})
    first_stair, hook_runner, other = two_quotient(self_conjugate(aux))
    assert other == conjugate(hook_runner)
    alpha = from_quotient(obj.triangles[0], partition(left), partition(right))
    beta = from_quotient(obj.triangles[1], shifted_shape, hook_runner)
    return (2 * half + 1, from_quotient(first_stair, alpha, beta))

@lru_cache(maxsize=80000)
def augmented_step(obj, word, aux):
    if isinstance(obj, Model):
        h, shape = fock_from_positive(obj, word, aux)
        return signed_side_of_fock(h, shape)
    marks = dict(obj.blocks)
    common = set(aux)
    for s, t in obj.blocks:
        if s in common:
            common.remove(s)
            marks[s] = t + 1
        elif t:
            common.add(s)
            marks[s] = t - 1
        else:
            continue
        return (Source(tuple(sorted(marks.items()))), word, tuple(sorted(common)))
    plus = common | {s for (s, t), a in zip(obj.blocks, word) if a == 1}
    minus = common | {s for (s, t), a in zip(obj.blocks, word) if a == -1}
    charge, shape = read_beads({(s - 1) // 2 for s in plus}, {-(s + 1) // 2 for s in minus})
    return positive_side_of_fock(charge, shape)

@lru_cache(maxsize=80000)
def cancel_auxiliary(obj, word):
    aux = ()
    while True:
        obj, word, aux = augmented_step(obj, word, aux)
        if not aux:
            return (obj, word)
        obj, word = cancel_auxiliary(obj, word)

@lru_cache(maxsize=80000)
def odd_matching(obj):
    word = (1,) * obj.degree
    while True:
        obj, word = cancel_auxiliary(obj, word)
        if -1 not in word:
            return obj
        obj = odd_matching(obj)

def dyadic_split(obj):
    levels = {}
    for s, t in obj.blocks:
        scale = s & -s
        levels.setdefault(scale, []).append((s // scale, t))
    return {scale: Source(tuple(blocks)) for scale, blocks in sorted(levels.items())}

def involution(obj):
    levels = dyadic_split(obj)
    fixed = {}
    for scale, local in levels.items():
        image = odd_matching(local)
        if isinstance(image, Source):
            levels[scale] = image
            return (Source(tuple(sorted(((s * d, t) for d, part in levels.items() for s, t in part.blocks)))), None)
        fixed[scale] = image
    return (obj, fixed)

def fixed_point(decorations):
    parts = []
    for scale, model in decorations.items():
        local = odd_matching(model)
        assert isinstance(local, Source) and local.sign == 1
        parts.extend(((scale * s, t) for s, t in local.blocks))
    return Source(tuple(sorted(parts)))

def from_parts(parts):
    counts = Counter(parts)
    if any((s < 1 or count % 2 == 0 for s, count in counts.items())):
        raise ValueError('Each positive size must have odd multiplicity.')
    return Source(tuple(((s, (count - 1) // 2) for s, count in sorted(counts.items()))))

def raw_parts(obj):
    return tuple((s for s, t in obj.blocks for _ in range(2 * t + 1)))
if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('parts', help='Comma-separated positive integers (an empty string denotes the empty partition).')
    source = from_parts(map(int, filter(None, parser.parse_args().parts.split(','))))
    partner, decoration = involution(source)
    print('Sign', source.sign, '->', partner.sign)
    print('Partner', raw_parts(partner))
    if decoration is not None:
        print('Fixed-point decoration', decoration)
