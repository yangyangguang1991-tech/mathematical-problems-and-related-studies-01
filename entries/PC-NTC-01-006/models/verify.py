"""Verify the positive-real model certificates. No dependencies for the default checks."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from hermite import hermite_count


HERE = Path(__file__).resolve().parent
PEER = HERE / 'peer'
RAYS = HERE / 'rays'
BASELINES = (-46, -56, -48, -57, -35)
FULL_MAX = (-32, -38, -34, -43, -26)
RAY_MAX = (-2, -2, -2, -2, -3)
STRICT_RAY_MAX = (-35, -35, -26, -43, -21)
POINTS = (90, 158, 178, 125, 158)
SIZES = ('sums', 'differences', 'products', 'quotients')


def read(path):
    return json.loads(path.read_bytes())


def coeffs(values):
    return tuple(Fraction(v) if '/' in str(v) else int(v) for v in values)


class Field:
    """Ascending coordinates in Q[T]/H after making the defining polynomial monic."""
    def __init__(self, polynomial):
        values = coeffs(polynomial)
        self.h = values if values[-1] == 1 else tuple(Fraction(v, values[-1]) for v in values)
        self.zero = (0,) * (len(self.h) - 1)
        self.one = (1,) + self.zero[1:]

    def embed(self, polynomial):
        values = coeffs(polynomial)
        assert len(values) <= len(self.zero)
        return values + (0,) * (len(self.zero) - len(values))

    def mul(self, a, b):
        degree = len(self.zero)
        values = [0] * (2 * degree - 1)
        for i, u in enumerate(a):
            if u:
                for j, v in enumerate(b):
                    if v:
                        values[i + j] += u * v
        for k in range(len(values) - 1, degree - 1, -1):
            if values[k]:
                for j, v in enumerate(self.h[:-1]):
                    values[k - degree + j] -= values[k] * v
        return tuple(values[:degree])

    def eval(self, polynomial, x):
        value = self.zero
        for c in reversed(coeffs(polynomial)):
            u = self.mul(value, x)
            value = (u[0] + c,) + u[1:]
        return value

    def zero_at(self, block, x, y):
        value = self.zero
        for c in reversed(block):
            value = tuple(a + b for a, b in zip(self.mul(value, y), self.eval(c, x)))
        return value == self.zero

    def image_sizes(self, exponents, x, y):
        # A common monomial clears all negative exponents in the quotient set.
        mx = max(i for i, j in exponents)
        my = max(j for i, j in exponents)
        def powers(base, top):
            values = [self.one]
            for _ in range(top):
                values.append(self.mul(values[-1], base))
            return values
        xp, yp = powers(x, 2 * mx), powers(y, 2 * my)
        def values(pairs):
            return {self.mul(xp[i], yp[j]) for i, j in set(pairs)}
        atoms = values(exponents)
        assert len(atoms) == len(exponents)
        sums = {tuple(a + b for a, b in zip(u, v)) for u in atoms for v in atoms}
        diffs = {tuple(a - b for a, b in zip(u, v)) for u in atoms for v in atoms}
        products = values((i + k, j + l) for i, j in exponents for k, l in exponents)
        quotients = values((mx + i - k, my + j - l) for i, j in exponents for k, l in exponents)
        return tuple(map(len, (sums, diffs, products, quotients)))


def model(group):
    name = 'model216.json' if group == 1 else f'model_group_{group}.json'
    return read(HERE / name)


def label(row, abscissa):
    return (row['first'], tuple(row[abscissa]), *(row[key] for key in SIZES))


def check_points(group, data):
    exponents = list(map(tuple, model(group)['exponents']))
    cells = defaultdict(list)
    for i, row in enumerate(data['above_bound']):
        cells[label(row, 'x')].append((i, row['y_over_x']))
    counts = Counter()
    peer = read(PEER / f'peer_strong_{group}.json')
    winners = set()
    for row in peer['positive_above_bound']:
        field = Field(row['field'])
        x, y = field.embed(row['X']), field.embed(row['Y'])
        assert field.eval(row['h'], x) == field.zero
        sizes = field.image_sizes(exponents, x, y)
        assert sizes == tuple(row[key] for key in SIZES)
        hits = [i for i, block in cells[label(row, 'h')] if field.zero_at(block, x, y)]
        assert len(hits) == 1
        counts[hits[0]] += row['positive_embeddings']
        if sizes[0] - sizes[1] == FULL_MAX[group - 1]:
            winners.add((tuple(row['field']), tuple(row['X']), tuple(row['Y'])))
            assert sizes[2] > sizes[3]
    assert [counts[i] for i in range(len(data['above_bound']))] == [
        row['positive_real_pairs'] for row in data['above_bound']]
    rank = next(r for r in read(PEER / 'peer_rank.json') if r['group'] == group)
    assert winners == {(tuple(r['field']), tuple(r['X']), tuple(r['Y'])) for r in rank['maximizers']}
    return len(winners)


def check_group(group):
    j = group - 1
    projection = read(HERE / f'strong_{group}.json')
    data = read(HERE / f'roots_{group}.json')
    n = projection['nonvertical']
    assert data['start'] == projection['start'] == 0
    assert data['stop'] == projection['stop'] == n
    assert projection['stats']['resultants'] == n * (n - 1) // 2
    assert data['projected_fibers'] == len(projection['survivors'])
    assert data['bound'] == projection['bound'] == BASELINES[j]
    assert projection['max_zero_or_single'] <= BASELINES[j]
    for h, block, count in data['real_root_tests']:
        assert hermite_count(h, block) == count
    rows = data['above_bound']
    assert sum(r['positive_real_pairs'] for r in rows) == POINTS[j]
    assert max(r['sums'] - r['differences'] for r in rows) == FULL_MAX[j]
    maxima = check_points(group, data)
    print(f'Group {group}: {POINTS[j]} positive points, exact gap {FULL_MAX[j]}, '
          f'{maxima} maximizing parameter pair(s).', flush=True)


def check_rays():
    packed = (RAYS / 'rankone_roots.json').read_bytes()
    result = read(RAYS / 'rankone_results.json')
    assert sha256(packed).hexdigest() == result['uncompressed_table_sha256']
    assert (result['distinct_global_special_roots'], result['distinct_sparse_polynomials_factored']) == (1452, 1502)
    for j, name in enumerate(('216', '2', '3', '4', '5')):
        rows = result['models'][name]
        assert len(rows) == (21, 22, 21, 21, 20)[j]
        assert max(r['max_gap_nonunit'] for r in rows) == RAY_MAX[j]
        strict = [r for r in rows if r['product_quotient'][0] > r['product_quotient'][1]]
        assert max(r['max_gap_nonunit'] for r in strict) == STRICT_RAY_MAX[j]
    with tempfile.TemporaryDirectory() as tmp:
        output = Path(tmp) / 'rays.json'
        subprocess.run([sys.executable, '-B', str(RAYS / 'rankone_independent.py'),
                        '--source', str(HERE), '--out', str(output),
                        '--compare-flint', str(RAYS / 'rankone_roots.json')], check=True)
        assert read(output) == read(RAYS / 'rankone_independent.json')


def rebuild(group):
    from project import project
    from fibers import resolve
    projection = project(group, bound=BASELINES[group - 1])
    assert projection == read(HERE / f'strong_{group}.json')
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / 'projection.json'
        path.write_text(json.dumps(projection), encoding='utf8')
        # Resolve() also returns tuples which JSON represents as arrays.
        result = json.loads(json.dumps(resolve(path)))
    assert result == read(HERE / f'roots_{group}.json')
    print(f'Group {group}: complete projection and fibers reproduced.', flush=True)


def check_inputs():
    # Bind the calculation to the supplied model data and modules.
    # Normalizing line endings also permits a Windows Git checkout.
    names = (
        'fibers.py',
        'hermite.py',
        'model216.json',
        'model_families.py',
        'model_group_2.json',
        'model_group_3.json',
        'model_group_4.json',
        'model_group_5.json',
        'peer/peer_rank.json',
        'peer/peer_rank.py',
        'peer/peer_strong.py',
        'peer/peer_strong_1.json',
        'peer/peer_strong_2.json',
        'peer/peer_strong_3.json',
        'peer/peer_strong_4.json',
        'peer/peer_strong_5.json',
        'peer/peer_tensor.py',
        'project.py',
        'rational_models.py',
        'rays/rankone_check.py',
        'rays/rankone_independent.json',
        'rays/rankone_independent.py',
        'rays/rankone_results.json',
        'rays/rankone_roots.json',
        'roots_1.json',
        'roots_2.json',
        'roots_3.json',
        'roots_4.json',
        'roots_5.json',
        'smooth288.json',
        'strong_1.json',
        'strong_2.json',
        'strong_3.json',
        'strong_4.json',
        'strong_5.json',
    )
    h = sha256()
    for name in names:
        h.update(name.encode('utf8') + b'\0')
        h.update(sha256((HERE / name).read_bytes().replace(b'\r\n', b'\n')).digest())
    if h.hexdigest() != '99718aa4acc838f1b579fcc944d741c75944cbadddc52c71bcb01a2feb22c458':
        raise ValueError('The model inputs or support modules differ from the supplied set.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', action='store_true', help='recompute resultants and all fibers using python-flint')
    parser.add_argument('--group', type=int, choices=range(1, 6), help='limit the bivariate verification')
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    check_inputs()
    subprocess.run([sys.executable, '-B', str(PEER / 'peer_rank.py'), '--check'], check=True)
    check_rays()
    for group in ([args.group] if args.group else range(1, 6)):
        check_group(group)
        if args.full:
            rebuild(group)
