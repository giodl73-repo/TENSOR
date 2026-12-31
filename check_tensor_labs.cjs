/** Exercise each authored lab state and its no-script starting diagram. */
const assert = require("node:assert/strict");
const {join, resolve} = require("node:path");
const {pathToFileURL} = require("node:url");

const signs = x => String(x).replace("-", "−");
const traceTable = new Map([
  [3,0], [5,-2], [7,0], [11,0], [13,6], [17,2], [19,0], [23,0], [29,-10],
  [31,0], [37,-2], [41,10], [43,0], [47,0], [59,0], [67,0], [71,0], [83,0], [97,18],
]);
const proofChecks = {
  "seven-columns": ([p, x]) => {
    const heights = u => Array.from({length:p}, (_,i) => i*i%p)
      .filter(b => b === ((u**3-u)%p+p)%p).length;
    const u = x%p, a = heights(u), b = heights(p-u);
    return (u ? "Pair total " + (a+b) + " = " + a + " + " + b : "Only one column, height 1")
      + ". The affine count is " + (p-traceTable.get(p)) + ".";
  },
  "basic-open-windows": ([f,g]) => {
    const sets = [[0,0],[1,1],[0,1],[1,0],[0,1],[1,1]];
    const union = sets[f].map((x,i) => x | sets[g][i]);
    const intersection = sets[f].map((x,i) => x & sets[g][i]);
    return "Union size " + (union[0]+union[1]) + ". Intersection size " + (intersection[0]+intersection[1]) + ".";
  },
  "invert-a-branch": ([key]) => "keeps " + [9,4,4,8,0][key] + " of 9 samples",
  "matching-pairs": ([c,w]) => (2 + 2*Number(w===1) + Number(c!==3) + Number(c===w))
    + " compatible pairs.",
  "maps-as-tensors-workshop": ([k,u]) => "Coordinate " + signs(u/k) + " times (" + 2*k + ", " + k
    + ") gives (" + signs(2*u) + ", " + signs(u) + "). The output is (" + signs(2*(u-1)) + ", " + (u+6) + ").",
  "tensor-two-rings": ([k,a,b]) => {
    const agree = k===1 ? b===a*a-1 : Math.abs(a)===Math.abs(b);
    const reading = k===1 ? b+1 : b*b;
    return "First reading " + a*a + ". Second reading " + signs(reading) + ". The maps "
      + (agree ? "agree" : "disagree") + " on t.";
  },
  "specialize-a-parameter": ([a]) => "real roots = " + (1+Math.sign(a))
    + ", rational roots = " + (a===2 ? 0 : 1+Math.sign(a)) + ", dimension = 2",
  "find-the-unrepairable-power": ([d,i]) => {
    const charts = [i>=0, d-i>=0];
    return ["Neither chart", "First chart only", "Second chart only", "Both charts"]
      [Number(charts[0])+2*Number(charts[1])];
  },
  "one-budget-for-a-disk": ([percent,n]) => {
    const r = percent/100;
    const limit = {25:3,50:7,75:20,90:65}[percent];
    return "maximum is " + (r**(n+1)/(1-r)).toPrecision(4) + ". First N meeting 1/100 is " + limit + ".";
  },
  "what-can-a-late-factor-change": ([m,n]) => {
    // Count subsets independently of the polynomial-update order.
    let count = 0;
    for (let mask=0; mask<2**m; mask++) {
      let sum = 0;
      for (let i=0; i<m; i++) if (mask & (1 << i)) sum += i+1;
      if (sum===n) count++;
    }
    return "has " + count + " now and " + [1,1,1,2,2,3,4,5,6,8,10][n] + " finally";
  },
  "one-plus-a-sign": ([p,b]) => {
    const squares = new Set(Array.from({length:(p-1)/2}, (_,i) => (i+1)**2%p));
    const chi = b%p===0 ? 0 : squares.has(b%p) ? 1 : -1;
    return "Heights = " + (1+chi) + ". The sign is " + signs(chi) + ".";
  },
  "average-one-orbit": ([a,b]) => {
    const average = (a+b)/2;
    return "Fixed part (" + signs(average) + ", " + signs(average) + "). Discarded part ("
      + signs(a-average) + ", " + signs(b-average) + ").";
  },
  "workshop-decompose-a-tensor": ([n]) => {
    // Tensoring the trivial and sign lines by the plane gives a plane each.
    let a = 0, b = 1;
    for (let j=1; j<n; j++) [a,b] = [b,2*a+b];
    return "are " + a + ", " + a + " and " + b + ". Total dimension " + 2**n;
  },
  "workshop-the-two-sequences": ([p,n]) => {
    // Independent eigenvalue formula in polar coordinates.
    const theta = Math.acos(traceTable.get(p)/(2*Math.sqrt(p)));
    const s = Math.round(2 * p**(n/2)*Math.cos(n*theta));
    const h = Math.round(p**(n/2)*Math.sin((n+1)*theta)/Math.sin(theta));
    return "Power trace " + signs(s) + ", inverse coefficient " + signs(h) +
      ". Count over the field of size " + p**n + " is " + (p**n+1-s) + ".";
  },
  "workshop-prove-the-prime-match": ([p]) => {
    const number = signs(traceTable.get(p));
    return "the curve gives " + number + " and the product gives " + number
      + ". The denominators match. " + (p%4===3 ? "The proof predicts both zeros." : "This prime needs a separate argument.");
  },
};

