"use strict";

// Run with Node.js. The integer fingerprint is a necessary filter for equality.
// Every candidate is checked by testing every point of its interval.
function inverse(a, m) {
  let b = m, x = 1, y = 0;
  while (b !== 0) {
    const k = Math.floor(a / b);
    [a, b] = [b, a % b];
    [x, y] = [y, x - k * y];
  }
  return a === 1 ? (x % m + m) % m : 0;
}

function isPrime(n) {
  if (n < 2) return false;
  for (let p = 2; p * p <= n; p++) if (n % p === 0) return false;
  return true;
}

function firstInvariantInterval(q) {
  const iv = Array.from({ length: q }, (_, a) => inverse(a, q));
  const weights = new Int32Array(q);
  let seed = 111387;
  for (let x = 1; x < q; x++) {
    seed ^= seed << 13;
    seed ^= seed >>> 17;
    seed ^= seed << 5;
    weights[x] = seed;
  }
  const size = 2 ** Math.ceil(Math.log2(2 * q));
  const seen = new Int32Array(size), keys = new Int32Array(size);
  const heads = new Int32Array(size), link = new Int32Array(q);
  for (let y = 1; 2 * y <= q; y++) {
    const lambda = y * y % q;
    let sum = 0;
    function addPrefix(key, pos) {
      let slot = (Math.imul(key ^ (key >>> 16), 0x9e3779b1) >>> 0) & (size - 1);
      while (seen[slot] === y && keys[slot] !== key) slot = (slot + 1) & (size - 1);
      const first = seen[slot] === y ? heads[slot] : -1;
      seen[slot] = y;
      keys[slot] = key;
      heads[slot] = pos;
      link[pos] = first;
      return first;
    }
    addPrefix(0, 0);
    for (let k = 1; k < q; k++) {
      sum = (sum + weights[k] - weights[lambda * iv[k] % q]) | 0;
      for (let i = addPrefix(sum, k); i >= 0; i = link[i]) {
        const length = k - i;
        if (7 * length < q - 7 || 7 * length > 6 * q + 7) continue;
        let ok = true;
        for (let x = i + 1; x <= k; x++) {
          const image = lambda * iv[x] % q;
          if (image <= i || image > k) { ok = false; break; }
        }
        if (ok) return [lambda, i + 1, k];
      }
    }
  }
  return null;
}

function checkedWitness(c, x, y, xx, yy) {
  if (Math.abs(x + y - xx - yy) !== c) return false;
  const values = [x, y, xx, yy];
  if (!values.every(v => Number.isSafeInteger(v) && 1 <= v && v < c))
    throw Error("out-of-range witness");
  if (BigInt(x) * BigInt(y) % BigInt(c) !== 1n ||
      BigInt(xx) * BigInt(yy) % BigInt(c) !== 1n)
    throw Error("failed product check");
  return true;
}

function construct(c, primes) {
  const big = primes.filter(p => p >= 5);
  for (const q of big) for (const p of big) {
    if (p === q) continue;
    const r = c / q, s = r / p;
    for (let u = 1; u < p; u++) {
      const v = inverse(u, p);
      if (u === v) continue;
      const a = 1 + s * ((u - 1) * inverse(s % p, p) % p);
      const j = (((v - u) * inverse(q * (s % p) % p, p) % p) + p) % p;
      const t = s * j;
      for (let x = a; x < c; x += r) {
        const y = inverse(x, c);
        if (!y) continue;
        const xx = (x + t * q) % c, yy = (y + (r - t) * q) % c;
        if (checkedWitness(c, x, y, xx, yy)) return [x, y, xx, yy];
      }
    }
  }
  return null;
}

function checkAllUnits(c) {
  const sums = new Set();
  for (let x = 1; x < c; x++) {
    const y = inverse(x, c);
    if (y) sums.add(x + y);
  }
  for (const s of sums) if (sums.has(s + c)) return true;
  return false;
}

const qualifying = [];
for (let q = 5; q < 2000; q++) {
  if (!isPrime(q)) continue;
  const certificate = firstInvariantInterval(q);
  if (certificate) qualifying.push([q, ...certificate]);
}
const support = [2, 3, ...qualifying.map(row => row[0])], exceptions = [];
let tested = 0, maxModulus = 0, witnesses = 0;
for (let mask = 0; mask < 2 ** support.length; mask++) {
  const primes = support.filter((_, bit) => (mask >> bit) & 1);
  if (primes.filter(p => p >= 5).length < 2) continue;
  const c = primes.reduce((a, b) => a * b, 1);
  if (!Number.isSafeInteger(c)) throw Error("modulus exceeds safe range");
  maxModulus = Math.max(maxModulus, c);
  tested++;
  const w = construct(c, primes);
  if (w) {
    witnesses++;
    if (process.argv.includes("--witnesses")) console.log([c, ...w].join(","));
  } else {
    // This branch is small for the actual data. It is fully exhaustive.
    if (checkAllUnits(c)) throw Error("search missed a witness at " + c);
    exceptions.push(c);
  }
}
exceptions.sort((a, b) => a - b);
console.log(JSON.stringify({ qualifying, tested, witnesses, maxModulus, exceptions }));

