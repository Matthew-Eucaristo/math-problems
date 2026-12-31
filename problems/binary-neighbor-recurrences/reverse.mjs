// Independent replay with BigInt, no npm packages. Run: node reverse.mjs
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";

const read = file => readFileSync(new URL(file, import.meta.url), "utf8");
const data = read("sources.txt").trimEnd().split(/(?=^%I )/m);
const results = JSON.parse(read("results.json"));

function specification(src) {
  const line = src.match(/^%N A\d+ (.*)$/m)[1];
  const [height, width] = line.match(/(?:n|\d+) *X *(?:n|\d+)/)[0].split(/ *X */);
  const w = Number(height === "n" ? width : height);
  const allowed = new Set(line.split("equal to ")[1].match(/[0-8]/g).map(Number));
  const unequal = line.includes("unequal");
  const king = line.includes("king-move");
  // Offsets use the original row and column convention.
  const offsets = [];
  for (let x = -1; x <= 1; ++x)
    for (let y = -1; y <= 1; ++y) {
      if (!x && !y) continue;
      const word = x === 0 ? "horizontally" : y === 0 ? "vertically"
                 : x === y ? "diagonally" : "antidiagonally";
      if (king || line.split(/[ ,]+/).includes(word)) offsets.push([x, y]);
    }
  const f = src.match(/^%F A\d+ (.*)$/m)[1].replaceAll(" ", "");
  const start = 1 + Number(f.match(/n>(\d+)/)[1]);
  const terms = Array.from(f.matchAll(/([+-]?)(\d+\*)?a\(n-(\d+)\)/g),
    ([, s, a, i]) => [+i, (s === "-" ? -1n : 1n) * BigInt(a ? a.slice(0,-1) : "1")]);
  return {w, tall: height === "n", offsets, unequal, allowed, start, terms};
}

// Count full arrays without any corner condition. Complementing all bits acts
// freely, so we take only pairs whose first bit is zero. If an extension has
// first bit one, complement both slices before looking up its suffix count.
function reverse(spec, end) {
  const {w, tall, offsets, unequal, allowed} = spec;
  const B = 2**w, size = B*B/2;
  const bit = (mask, j) => (mask >> (w - 1 - j)) & 1;
  function legal(a,b,c) {
    for (let j = 0; j < w; ++j) {
      let count = 0;
      for (const [x,y] of offsets) {
        const layer = [a,b,c][1 + (tall ? x : y)];
        const pos = j + (tall ? y : x);
        if (layer < 0 || pos < 0 || pos >= w) continue;
        if ((bit(layer,pos) !== bit(b,j)) === unequal) ++count;
      }
      if (!allowed.has(count)) return false;
    }
    return true;
  }
  const values = [0n,0n];
  for (let b = 0; b < B/2; ++b) if (legal(-1,b,-1)) ++values[1];
  const initial = [], next = [];
  let suffix = [];
  for (let i = 0; i < size; ++i) {
    const a = Math.floor(i/B), b = i%B;
    next[i] = [];
    if (legal(-1,a,b)) initial.push(i);
    suffix[i] = legal(a,b,-1) ? 1n : 0n;
    for (let c = 0; c < B; ++c) if (legal(a,b,c)) {
      const pair = b*B+c;
      next[i].push(pair < size ? pair : B*B-1-pair);
    }
  }
  for (let n = 2; n <= end; ++n) {
    values.push(initial.reduce((s,i) => s+suffix[i], 0n));
    suffix = next.map(list => list.reduce((s,j) => s+suffix[j], 0n));
  }
  return values;
}

// Separate, literal enumeration in the original board orientation.
function brute(spec,n) {
  const {w, tall, offsets, unequal, allowed} = spec;
  const h = tall ? n : w, b = tall ? w : n;
  let count = 0n;
  outer: for (let mask = 0; mask < 2**(h*b); mask += 2) {
    for (let x = 0; x < h; ++x) for (let y = 0; y < b; ++y) {
      const index = b*x+y;
      let c = 0;
      for (const [i,j] of offsets) {
        if (x+i < 0 || x+i >= h || y+j < 0 || y+j >= b) continue;
        const bit = (mask >> (index + i*b + j)) & 1;
        if ((bit !== ((mask >> index) & 1)) === unequal) ++c;
      }
      if (!allowed.has(c)) continue outer;
    }
    ++count;
  }
  return count;
}

// Fraction-free Bareiss elimination over Z, without modular pivot choices.
function determinant(h) {
  let sign = 1n, prev = 1n;
  for (let i = 0; i < h.length-1; ++i) {
    const p = h.findIndex((r,j) => j >= i && r[i] !== 0n);
    assert(p >= 0);
    if (p !== i) {
      [h[p], h[i]] = [h[i], h[p]];
      sign = -sign;
    }
    const pivot = h[i][i];
    for (let j = i+1; j < h.length; ++j) for (let k = i+1; k < h.length; ++k) {
      const z = pivot*h[j][k]-h[i][k]*h[j][i];
      assert.equal(z%prev, 0n);
      h[j][k] = z/prev;
    }
    prev = pivot;
  }
  return sign*h.at(-1).at(-1);
}

const seen = new Set();
let trials = 0;
for (const src of data) {
  const id = src.slice(3,10);
  assert(!seen.has(id)); seen.add(id);
  const rule = specification(src);
  const cert = results[id];
  const {terms, start, w} = rule;
  const r = terms.at(-1)[0];
  assert.equal(+cert.order, r);
  const end = +cert.end;
  assert(end >= start-1+4**w);
  assert(start >= r+2);
  const v = reverse(rule, end);
  assert.equal(v[end], BigInt(cert.last));
  for (let n = 1; n <= 4; ++n) {
    assert.equal(brute(rule,n), v[n], id);
    trials += 2**(w*n-1);
  }
  const prefix = [...src.matchAll(/^%[STU] A\d+ (.*)$/gm)]
        .map(m => m[1]).join("").split(",").map(BigInt);
  assert.deepEqual(v.slice(1,prefix.length+1), prefix);
  for (let n = 0; n <= end; ++n) {
    const e = terms.reduce((x,[i,b]) => i <= n ? x-b*v[n-i] : x, v[n]);
    if (n >= start) assert.equal(e, 0n, id);
    if (n === start-1) assert.notEqual(e, 0n, id);
    assert.equal(e, BigInt(cert.numerator[n] ?? 0), id);
  }
  assert.equal(+cert.first, start);
  const H = Array.from({length:r}, (_,i) => v.slice(start-r+i,start+i));
  const det = determinant(H);
  if (w === 5) {
    const d = start - 1;
    assert(end >= 2*d-1);
    const initial = Array.from({length:d}, (_,i) => v.slice(1+i,1+i+d));
    assert.notEqual(determinant(initial), 0n, id);
  }
  assert.notEqual(det, 0n);
  assert.equal((det%1000003n+1000003n)%1000003n, BigInt(cert.det));
}
assert.equal(seen.size,150);
assert.equal(Object.keys(results).length,150);
console.log(seen.size, "reverse certificates and exact determinants verified.");
console.log(trials, "complete small boards tested for lengths 1 to 4.");