// Independent expectations for the experiments in the correspondence book.
function curveTrace(p) {
  let trace = p;
  for (let x = 0; x < p; x++) {
    for (let y = 0; y < p; y++) {
      if ((y*y - x**3 + x) % p === 0) trace--;
    }
  }
  return trace;
}

function ledger(j, last) {
  // Expand whole binomials at a time, keeping only the requested degrees.
  let c = [1, ...Array(j).fill(0)];
  for (let m = 1; m <= last; m++) {
    const factor = m % 2 ? [1, -2, 1] : [1, -4, 6, -4, 1];
    c = c.map((_, i) => factor.reduce((sum, v, k) => sum + v * (c[i-k*m] ?? 0), 0));
  }
  return c[j];
}

function thetaCoefficient(n) {
  let coefficient = 0;
  for (let v = -Math.floor(Math.sqrt(n)/2); 4*v*v <= n; v++) {
    const u = Math.sqrt(n-4*v*v);
    if (u % 2 === 1) coefficient += u * (-1)**((u-1)/2+v);
  }
  return coefficient;
}

const correspondenceChecks = {
  "five-breaks-the-pair": ([p, input]) => {
    const x = input % p;
    if (!x) return "The fixed column has one point.";
    const squares = new Set(Array.from({length:(p-1)/2}, (_,i) => (i+1)**2 % p));
    const height = u => (u**3-u) % p === 0 ? 1 : squares.has((u**3-u) % p) ? 2 : 0;
    return "Column sizes " + height(x) + " and " + height(p-x) + ". Total " + (height(x)+height(p-x)) + ".";
  },
  "groups-of-eight": ([p]) => {
    const count = p+1-curveTrace(p);
    const full = count/8-1;
    return full + " full and " + ((p-5)/4-full) + " empty. Completed count " + count + ".";
  },
  "trace-a-jacobi-sum": ([p, direction]) => {
    const imaginary = {5:2, 13:2, 17:4, 29:2, 37:-6, 41:4};
    const trace = curveTrace(p);
    return "Real part " + signs(-trace/2) + ", imaginary part " + signs(direction*imaginary[p]) +
      ". N = " + (p+1-trace) + ".";
  },
  "measuring-a-gauss-sum": ([p, k]) => {
    const norm = k === 4 ? 1 : p;
    return "other terms give " + signs(norm-(p-1)) + ". Squared length " + norm + " after rounding.";
  },
  "price-a-power-of-q": ([j, last]) =>
    "Now " + signs(ledger(j,last)) + ", final " + signs(ledger(j,j)) + ".",
  "two-squares-one-coefficient": ([n]) => {
    const j = (n-1)/4;
    const coefficient = Number.isInteger(j) ? ledger(j,j) : 0;
    let terms = 0;
    for (let v = -Math.floor(Math.sqrt(n)/2); 4*v*v <= n; v++) {
      if (Math.sqrt(n-4*v*v) % 2 === 1) terms++;
    }
    return terms + " signed index choices. Coefficient " + signs(coefficient) + ".";
  },
  "workshop-all-odd-primes": ([p]) => {
    const a = curveTrace(p);
    return "N = " + (p+1-a) + ". Trace " + signs(a) + ", product " + signs(a) +
      ", lattice " + signs(a) + ".";
  },
  "send-a-coefficient-both-ways": ([p, n]) => {
    const correction = n % p ? 0 : p*thetaCoefficient(n/p);
    return "filter gives " + signs(thetaCoefficient(p*n)) + " and dilation gives " + signs(correction) +
      ". Total " + signs(thetaCoefficient(p)*thetaCoefficient(n)) + ".";
  },
  "count-walks-or-neighbors": ([p, center, outer]) => {
    const walks = (p+1)*(center + p*outer);
    const sphere = (p+1)*p*outer;
    return "Walk sum " + signs(walks) + ", sphere sum " + signs(sphere) +
      ", adjusted sum " + signs(sphere+center) + ".";
  },
  "multiply-the-local-polynomials": ([p, mode]) => {
    const trace = traceTable.get(p);
    const square = trace**2-2*p;
    const result = [square+2*p, square+p, p, 2*trace][mode];
    return "Dimension " + [4,3,1,4][mode] + ". Linear coefficient " + signs(-result) +
      ". Trace " + signs(result) + ".";
  },
  "two-ways-to-move-a-slot": ([b, c, d]) =>
    "Image coefficients " + [b+c,d,d].map(signs).join(", ") + ". " +
    (b === -c && !d ? "In" : "Outside") + " the kernel.",
  "workshop-before-the-factor": ([p, sign, arrow]) => {
    const trace = arrow ? 4*(1+p) : 4*(1+p)**2;
    return "Input degree " + (sign === 1 ? 2-arrow : 0) + ". Tensor degree " +
      (4-2*arrow) + " with trace " + trace + ".";
  },
  "weighted-return-times": ([d, sign, r]) => {
    let value = 0;
    for (let i = 0; i < d; i++) {
      let position = i, weight = 1;
      for (let j = 0; j < r; j++) {
        position = (position+1)%d;
        if (!position) weight *= sign;
      }
      if (position === i) value += weight;
    }
    return "Contribution " + signs(value) + ".";
  },
  "an-exact-wave": ([p, r]) => {
    const half = traceTable.get(p)/2;
    const trace = Math.round(2*p**(r/2)*Math.cos(r*Math.acos(half/Math.sqrt(p))));
    return "Trace " + signs(trace) + ". Count " + (p**r+1-trace) + ".";
  },
  "workshop-recover-the-places": ([p]) => {
    const excess = 2*p-thetaCoefficient(p)**2;
    const total = p*(p-1)/2;
    const A = (total+(excess-p+3)/2)/2;
    return "Positive pairs " + A + ", negative pairs " + (total-A) + ". Excess " + signs(excess) + ".";
  },
  "solve-the-quotient-recurrence": ([q, lambda, step]) => {
    // The two characteristic recurrences after clearing their denominators.
    const evaluate = outward => {
      if (!step) return 1;
      const vals = [q+1,lambda*outward];
      for (let k = 2; k <= step; k++) {
        vals.push(lambda*vals[k-1]-q*vals[k-2]);
      }
      return Number((vals[step]/((q+1)*outward**step)).toFixed(4));
    };
    return "Step " + step + ". Gap " + signs(evaluate(1)) + ", tree " + signs(evaluate(q)) + ".";
  },
  "close-an-arrow-by-a-permutation": ([n,shift,direction]) => {
    const offset = (shift*direction+n)%n;
    const weight = offset === 1 ? 2 : offset === n-1 ? 5 : 0;
    return "Selected weight per source " + weight + ". Trace " + n*weight + ".";
  },
  "scale-the-locations-too": ([p, w, scale]) => {
    const shorter = w/scale;
    const difference = scale*shorter*Math.log(2/(1+Math.pow(1/(p*p),1/shorter)));
    return "Loss " + difference.toFixed(4) + ". Per unit " + (difference/w).toFixed(4) + ".";
  },
  "which-choice-comes-first": ([a, cap]) => {
    const count = Number(8-a <= cap) + Number(a <= cap);
    return "Expected losses " + (8-a)/4 + " and " + a/4 + ". Passed " + count + " of 2.";
  },
  "a-slice-that-cuts-miss": values => {
    // Rank of a binary 2 by 2 matrix in characteristic zero.
    const rows = new Set([values.slice(0,2).join(""),values.slice(2).join("")]);
    rows.delete("00");
    return "Wire rank " + 2*rows.size + ". Target rank " + values.filter(Boolean).length + ".";
  },
  "discharge-the-local-assumption": ([d,c]) =>
    "Universal implication " + ((d&c)===d) + ". Witness for D " + (d ? "yes" : "no") +
    ". Witness for C " + (c ? "yes" : "no") + ".",
  "all-but-finitely-many": ([a,b]) => {
    const remaining = new Set([5,7,11,13,17]);
    remaining.delete(a);
    remaining.delete(b);
    return "Both tests at " + [...remaining].join(", ") + " in this sample.";
  },
  "change-x-before-counting": ([p,d]) => {
    const trace = traceTable.get(p);
    const character = Array.from({length:p},(_,i) => i*i%p).includes((d+p)%p) ? 1 : -1;
    return "Original count " + (p+1-trace) + ". Twisted count " + (p+1-trace*character) + ".";
  },
  "frobenius-interchanges-the-primes": ([ell,p]) => {
    const sign = Number(BigInt(p)**BigInt((ell-1)/2) % BigInt(ell)) === 1 ? 1 : -1;
    return "Signed prime " + signs((-1)**((ell-1)/2)*ell) + ". Signs " + signs(sign) + " and " + signs(sign) + ".";
  },
  "workshop-a-family-of-matches": ([m,p]) => {
    const d = m%4 === 1 ? m : -m;
    const chi = BigInt((d%p+p)%p)**BigInt((p-1)/2) % BigInt(p) === 1n ? 1 : -1;
    const a = thetaCoefficient(p)*chi;
    return "d = " + signs(d) + ". Count " + (p+1-a) + ". Trace " + signs(a) + ". Coefficient " + signs(a) + ".";
  },
};

const checks = {
  ...proofChecks,
  ...correspondenceChecks,
  "expand-two-inputs": ([a, b]) => "= " + 26*a*b + ".",
  "flatten-the-cube": ([bits, slot]) => {
    // Nonzero entries are 000 and bits. Two independent columns require
    // the new bit to change both the row and part of the column.
    const mask = 1 << (2 - slot);
    return "rank is " + ((bits & mask) && (bits & ~mask) ? 2 : 1);
  },
  "one-vector-two-lists": ([w, h]) =>
    "Use " + 6/w + " horizontal steps of length " + w + " and " + 4/h + " vertical",
  "square-workshop": ([p]) => {
    const trace = new Map([[5,-2],[7,0],[11,0],[13,6],[17,2],[19,0],[23,0],[29,-10]]).get(p);
    return "get " + ((p+1)**2-trace**2) + " points";
  },
  "contract-in-order": ([j, k]) => {
    const gap = 2*k*(j+6) - 6*j*(k+2);
    if (!gap) return "orders cost the same";
    return (gap < 0 ? "AB" : "BC") + " first saves " + Math.abs(gap);
  },
  "no-closest-tensor": ([d]) => (3*d*d+1) + "/" + d**4,
};

function checkDiagram() {
  const svg = document.querySelector(".lab svg");
  const frame = svg.viewBox.baseVal;
  const labels = [];
  const problems = [];
  if (document.documentElement.scrollWidth > innerWidth+1) problems.push("page overflow");
  for (const t of svg.querySelectorAll("text")) {
    const r = t.getBBox();
    if (r.x < -1 || r.x+r.width > frame.width+1 || r.y < -1 || r.y+r.height > frame.height+1)
      problems.push("clipping at " + t.textContent);
    for (const other of labels) {
      if (r.x < other.x+other.width-1 && other.x < r.x+r.width-1 &&
          r.y < other.y+other.height-1 && other.y < r.y+r.height-1)
        problems.push("overlap at " + t.textContent);
    }
    labels.push(r);
  }
  return problems;
}

async function main() {
  const [folio, edge] = process.argv.slice(2);
  if (!folio || !edge) throw Error("Usage: node check_tensor_labs.cjs FOLIO_CHECKOUT BROWSER_EXE");
  const {chromium} = require(resolve(folio, "node_modules/playwright"));
  const browser = await chromium.launch({executablePath:edge});
  const errors = [];
  let tested = 0;
  try {
    for (const width of [360, 1250]) {
      const size = {width, height:900};
      const live = await browser.newPage({viewport:size});
      const still = await browser.newPage({viewport:size, javaScriptEnabled:false});
      live.on("pageerror", error => errors.push(error.message));
      for (const [id, expected] of Object.entries(checks)) {
        const url = pathToFileURL(join(__dirname, id + ".html")).href;
        for (const page of [live, still]) {
          await page.goto(url);
          await page.locator("details.compare summary").focus();
          await page.keyboard.press("Enter");
          assert.equal(await page.locator(".lab svg").isVisible(), true, id);
          assert.equal(await page.locator(".lab fieldset").isVisible(), page === live, id);
        }
        const svg = live.locator(".lab svg");
        const start = await still.locator(".lab svg").getAttribute("aria-label");
        assert.equal(await svg.getAttribute("aria-label"), start, id);
        if (id in proofChecks || id in correspondenceChecks) {
          assert.equal(await still.locator(".static-answer").innerText(), start, id);
          assert.equal(await live.locator(".static-answer").isVisible(), false, id);
        }
        const options = await live.locator(".lab select").evaluateAll(
          list => list.map(s => Array.from(s.options, o => o.value)));
        const inputs = options.reduce(
          (acc, choices) => acc.flatMap(values => choices.map(c => [...values, c])), [[]]);
        for (const values of inputs) {
          for (const [i, value] of values.entries()) {
            await live.locator(".lab select").nth(i).selectOption(value);
          }
          const message = await live.locator(".lab output").innerText();
          assert(message.includes(expected(values.map(Number))), id + " " + values + " gave " + message);
          assert.equal(await svg.getAttribute("aria-label"), message, id);
          for (const failure of await live.evaluate(checkDiagram)) {
            errors.push([id, width, values, failure]);
          }
          tested++;
        }
        await live.locator(".lab button").focus();
        await live.keyboard.press("Enter");
        assert.equal(await svg.getAttribute("aria-label"), start, "Reset failed for " + id);
      }
      await live.close();
      await still.close();
    }
  } finally {
    await browser.close();
  }
  assert.deepEqual(errors.slice(0, 8), []);
  console.log(tested + " lab states verified across both widths, plus reset and script-free diagrams.");
}

main().catch(error => { console.error(error); process.exitCode = 1; });
