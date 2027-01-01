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

// Volume VI uses independent expectations for each control setting.
function measuredDifference(m, p) {
  let total = 0;
  const squares = new Set(Array.from({length:p-1}, (_,i) => (i+1)**2%p));
  for (let x = 0; x < p; x++) {
    const t = ((x**3-m*m*x)%p+p)%p;
    if (t && p>2) total += squares.has(t) ? -1 : 1;
  }
  return total;
}

const localGlobalChecks = {
  "two-zeros-two-fibers": ([m,p]) => {
    const delta = measuredDifference(m,p);
    return "Count "+(p+1-delta)+". Difference "+signs(delta)+". Singular points "+Number(m%p===0)+".";
  },
  "a-count-from-two-branches": ([p,a,r]) => {
    const q = p**r;
    const split = a**((p-1)/2)%p === 1 || r%2 === 0;
    return "Fixed slopes "+(split?2:0)+". Field size "+q+". Count "+(q+(split?0:2))+".";
  },
  "workshop-repair-the-product": ([m,p]) => {
    const d = measuredDifference(m,p);
    const total = p*p + 1 + 2*p - d*d;
    const good = p !== 2 && m%p !== 0;
    return "Degree "+(good?2:0)+". Extension count "+(good?total:p*p+1)+". Quadratic prediction "+total+".";
  },
  "a-deeper-node": ([p,k]) => {
    const c = BigInt(p)**BigInt(k);
    let n = 16n*c*(4n+27n*c), v=0;
    while (n%BigInt(p)===0n) {v++; n/=BigInt(p);}
    return "Discriminant exponent "+v+". Conductor exponent 1. Count "+p+".";
  },
  "one-more-residue-digit": ([j,h]) => {
    const values=[1];
    for (let i=0;i<j+h;i++) values.push(2*values.at(-1)%25);
    return "Units "+values[j]+" and "+values[j+h]+". A agrees. B "+(values[j]===values[j+h]?"agrees.":"changes.");
  },
  "workshop-three-conductors": ([m,p]) => {
    const e=p===2?5:m%p===0?2:0;
    return "Character "+Number(e===2)+". Curve "+e+". Level "+e+". Full conductor "+(32*m*m)+".";
  },
  "newton-doubles-the-digits": ([p,k]) => {
    let x=({5:2,13:5,17:4,29:12})[p];
    const m=p**k;
    let inverse=1;
    for(let i=0;i<2;i++){
      while((2*x*inverse)%m!==1)inverse++;
      x=((x-((x*x+1)%m)*inverse)%m+m)%m;
      inverse=1;
    }
    let n=0;
    while((x*x+1)%(p**(n+1))===0)n++;
    return "Root "+x+" modulo "+m+". Residual valuation "+n+".";
  },
  "odd-squares-at-two": ([d,n]) => {
    const m=2**n;
    const root=Array.from({length:m/8},(_,i)=>4*i+1).find(r=>(r*r-d)%m===0);
    if(root===undefined)return "No odd square. Remainder "+(d%8+8)%8+" modulo 8.";
    return "Root "+root+" modulo "+m+". Residual "+signs(root*root-d)+".";
  },
  "local-behavior-of-the-root": ([m,p]) => {
    const d=m%4===1?m:-m;
    let sign=1;
    for(let i=0;i<(p-1)/2;i++)sign=sign*((d%p+p)%p)%p;
    return "d = "+signs(d)+". Index "+(sign===0?2:1)+". Residue degree "+(sign>1?2:1)+". Field degree "+(sign===1?1:2)+".";
  },
  "a-compatible-tower": ([a,b]) => {
    const z=[9,3].filter(m=>(a-5)%m===0&&(b-3)%m===0);
    return "Mod 9 gives ("+(a%9)+", "+(b%9)+"). Mod 3 gives ("+(a%3)+", "+(b%3)+"). Matching floors "+z.length+".";
  },
  "signs-without-cost": ([m,p]) => {
    const d=m%4===1?m:-m;
    const c=Array.from({length:p},(_,i)=>i).some(x=>(x*x-d)%p===0)?1:-1;
    const b=measuredDifference(m,p);
    return "Sign "+signs(c)+". New trace "+signs(b)+". New count "+(p+1-b)+".";
  },
  "invariants-after-tensoring": ([k,c]) => {
    const dim=(c===1?[2,0,1,1]:[0,2,1,0])[k];
    return "Grid points fixed "+(9**dim)+" of 81. Fixed dimension "+dim+".";
  },
  "two-sequences-one-quadratic": ([p,k]) => {
    const a=measuredDifference(3,p);
    const h=thetaCoefficient(p**k)*(p**k%3===1?1:-1);
    const t=Math.round(2*p**(k/2)*Math.cos(k*Math.acos(a/(2*Math.sqrt(p)))));
    return "Trace "+signs(t)+". Series "+signs(h)+". Gap "+signs(h-t)+".";
  },
  "a-coefficient-at-a-time": ([n,y]) => {
    const largest=[17,13,7,5].find(p=>n%p===0);
    const b=thetaCoefficient(n)*(n%3===1?1:-1);
    return "Largest prime "+largest+". "+(largest>y?"Omitted":"Included")+". Product "+signs(largest>y?0:b)+". Full "+signs(b)+".";
  },
  "isolate-the-first-error": ([k,j,r]) => {
    let error=2;
    for(let i=0;i<r;i++)error*=k/j;
    return "At x = "+r+" the scaled value is "+(3-error).toFixed(3)+". Error "+error.toFixed(3)+".";
  },
  "the-negative-digits": ([a,b,p]) => {
    let d=1;
    while(b%(d*p)===0)d*=p;
    const t=b/d,u=a+(d*t)*20;
    let inv=0;
    if(d>1)while((t*inv)%d!==1)inv++;
    const x=(u*inv)%d;
    return "At "+p+" the fraction is "+x+"/"+d+". Remaining integral part ("+signs((a-t*x)/d)+")/"+t+".";
  },
  "the-reciprocal-ball": ([p,k,j]) => {
    let count=0,x=0;
    do {count++;x=(x+p**k)%p**j;}while(x);
    let real=0;
    for(let i=0;i<count;i++)real+=Math.cos(2*Math.PI*i/count);
    return "Phase count "+count+". Volume 1/"+p**k+". Transform "+(Math.abs(real)<1e-7?"0":"1/"+p**k)+".";
  },
  "a-character-inside-the-integral": ([p,h,b]) => {
    let s=0;
    for(let a=1;a<p;a++)s+=a**((p-1)/2)%p===1||b?1:-1;
    return "Sum of signs "+s+". Integral "+(s?"1/"+p**(2*h):"0")+".";
  },
  "gaussian-trades-width": ([k,j]) => {
    const g=x=>Math.exp(-Math.PI*x*x);
    return "At "+(j/2)+" input "+g(k*j/2).toFixed(6)+". Transform "+(g(j/(2*k))/k).toFixed(6)+".";
  },
  "change-theta-scale": ([k,n]) => {
    function total(t){
      let a=0;
      for(let i=-n;i<=n;i++)a+=Math.exp(-Math.PI*i*i*t);
      return a;
    }
    return "Direct "+total(1/(k*k)).toFixed(6)+". Reflected "+(k*total(k*k)).toFixed(6)+".";
  },
  "why-the-square-root-of-level": ([m,j]) => {
    const decay=x=>Math.exp(-Math.PI*x/(m*Math.sqrt(8))).toFixed(6);
    return "Level "+32*m*m+". First term "+decay(j/2)+". At the partner "+decay(2/j)+".";
  },
  "reflection-on-a-log-axis": ([k,b]) => {
    const series=t=>{
      let g=0;
      for(let j=1;j<=257;j+=4)g+=thetaCoefficient(j)*Math.exp(-2*Math.PI*j*t/Math.sqrt(32));
      return ((b?t:1)*g).toFixed(9);
    };
    return "At 1/"+k+" the value is "+series(1/k)+". At "+k+" the value is "+series(k)+".";
  },
  "pair-the-translates": ([m,h]) => {
    const units=Array.from({length:m},(_,a)=>a).filter(a=>[3,5,7,11].every(p=>m%p!==0||a%p!==0));
    const a=units[h-1],b=units.find(b=>(32*a*b+1)%m===0);
    return "Partner "+b+". Top left "+(1+32*a*b)/m+". Sign ratio "+(m%8<4?"1":"−1")+".";
  },
  "count-the-crossings": ([p,a]) => {
    const n=Array.from({length:(p-1)/2},(_,k)=>(a+p)*(k+1)).filter(i=>Math.round(i/p)>Math.floor(i/p)).length;
    const s=Array.from({length:p},(_,i)=>i).some(i=>(i*i-a)%p===0)?1:-1;
    return "Crossings "+n+". Sign "+signs(s)+".";
  },
  "two-heights-as-a-check": ([m,k]) => {
    let pos=0,neg=0;
    for(let n=1;n<=k;n+=4){
      let v=thetaCoefficient(n);
      for(const p of [3,5,7,11])if(m%p===0){
        const q=(n%p)**((p-1)/2)%p;
        v*=q===p-1?-1:q;
      }
      const r=Math.exp(-Math.PI*n/Math.sqrt(32*m*m));
      pos+=v*(r-4*r**4);
      neg+=v*(r+4*r**4);
    }
    return "Gap for +1 is "+Math.abs(pos).toFixed(6)+". Gap for −1 is "+Math.abs(neg).toFixed(6)+".";
  },
  "the-central-exponential-sum": ([m,k]) => {
    let value=0;
    const w=m%8<4?1:-1;
    for(let i=1;i<=k;i+=4){
      let c=thetaCoefficient(i);
      if(m>1){
        let a=1;
        for(let j=1;j<=(m-1)/2;j++)a=a*i%m;
        c*=a===m-1?-1:a;
      }
      value+=(1+w)*c/i*Math.exp(-2*Math.PI*i/Math.sqrt(32*m*m));
    }
    return "Root sign "+signs(w)+". Partial value "+signs(value.toFixed(8))+".";
  },
  "certify-with-intervals": ([m,k]) => {
    const [l,u]=m===1?[.32931,.32933]:[.69056,.69057];
    let a=0,b=0;
    for(let n=1;n<=k;n++){
      const c=2*thetaCoefficient(n)*(m===1?1:[0,1,-1][n%3])/n;
      a+=Math.floor(Math.min(c*l**n,c*u**n)*1e9+1e-6);
      b+=Math.ceil(Math.max(c*l**n,c*u**n)*1e9-1e-6);
    }
    const e=Math.ceil(4*u**(k+1)/(1-u)*1e9);
    const x=Math.floor((a-e)/1000)/1e6,y=Math.ceil((b+e)/1000)/1e6;
    return "Bounds "+signs(x.toFixed(6))+" to "+signs(y.toFixed(6))+". "+(x>0?"Positive.":"Inconclusive.");
  },
  "an-even-zero-at-forty-one": ([m,z]) => {
    function solve(h){
      let result=0;
      for(let i=-7;i<=7;i++)for(let j=-10;j<=10;j++)for(let k=-z;k<=z;k++){
        if(2*i*i+j*j+h*k*k===m)result++;
      }
      return result;
    }
    const a=solve(8),b=solve(32);
    return "R8 = "+a+". R32 = "+b+". D = "+signs(b-a/2)+". "+(z>=Math.floor(Math.sqrt(m/8))?"Complete.":"More slices possible.");
  },
};

// Volume VII uses independent expectations for each control setting.
const geometryChecks = {
  "a-curve-in-two-rings": ([p,a])=>{
    const squares=new Set(Array.from({length:p},(_,y)=>y*y%p));
    let n=0;
    for(let x=1;x<p;x++){
      const v=(x*x*x+a*x+p)%p;
      n+=v===0?1:squares.has(v)?2:0;
    }
    return "U has "+(n+1)+". V has "+(n+1)+". In common "+n+". Total "+(n+2)+".";
  },
  "why-the-poles-weigh-two-and-three": ([a,b])=>{
    const o=-(a+b)*2-b,p=(a+b)*2-b;
    return "Order at O is "+signs(o)+". Order at P is "+signs(p)+". Poles "+[o,p].filter(v=>v<0).length+".";
  },
  "workshop-the-two-infinities": ([p,c])=>{
    function roots(a){
      const r=(a%p)**((p-1)/2)%p;
      return r===0?1:r===1?2:0;
    }
    const count=Array.from({length:p},(_,i)=>roots(c*i**4+1)).reduce((a,b)=>a+b,0);
    return "Affine "+count+". Infinity "+roots(c)+". Completed "+(count+roots(c))+". Add-one rule "+(count+1)+".";
  },
  "the-surviving-height": ([p,b,m])=>{
    const term=m<0&&m+2>0?b%p:0;
    return "Coefficient in the field "+(b%p)+". Class coordinate "+term+". Repair "+(!term?"possible":"impossible")+".";
  },
  "counting-poles-with-a-budget": ([n,d])=>{
    const gaps=Math.min((d-1)/2,Math.floor((n+1)/2));
    return "Bound "+n+". Dimension "+(n+1-gaps)+". Missing orders "+gaps+".";
  },
  "pair-the-two-gaps": ([p,a,b])=>{
    const v=[[1,1],[2,p-1]].map(([i,j])=>(a*i+b*j)%p);
    const rank=(p-1-2)%p===0?1:2;
    return "Measurements "+v[0]+" and "+v[1]+". Matrix rank "+rank+".";
  },
  "two-lifts-in-the-hasse-interval": ([p,r])=>{
    const list=[-p,0,p].map(d=>r%p+d).filter(x=>x*x<=4*p).map(signs);
    return "Lifts modulo "+p+" inside the bound are "+(list.join(", ")||"none")+".";
  },
  "twenty-five-columns-by-two-routes": ([a,b])=>{
    const sq=(x,y)=>((x*x+3*y*y)%5+5)%5;
    let d=0;
    for(let x=0;x<5;x++)for(let y=0;y<5;y++){
      const norm=(sq(x,y)*sq(x*x+2*y*y+a,2*x*y+b))%5;
      d-=norm===0?0:norm===1||norm===4?1:-1;
    }
    return "Count "+(26-d)+". Trace "+signs(d)+". Residue "+((d+25)%5)+". Norm "+sq(2*a,2*b)+".";
  },
  "workshop-a-zero-that-moves": ([a,j])=>{
    const t=6*a%7;
    return "Trace "+t+". Image ("+(j===1?t+",3":"0,0")+"). Transposed ("+(j===1?t:3)+",0).";
  },
  "lifting-one-root-at-a-time": ([p,b,d])=>{
    const n=b!==0?1:d===0?p:0;
    return "Starting square "+b**2%p+". Lifts "+n+".";
  },
  "labels-at-a-geometric-point": ([p,a,r])=>{
    const fixed=(a**((p-1)/2)%p)**r%p===1;
    return "Stalk size 2. Image of u is "+(fixed?"u":"−u")+". Sections "+(fixed?2:0)+".";
  },
  "workshop-a-three-cycle": ([d,r,s])=>{
    let a=d,b=r;
    while(b)[a,b]=[b,a%b];
    return "Zero maps to "+(d*r+r*s)%d+". Fixed labels "+(d===a?d:0)+". Invariant dimension "+a+".";
  },
  "pull-back-the-signs": ([p,x,r])=>{
    const v=(x**3-x)%p;
    if(!v)return "Outside U. One rational height and no pullback value.";
    const t=(v**((p-1)/2)%p)**r%p===1?1:-1;
    return "Value "+v+". Kummer trace "+signs(t)+". Heights "+(1+t)+".";
  },
  "a-character-that-sees-the-inverse": ([x,s])=>{
    const exponent=[0,0,2,1,1,2,0][x];
    const index=s===1?(3-exponent)%3:exponent;
    return "Index reaching zero "+index+". Scalar "+["1","ζ","ζ²"][index]+". Fixed labels "+(index===0?3:0)+".";
  },
  "agreement-on-every-rational-input": ([a,b,m])=>{
    const c=m===0?0:2*b*b%3,d=m===0?b:m===1?a*b%3:0,t=b && m?1:0;
    return "Polynomial value "+c+" + "+d+"i. Field trace "+t+". Scalar "+["1","ζ","ζ²"][t]+".";
  },
  "when-a-map-falls-back-to-zero": ([a,b,x])=>{
    const failures=a%3===b%3?0:6;
    return "Chosen input gives "+a*x%3+" and "+b*x%3+". Failures among nine inputs "+failures+".";
  },
  "why-the-one-twist-divides": ([q,n])=>{
    const m=3**n;
    let z=1;
    for(let j=0;j<2*m/3-1;j++)z=z*q%m;
    return "Modulus "+m+". Inverse "+z+". Previous inverse "+z%(m/3)+".";
  },
  "the-cancellation-inside-a-complex": ([r,u])=>{
    const h=1-(-2)**r,loses=3**r-u**r;
    return "Term sum "+signs(h+loses)+". Surviving sum "+signs(h)+". Difference "+signs(loses)+".";
  },
  "one-closed-puncture-two-labels": ([d,r])=>{
    const lost=r%d===0?d:0;
    return "Dimension "+(d-1)+". Middle trace "+signs(lost-1)+". Open count "+(3**r+1-lost)+".";
  },
  "a-node-remembers-two-branches": ([p,a,r])=>{
    const sign=a**((p-1)/2)%p===1?1:-1,t=sign**r;
    return "Branch labels fixed "+(t+1)+". Middle trace "+signs(t)+". Nodal count "+(p**r+1-t)+".";
  },
  "degrees-on-a-product": ([a,b,r])=>{
    const q=5**r,first=q-(r%2?a:1),second=q-(r%2?b:1);
    return "Degree-three trace "+signs(q*(2*q-first-second))+". Product count "+first*second+".";
  },
  "count-the-punctures-not-the-heights": ([s,a])=>{
    const h=a?2*((s-2)/2):s-1,t=Number(!a);
    return "Middle dimension "+h+". Top dimension "+t+". Euler characteristic "+signs(t-h)+".";
  },
  "delete-a-whole-orbit": ([d,e,r])=>{
    const count=r%d===0?d:0,v=count?d*e**(r/d):0;
    return "Fixed lines "+count+". Removed trace "+signs(v)+". Change "+signs(-v)+".";
  },
  "the-same-geometry-with-another-return": ([p,c])=>{
    const delta=measuredDifference(1,p);
    const twist=c**((p-1)/2)%p===1?1:-1;
    return "Original count "+(p+1-delta)+". Twist count "+(p+1-twist*delta)+". Signs changed "+(twist===1?0:p-3)+".";
  },
  "nine-inputs-for-a-quintic": ([a,b,c])=>{
    const mul=([i,j],[k,l])=>[i*k-j*l,i*l+j*k];
    let n=1,m=1;
    for(let i=0;i<3;i++)for(let j=0;j<3;j++){
      const x=[i,j],y=mul(x,x),[e,f]=mul(mul(y,y),x);
      for(let s=0;s<3;s++)for(let t=0;t<3;t++){
        const [r,z]=mul([s,t],[s,t]);
        if((r-c*(e+a*i+b))%3===0 && (z-c*(f+a*j))%3===0){
          m++;
          if(!j&&!t)n++;
        }
      }
    }
    return "First count "+n+". Second count "+m+".";
  },
  "check-the-four-root-sizes": ([a,b])=>{
    const d=a*a-4*b+24,n=48-a*a-d;
    const pass=n>=0 && n*n>=4*a*a*d;
    return "Discriminant "+signs(d)+". Pair sums "+(d<0?"nonreal":pass?"inside":"outside")+".";
  },
  "workshop-two-extreme-counts": ([a])=>{
    const n=a===1?5+40+1:a===-1?5+1:25+1;
    return "First count 6. Second count "+n+". Pair coefficient "+signs({1:10,"-1":-10,2:0}[a])+".";
  },
  "move-one-branch-value": ([t])=>{
    const count=[9,7,8,4,8,12,8][t];
    return t<=1?"Singular. Formal trace "+signs(8-count)+".":"Trace "+signs(8-count)+". Completed count "+count+".";
  },
  "remove-the-determinant-line": ([p,k])=>{
    const values=[];
    for(let t=2;t<p;t++){
      let n=0;
      for(let x=0;x<p;x++)for(let y=0;y<p;y++)if((y*y-x*(x-1)*(x-t))%p===0)n++;
      values.push((p-n)**2-k*p);
    }
    return "Settings "+(p-2)+". Sum "+signs(p*(p-2)*(1-k)-3)+". Range "+signs(Math.min(...values))+" to "+signs(Math.max(...values))+".";
  },
  "workshop-delete-a-setting": ([p,t,r])=>{
    const a=(p===7?[0,4,0,-4,0]:[6,-2,-2,-2,2])[t-2];
    const u=a*a-p,d=[0,u,u*u-2*p*u,u**3-3*p*u*u+3*p**3][r];
    return "Stalk trace "+signs(d)+". New sum "+signs(-3-d)+". Middle trace "+signs(d+3)+".";
  },
};

// Volume VIII uses independent expectations for each control setting.
const spectraChecks = {
  "two-scales-at-seven": ([p,s])=>{
    const t={5:3,7:3,11:6,13:2}[p];
    let a=p;
    for(let x=0;x<p;x++)for(let y=0;y<p;y++)if((y*y-x*(x-1)*(x-t))%p===0)a--;
    const sym=a*a-p;
    return "Standard "+signs(s*a)+". Symmetric on unit scale "+signs(sym)+"/"+p+". Restored "+signs(sym)+".";
  },
  "an-operator-needs-representatives": ([b,k])=>{
    const perm=[[],[0,-1,1,3,2,4],[-1,1,2,3,4,0],[1,0,3,4,2,-1]];
    const t=perm[k][b+1],name=x=>x<0?"∞":String(x);
    return "Label "+name(b)+" goes to "+name(t)+". "+(t===b?"Fixed.":"Moved.");
  },
  "workshop-a-fractional-lattice": ([p,h,c])=>{
    const modulus=p**(h+2);
    const count=(modulus**2-(modulus/p)**2)/(modulus-modulus/p);
    return "Exponents "+signs(c-1)+" and "+signs(h+1+c)+". Terms "+count+".";
  },
  "a-finite-average-inside-k": ([p,n,k])=>{
    const m=p**n;
    let count=0;
    for(let i=0;i<m;i++)for(let j=0;j<m;j++)if(i%p!==0||j%p!==0)count++;
    const h=count*(m*m-m*m/p);
    return "Group size "+h+". Matrices per line "+h/(p+1)+". Mean "+[1,0,p][k]+"/"+(p+1)+".";
  },
  "the-adjoint-moves-the-center": ([p,d,t])=>{
    const [x,y]=[[3,0],[0,3],[2,2],[2,-2],[0,5],[7,0],[0,0]][t];
    const r=Math.abs(d)===1?d:0,i=(d-r)/2;
    return "Adjoint "+(r*x+i*y===x&&i*x-r*y===y?"passes":"fails")+". Norm bound "+(Math.hypot(x,y)<=p+1?"passes":"fails")+".";
  },
  "workshop-which-middle-moves": ([p,r])=>{
    const total=p*(p+1)*(p+1)*p**(r-1),far=total*p/(p+1),near=(total-far)/p;
    return "Far "+far+". Middle "+(total-far-near)+". Near "+near+". Total "+total+".";
  },
  "extend-a-value-from-k": ([a,b,t])=>{
    const n=t===1?0:t===0?b-a:2*(b-a);
    return "Exponent of √p is "+signs(n)+". "+(n===0?"Value one.":"Value differs from one.");
  },
  "all-neighbors-at-the-identity": ([p,a,b])=>{
    const re=k=>Math.round(Math.cos(Math.PI*k/2)),im=k=>Math.round(Math.sin(Math.PI*k/2));
    const msg=(x,y)=>"("+signs(x)+", "+signs(y)+").";
    return "Normalized sum "+msg(re(a)+re(b),im(a)+im(b))+" Product "+msg(re(a+b),im(a+b));
  },
  "two-bounds-for-the-same-operator": ([p,k])=>{
    return "Sum bound "+(k*k<=4*(p+1)**2?"passes":"fails")+". Unit pair "+(k*k<=16*p?"yes":"no")+".";
  },
  "the-inward-step-has-a-phase": ([p,a,d])=>{
    const z=a*a;
    const h2=z-(p+1),h4=z*z-(3*p+1)*z+p*(p+1);
    return "Second sum "+signs(d*h2)+". Fourth sum "+signs(h4)+".";
  },
  "mass-on-each-shell": ([p,s])=>{
    const x=p*p,y=p**s;
    return "Mass ratio "+(x>=y?x/y:"1/"+(y/x))+". Total "+(x<y?"finite.":"infinite.");
  },
  "quotient-by-the-constant-line": ([p,a,c])=>{
    let sum=a;
    for(let b=1;b<p;b++)sum+=c;
    return "Change "+signs(sum-a)+". Difference after U "+signs(c-a)+".";
  },
  "when-the-diagonal-must-vanish": ([p,m,h])=>{
    const d=Math.round(Math.max(1,p**(-m)/p**h));
    return "Phase order "+d+". "+(h < -m?"This shear forces zero.":m<0?"Try a smaller shear valuation.":"No integral shear forces zero.");
  },
  "a-polynomial-with-no-extreme-correction": ([j,m])=>{
    const z=[1,0,0,0];
    for(let k=1;k<=m;k++)z[k*j%4]++;
    return "Complete sum ("+signs(z[0]-z[2])+", "+signs(z[1]-z[3])+"). "+(j===0?"Repeated pair.":"Distinct pair.");
  },
  "translate-before-integrating": ([p,b])=>{
    const sum=k=>{
      let x=0,y=0;
      for(let r=0;r<p;r++){
        const t=r*r*k*2*Math.PI/p;
        x+=Math.cos(t);y+=Math.sin(t);
      }
      return k%p?[x,y]:[x-p,y];
    };
    const [u,v]=sum(1),[x,y]=sum(b),n=Math.round((x*u+y*v)/p),size=Math.round(x*x+y*y);
    return "Relative sum "+signs(n)+". Squared magnitude after averaging "+(size?size+"/"+(p-1)**2:"0")+".";
  },
  "glue-a-rational-lattice": ([a,b])=>{
    const c=Array.from({length:15},(_,k)=>k).find(t=>t%3===a&&t%5===b);
    return "Basis (15, 0), ("+c+", 1). Index 15.";
  },
  "a-real-vector-of-weight-k": ([k,q,t])=>{
    const x=Math.round(Math.cos(k*q*Math.PI/4)),y=Math.round(Math.sin(k*q*Math.PI/4));
    const z=x===1?"1":x===-1?"−1":y===1?"i":"−i";
    return "Magnitude multiplier "+Math.sqrt(t**k)+". Phase "+z+".";
  },
  "find-the-period-at-another-cusp": ([n,c])=>{
    let a=n,b=c*c;
    while(b)[a,b]=[b,a%b];
    return "Width "+n/a+". Finite mass "+(a===n?"1":"1/"+(n/a))+".";
  },
  "a-second-curve-at-level-eleven": ([p])=>{
    const a={2:-2,3:-1,5:1,7:-2,13:4,17:-2,19:0}[p];
    return "Trace "+signs(a)+". Product coefficient "+signs(a)+". Points "+(p+1-a)+".";
  },
  "agreement-except-finitely-many": ([q,p])=>{
    let t=1;
    for(let k=0;k<(q-1)/2;k++)t=t*p%q;
    const a={2:-2,3:-1,5:1,7:-2,19:0}[p],b=t===1?a:-a;
    return "Sign "+signs(t===1?1:-1)+". Coefficients "+(a===b?"agree.":"differ.")+" Twisted "+signs(b)+".";
  },
  "workshop-reconstruct-an-index": ([p,r,k])=>{
    const a={2:-2,3:-1,5:1,7:-2}[p],c=signs([1,a,a*a-p,a**3-2*p*a][r]);
    const n=(p**r)*[1,11,121][k];
    return "Fourier "+c+". Finite "+c+"/"+n+". Shifted "+c+"/√"+n+".";
  },
  "delete-every-multiple": ([p,n])=>{
    const a=[0,1,...Array(n-1).fill(0)];
    for(let j=1;j<=n;j++)for(const s of [j,11*j])for(let k=0;k<2;k++){
      for(let i=n;i>s;i--)a[i]-=a[i-s];
    }
    const d=n%p===0?0:a[n],z=n%(p*p)===0?p*a[n/(p*p)]:0;
    return "Original "+signs(a[n])+". After one correction "+signs(d-z)+". Depleted "+signs(d)+".";
  },
  "the-angle-of-two-translates": ([p,k])=>{
    const a={2:-2,3:-1,5:1,7:-2}[p],v=[-p-1,0,a,0,p+1,1][k+2];
    return "Gram determinant "+((p+1-v)*(p+1+v))+"/"+(p+1)**2+". "+(Math.abs(k)===2?"Dependent.":"Independent.");
  },
  "correct-the-diagonal-series": ([u,v,r])=>{
    const c=(a,r)=>a===1?r+1:r%2===0?1:0,d=j=>c(u,j)*c(v,j);
    let t=0;
    for(let j=0;j<=r/2;j++)t+=(u*v)**j*d(r-2*j);
    return "Tensor "+t+". Correction "+signs(d(r)-t)+". Diagonal "+d(r)+".";
  },
  "which-number-goes-under-the-root": ([p,f])=>{
    let q=1;
    for(let j=0;j<f;j++)q*=p;
    const composite=Array.from({length:q-2},(_,k)=>k+2).some(v=>q%v===0);
    return "Orbit "+(q*q-1)/(q-1)+". Scalar squared "+(q*2*2)+". Extra premise "+(composite?"passes.":"fails.");
  },
  "planes-first-lines-second": ([v,w])=>{
    const digits=n=>("000"+n.toString(2)).slice(-3);
    const x=digits(v).split("").reduce((n,t,i)=>n+Number(t)*Number(digits(w)[i]),0)%2;
    return "Dot product "+(x?"1. Outside.":"0. Contained.")+" Plane "+digits(w)+", line "+digits(v)+".";
  },
  "subset-positions-not-distinct-values": ([t,j])=>{
    const n=[1,4,6,4,1][j],v=[[1,2,2,2,1],[1,0,-2,0,1],[1,4,6,4,1],[1,-4,6,-4,1]][t][j];
    return "Subsets "+n+". Sum "+signs(v)+". Scalar "+signs(v*[1,8,16,8,1][j])+".";
  },
  "the-actual-three-by-three-map": ([a,b,c,d])=>{
    const M=[[a*a,a*b,b*b],[2*a*c,a*d+b*c,2*b*d],[c*c,c*d,d*d]];
    let n=0;
    for(let j=0;j<3;j++)n+=M[0][j]*(M[1][(j+1)%3]*M[2][(j+2)%3]-M[1][(j+2)%3]*M[2][(j+1)%3]);
    const z=a*d-b*c;
    return "Input determinant "+signs(z)+". Output trace "+signs((a+d)**2-z)+". Output determinant "+signs(n)+".";
  },
  "test-a-cubic-for-a-preimage": ([q,x,y,d])=>{
    const m=q*d+x;
    return "Second test "+(y*d===x?"passes. Required square "+signs(m)+".":"fails. No pair for this d.");
  },
  "workshop-defend-the-spectrum": ([p])=>{
    const [a,b]={3:[-1,0],5:[1,-2],7:[-2,0],13:[4,6],17:[-2,2],19:[0,0],
      23:[-1,0],29:[0,-10],31:[7,0],37:[3,-2]}[p];
    return "Rank two "+(a===b?"agrees.":"differs.")+" Rank three "+(Math.abs(a)===Math.abs(b)?"agrees.":"differs.")+" Scalars "+signs(a**2-p)+", "+signs(b**2-p)+".";
  },
};

// Volume IX uses independent expectations for each control setting.
const convolutionChecks = {
  "a-line-of-intermediate-lattices": ([p,a])=>(a<0?"At infinity":"Label "+a)+". Vectors "+p+". Lines "+((p*p-1)/(p-1))+".",
  "which-tangent-do-we-mean": ([p,u])=>"Square only "+p**(u?2:4)+". Reduced "+p**(u?2:3)+".",
  "workshop-resolve-the-return": ([p,r])=>{
    const q=p**r,lines=(q*q-1)/(q-1),units=q*q-q;
    return "Chains "+lines*lines+". Endpoints "+((q**4-q*q)/units+1)+". Exceptional fiber "+lines+". Excess "+q+".";
  },
  "the-link-of-the-cone": ([p,d])=>"Nonzero local degrees "+(p===2?Array.from({length:d},(_,i)=>i+2).join(", "):d+1)+".",
  "isolate-the-exceptional-class": ([x,y])=>"Pairing "+signs(y-2*x)+". Projection "+signs(x-y/2)+"E. Remainder "+signs(y/2)+"E + ("+signs(y)+")F.",
  "workshop-where-the-extra-q-goes": ([q,u,v])=>"Normalized square "+signs(u*u+2*u*v+v*v)+". Symmetric "+signs(u*u+u*v+v*v)+". Determinant "+signs(u*v)+".",
  "two-lines-of-flags": ([q,c])=>"Flags "+(2*(q+1)-1-(1-c))+". Connected components over C "+(c?1:2)+".",
  "walk-between-dominant-pairs": ([n,j])=>{
    const all=[1,n,n*(n-1)/2][j],bad=[0,1,n][j];
    return "Words "+all+". Illegal "+bad+". Multiplicity "+(all-bad)+".";
  },
  "workshop-count-the-three-leg-fiber": ([d,a])=>{
    const tr=d**(3-a);
    return "Fixed words "+tr+". Total trace "+tr+".";
  },
  "a-pencil-at-the-boundary": ([t,h])=>{
    const complete=new Set([2,2+t]).size===2||h===0;
    return "Independent eigenvectors "+(complete?2:1)+". Rank "+(complete?2:3)+". Border rank 2.";
  },
  "add-the-three-tangents": args=>{
    const overlap=[7,3,2,0][args.filter(i=>i!==1).length];
    return "Shared "+overlap+". Combined rank "+(14-overlap)+".";
  },
  "workshop-a-missing-velocity": ([d,h])=>{
    const fmt=n=>String(n).replace("-","−");
    return "Scaled old test "+fmt(d*(1-h))+". Scaled transported test "+fmt(3-h)+".";
  },
  "assemble-five-rectangles": ([i,j,k])=>{
    const word=""+i+j+k,entry=["123","231","312"].includes(word)?1:["132","213","321"].includes(word)?-1:0;
    const canceled=["121","131","133","212","232","233"];
    return "Contributions "+(canceled.includes(word)?2:Math.abs(entry))+". Entry "+String(entry).replace("-","−")+".";
  },
  "a-kernel-in-characteristic-two": ([p,t])=>{
    const a=t%p,dimension=a===0?2:a===3%p?1:0;
    return "Diagonal kernel size "+p**dimension+". Matrix rank "+(9-dimension-(a===0?6:0))+".";
  },
  "workshop-vary-three-signs": ([u,v])=>{
    const value=u**6*v**3-u**3*v**6;
    const rk=!u&&!v?0:!u||!v?6:u===v?8:9;
    return "Determinant "+String(value).replace("-","−")+". Wedge rank "+rk+".";
  },
  "why-the-blocks-repeat": ([r,m,n])=>"Ones "+r*m*n+". Rank "+r+".",
  "average-a-gaussian-shadow": ([g,h])=>{
    const w=Math.max(Math.abs(3*g),Math.abs(4*h),Math.abs(3*g-4*h));
    return "Range "+w+". Variation "+2*w+".";
  },
  "copy-a-function-of-an-index": ([p,m])=>{
    const base=p===3?3:0,low=p===3?4-m:0;
    return "Least order "+low+". Cost in units of ln p "+(base-low)+".";
  },
  "price-a-kernel-direction": ([d,k])=>"Squared norm "+k+". Rank "+(k*d-k)+".",
  "close-the-two-error-bound": ([r,q,b,h])=>{
    const L=({0:0,1:1,3:2,7:3})[h],a=1+h*h;
    let s=0,R=1;
    while(s*a<r)s++;
    while(R*a*(q+b)<r*(q-L))R++;
    return "Block rank at least "+s+". Approximation rank at least "+R+".";
  },
  "a-geometric-progression-of-rows": ([r,q])=>{
    let sum=0;
    for(let d=1;d<r;d++)sum+=(r-d)*(2**q)**(2*(r-d-1));
    return "Bits "+((r-1)*q)+". Scaled squared error "+sum+". Rank lost "+(r-1)+".";
  },
  "the-slope-at-zero": ([p,l])=>{
    const x=p**l,u=x*x+x+1;
    return "Mean "+((x+2)/u).toFixed(5)+". Variance "+((x**3+4*x*x+x)/u**2).toFixed(5)+".";
  },
  "decode-the-order-polynomial": ([b,k])=>{
    const scores=[b*b+2,3*b,b*b+b+1,2*b*b+b,b*b+2*b,2*b*b+1,2*b+1,b+2,3*b*b,3];
    return "Score "+scores[k]+". Matching lists "+scores.filter(n=>n===scores[k]).length+".";
  },
  "multiply-the-depth-lists": ([a,b])=>{
    let u=a,v=b;
    while(v)[u,v]=[v,u%v];
    return "Smith list 1, "+u+", "+a*b/u+", "+a*b+".";
  },
  "a-prime-with-unequal-weights": ([a,b,l])=>"Three times the weighted mean "+((2*a+4*b)*l)+". Equal mean "+((a+b)*l)+".",
  "bend-the-scale-curve": ([a,b,x])=>"Ordinary midpoint "+(x*(a+b)/(2*a*b)).toFixed(3)+". Correct position "+(2*x/(a+b)).toFixed(3)+".",
  "a-record-with-two-signs": ([p,w,l])=>{
    const x=p**(l/w);
    return "First "+(w*Math.log((1+x)/2)).toFixed(4)+". Second −"+(w*Math.log(2*x/(x+1))).toFixed(4)+". Mean magnitude "+(Math.log(p**l)/2).toFixed(4)+".";
  },
  "eight-units-and-a-two": ([k,p])=>{
    // Binary ranks from independent bit-vector elimination of the word slices.
    const rank=[[0,16,16,16,24,28,28,36,44,44,48,54,54,54,54,54,54,54,64,64,70,72,76,76,80],
                [64,62,62,62,64,66,66,66,66,66,66,72,74,76,76,76,74,76,80,78,78,80,78,80,78]][p][k];
    return "Binary rank "+rank+". Missing "+(81-rank)+".";
  },
  "reverse-the-surviving-words": ([a,b])=>{
    const cycle=[0,2,3,1],prev=[0,3,1,2];
    return "Pivot "+a+b+". Middle "+cycle[a]+cycle[b]+". Greatest output "+prev[a]+prev[b]+".";
  },
  "move-one-leg-off-the-line": ([x,y])=>{
    const total=Math.sqrt(x*x+y*y)+Math.sqrt((x-6)**2+y*y);
    return "Lower 6. Shared "+(3+total/2).toFixed(3)+". Upper "+total.toFixed(3)+".";
  },
};

// Volume X uses independent expectations for each control setting.
const researchChecks = {
  "twelve-pairs-over-five": ([a,b])=>{
    const roots=[];
    const times=([x,y],[u,v])=>[(x*u+2*y*v)%5,(x*v+y*u)%5];
    const x=[a,b],cube=times(times(x,x),x);
    for(let c=0;c<5;c++)for(let d=0;d<5;d++){
      const y=[c,d],z=times(y,y);
      if(cube.every((n,i)=>(z[i]+x[i])%5===n))roots.push("("+c+", "+d+")");
    }
    return "Conjugate cell ("+a+", "+(5-b)%5+"). Roots "+(roots.join(" and ")||"none")+".";
  },
  "change-the-clock-field": ([f,r])=>{
    let k=f;
    while(f%k || r%k)k--;
    return "Circles "+k+". Labels each "+f/k+". Length each "+f*r/k+" ln q.";
  },
  "test-a-trace-by-intersections": ([q,n])=>{
    const a=q+1-n,d=a*a-4*q;
    return ("Trace "+a+". Divisor square "+2*d+". "+(d===0?"Equality.":d>0?"Impossible.":"Inside bound.")).replace(/-/g,"−");
  },
  "when-local-poles-collide": ([a,b,u,v])=>{
    let shared=0;
    for(let i=0;i<a;i++)for(let j=0;j<b;j++)if(b*(2*i+u)===a*(2*j+v))shared++;
    return "Distinct heights "+(a+b-shared)+". Shared "+shared+".";
  },
  "a-tent-over-the-returns": ([d,n])=>{
    const m=Math.floor(d/2);
    let y=d/2;
    if(d%2)for(let i=1;i<=n;i+=2)y+=4/(Math.PI**2*d*i*i);
    return "Samples "+(1+2*m-2*m*(m+1)/d).toFixed(5)+". Frequencies "+y.toFixed(5)+".";
  },
  "which-way-round-at-seven": ([p,e])=>{
    const a=[null,0,2,1,1,2,0][p%7]*e%3;
    return "Residue "+p**e%7+". Exponents "+a+" and "+[0,2,1][a]+". Product exponent 0.";
  },
  "three-residues-for-a-cubic": ([p])=>{
    const roots={5:"2",7:"5",11:"6",17:"5",19:"6",23:"3, 10",37:"13",43:"10",53:"37",59:"4, 13, 42",101:"20, 89, 93"};
    return "Roots "+(roots[p]||"none")+". Repeated "+Number(p===23)+".";
  },
  "subtract-the-constant-line": ([g,m])=>{
    const tr=g===0?2:g===1?(m%2?0:2):m%3?-1:2;
    return "Fixed "+(1+tr)+". Plane trace "+(tr<0?"−1":tr)+". Determinant "+(g===1&&m%2?"−1":"1")+".";
  },
  "one-root-stops-after-one-digit": ([r,k])=>{
    const a=r===3?(1+3*k)%23:20;
    return "Candidate "+(r+23*k)+". Residual "+a+". "+(a===0?"Lifts.":"Fails.");
  },
  "count-two-ellipses": ([n,k])=>{
    function count(m,d){
      let total=0;
      for(let y=-3;y<=3;y++)for(let x=-4;x<=4;x++)if((d*x+y)**2+23*y*y===m*n)total++;
      return total;
    }
    const a=count(4,2),b=count(8,4);
    return ("Counts "+a+" and "+b+". Coefficient "+(a-b)/2+".").replace(/-/g,"−");
  },
  "send-an-ideal-class-to-a-cycle": ([p,m])=>{
    let r=0;
    for(let i=0;i<p;i++)if((i**3-i-1)%p===0)r++;
    const lens=r===0?[3]:r===3?[1,1,1]:[1,2];
    const f=lens.filter(a=>m%a===0).reduce((u,v)=>u+v,0);
    return "Initial count "+r+". Cycle order "+Math.max(...lens)+". After extension "+f+".";
  },
  "two-coefficients-after-modularity": ([n,k])=>{
    let coeff=[1];
    for(let j=1;j<=k;j++){
      const prev=coeff;
      coeff=Array.from({length:n},(_,i)=>(prev[i]||0)-(prev[i-j]||0));
    }
    const p=(coeff[n-1]||0)-(k>0?coeff[n-24]||0:0);
    const b=[0,1,-1,-1,0,0,1,0,1,0,0,0,0,-1,0,0,-1,0,0,0,0,0,0,1,-1,1,1][n];
    return ("Product "+p+". Theta "+b+". "+(k>=n-1?"Cutoff sufficient.":"Check later factors.")).replace(/-/g,"−");
  },
  "count-the-pieces-of-the-square": ([m])=>{
    let positive=0,rotation=0;
    for(let k=0;k<2**m;k++){
      const j=k.toString(2).replace(/0/g,"").length;
      if(j%2===0)positive++;
      if((m+j)%3===0)rotation++;
    }
    return "Swap "+positive+". Cycle "+rotation+". Whole group "+rotation/2+".";
  },
  "recover-a-lost-diagonal-direction": ([m,e])=>{
    const n=2**(m-1);
    return "True degree "+n+". Early degree "+(e?0:1)+". Lost "+(n-1+e)+".";
  },
  "workshop-defend-an-artin-square": ([p,k])=>{
    if(p===7&&k!==0)return "Degree 0. No retained roots.";
    let a=0;
    if(p!==7)while(3**a%7!==p**k%7)a++;
    return "Degree "+(p===23?2:4)+". Twist exponent "+a%3+".";
  },
  "angles-from-filtration-dimensions": ([m,n,a])=>{
    if(m<n)return "Impossible filtration. Step two is larger than step one.";
    const v=[...Array(n).fill(a-4),...Array(m-n).fill(a-2),...Array(3-m).fill(a)];
    const paired=v.every(x=>v.filter(y=>y===x).length===v.filter(y=>y===-x).length);
    return ("Angles "+v.join(", ")+". "+(paired?"Real shape possible.":"Unpaired angle.")).replace(/-/g,"−");
  },
  "an-index-or-a-multiset": ([n,k,s])=>{
    if(k>n)return "Too many minus signs for this rank.";
    const b=Array(n+1).fill(0);
    for(let i=0;i<2**n;i++){
      const bits=i.toString(2).padStart(n,"0"),r=bits.split("1").length-1;
      const sign=(-1)**(bits.slice(0,k).split("1").length-1);
      b[r]+=sign*s**(r*(n-r)/2);
    }
    return ("Scaled values "+b.join(", ")+".").replace(/-/g,"−");
  },
  "a-strip-in-the-determinant": ([n,j,d])=>{
    let k=0;
    while(j>=n*d){k--;j-=n*d;}
    return ("Step "+n*d+". Use power "+k+". Final exponent "+j+".").replace(/-/g,"−");
  },
  "the-arrow-at-eleven": ([s,b,d])=>{
    let values=[2*s-1];
    if(b===0)values.push(11*(2*s-1));
    const z=values.reduce((x,y)=>x+y**d,0);
    return ("Degree "+values.length+". Geometric trace "+z+".").replace(/-/g,"−");
  },
  "a-longer-string-at-eleven": ([m,j])=>{
    let terms=Array.from({length:m+1},(_,k)=>[k,1]);
    for(let t=0;t<j;t++)terms=terms.filter(([k])=>k>0).map(([k,c])=>[k-1,k*c]);
    const top=terms.length?terms[terms.length-1][1]:0;
    return "Rank "+terms.length+". Top coefficient "+top+". Kernel dimension "+(m+1-terms.length)+".";
  },
  "a-coefficient-that-stops-changing": ([n,d])=>{
    const N=[0,8,32,104,640,3208,15392],c=[0],b=[1];
    for(let i=1;i<=n;i++){
      c[i]=N[i];
      for(let r=1;r<i;r++)if(i%r===0)c[i]-=r*c[r];
      c[i]/=i;
    }
    for(let i=1;i<=n;i++){
      let z=0;
      for(let k=1;k<=i;k++)for(let r=1;r<=Math.min(d,k);r++)if(k%r===0)z+=r*c[r]*b[i-k];
      b[i]=z/i;
    }
    const f=j=>j<0?0:(5**(j+1)-1)/4;
    const full=f(n)+2*f(n-1)+5*f(n-2);
    return "Product "+b[n]+". Rational series "+full+". Missing "+(full-b[n])+".";
  },
  "certify-a-nonzero-slope": ([k])=>{
    const r=81/100,c=22/100;
    let a=0;
    for(const [n,b] of [[9,3],[13,6],[17,2]])if(n<k)a+=Math.ceil(1000*b*r**n/(c*n*n));
    const u=Math.ceil(2000*r**k/(k*c*(1-r**4)));
    return ("Earlier cost "+a+". Tail cost "+u+". Margin "+(626-a-u)+" thousandths.").replace(/-/g,"−");
  },
  "sixteen-possible-pairs": ([a,b,r])=>{
    const x=r%2?-a:a,y=r>=2?-b:b;
    const m=Number(x*y>0),n=Number(m&&[-5,-1,1,5].includes(x));
    const v=Number(n&&(a===5?[2,10]:[1,5]).includes(b));
    return "After signs "+m+". After two "+n+". After five "+v+".";
  },
  "workshop-two-proofs-of-one": ([e,b,k])=>{
    const diff=i=>e?2*b:2*(b-i);
    const nonzero=[0,1,2,3,4,5,6].every(i=>diff(i)!==0);
    return ("Twice the image "+(k+diff(k))+". "+(diff(k)?"Moved.":"Fixed.")+" "+(nonzero?"No fixed lift.":"A lift exists.")).replace(/-/g,"−");
  },
  "a-short-residue-of-a-long-wire": ([m,a])=>{
    const q=2**a,r=[1,m,m,m*m].map(x=>x-q*Math.round(x/q));
    const z=r.reduce((s,t)=>s+t*t,0),d=r[0]*r[3]===r[1]*r[2]?1:2;
    return "Rank "+d+". Squared norm "+z+". "+(Math.sqrt(z)<q/2?"Test applies.":"Test silent.");
  },
  "a-translation-that-silences-one-frequency": ([a,t])=>{
    const [r,i]=[[1,0],[0,1],[-1,0],[0,-1]][a*t%4];
    return ("Phase ("+r+", "+i+"). Squared factor "+(2+2*r)+".").replace(/-/g,"−");
  },
  "a-half-copy-fails-at-three": ([u,k])=>{
    const f=Math.floor(u/2)+2;
    const t=Array.from({length:k},(_,i)=>u-2*i).reduce((a,b)=>a*b,1)/2**k;
    return ((u%2&&f<=k?"First negative at "+f+".":"No negative yet.")+" Last product "+t+".").replace(/-/g,"−");
  },
  "a-quartic-from-eight-and-thirty-two": ([p,f])=>{
    const a=({3:0,5:-2,7:0,11:0,13:6,17:2,19:0,23:0,29:-10,31:0})[p];
    const z=[2,a,a*a-2*p,a**3-3*a*p][f];
    return ("Base count "+(p+1-a)+". Extension count "+(p**f+1-z)+". Trace "+z+" at power "+f+".").replace(/-/g,"−");
  },
  "multiply-roots-or-coefficients": ([p,r])=>{
    const [a,b]=({3:[0,-1],5:[-2,0],7:[0,0],11:[0,0],13:[6,-1],17:[2,0],29:[-10,-1],59:[0,2],101:[-2,2]})[p],e=b?1:-1;
    const q=[1,-a*b,e*(a*a-2*p)+p*b*b,-e*p*a*b,p*p];
    let z=[1];
    for(let j=1;j<=r;j++)z.push(-z.reduce((u,v,k)=>u+v*q[j-k],0));
    const h=(a,p)=>[1,a,a*a-p,a**3-2*a*p,a**4-3*a*a*p+p*p][r];
    const d=h(a,p)*h(b,e);
    return ("Diagonal "+d+". Adjustment "+(z[r]-d)+". Tensor "+z[r]+".").replace(/-/g,"−");
  },
  "workshop-defend-the-quartic": ([p])=>{
    const [a,b]=({2:[0,-1],3:[0,-1],5:[-2,0],7:[0,0],11:[0,0],13:[6,-1],17:[2,0],23:[0,1],
                 29:[-10,-1],31:[0,-1],37:[-2,0],41:[10,-1],53:[14,0],59:[0,2],101:[-2,2]})[p];
    const z=[1],u=[2,a],v=[2,b],l=b===2?[1,1,1]:b===0?[1,2]:[3];
    for(let j=1;j<=4;j++){
      if(j>=2)u[j]=u[j-1]*a-u[j-2]*p;
      v[j]=l.reduce((s,x)=>s+(j%x?0:x),-1);
      z[j]=-z.reduce((s,c,k)=>s+c*u[j-k]*v[j-k],0)/j;
    }
    const r=p===2?[1]:p===23?[1,0,23]:z;
    return ("Degree "+(r.length-1)+". Coefficients "+r.join(", ")+". All agree.").replace(/-/g,"−");
  },
};

const synthesisChecks = {
  "alternating-extensions": ([p,r]) => {
    const tr = a => {
      const v = [2,a];
      while (v.length<=r) v.push(a*v.at(-1) - p*v.at(-2));
      return signs(v[r]);
    };
    const [a,b] = {5:[-2,-2],7:[0,0],13:[6,-6],17:[2,-2]}[p];
    return "Traces "+tr(a)+" and "+tr(b)+".";
  },
  "a-larger-action-with-less-information": ([x,y,z]) => "Shared label price "+(z-x)+".",
  "workshop-recover-the-missing-sign": ([p,b]) => {
    const a = p+1-{29:40,13:8,17:16,7:8}[p];
    return "Tensor traces "+signs(a*b)+" and "+signs(-a*b)+".";
  },
  "count-a-framed-linear-system": ([c,q]) => {
    const sq = new Set(Array.from({length:q},(_,i)=>i*i%q));
    let irr=0, dbl=0;
    for (let i=0;i<q;i++) {
      const d=(i*i+4*q-4*c)%q;
      if (!d) dbl++;
      if (!sq.has(d)) irr++;
    }
    return "Irreducible "+irr+", double "+dbl+", split distinct "+(q-irr-dbl)+".";
  },
  "return-of-the-framed-line": ([u,r]) => "Fixed frames "+(r%[0,1,4,4,2][u] ? 0 : 4)+".",
  "along-the-product-fiber": ([p,t]) => {
    const sum={5:[-1,2,-2,2],7:[1,0,4,0],11:[1,0,-4,-4],13:[-1,-6,2,2]}[p][t-1];
    const zeros=t===1?1:2;
    const pos=(p-1-zeros+sum)/2;
    return "Positive "+pos+", zero "+zeros+", negative "+(pos-sum)+". Sum "+signs(sum)+".";
  },
  "invert-the-legendre-parameter": ([p,t]) => {
    const a={5:[-2,2,-2],7:[0,4,0],11:[0,-4,-4],13:[6,-2,-2]}[p][t-2];
    const squares=new Set(Array.from({length:p},(_,k)=>k*k%p));
    return "Counts "+(p+1-a)+" and "+(p+1-(squares.has(t)?a:-a))+".";
  },
  "design-a-finite-probe": ([w,h]) => {
    const y = h===0 ? Array(4).fill(1+w) : h===1 ? [1,-1,-1,1].map(x=>x*(w-1)) : [w,1,0,0];
    return "Output "+y.map(signs).join(", ")+".";
  },
  "count-primes-by-twisting": ([n,a]) => {
    const c={20:[1,3,2,1],30:[1,3,3,2],40:[2,4,3,2],50:[3,5,4,2],60:[3,5,5,3]}[n];
    return "Count "+c[a-1]+". Quartic real part "+signs(c[0]-c[3])+", imaginary part "+signs(c[1]-c[2])+".";
  },
  "cancellation-at-the-edge": ([k,n]) => {
    const w=[1,2,3,4].map(x=>1/(x+n));
    const size=k===1 ? Math.hypot(w[0]-w[3],w[1]-w[2]) : Math.abs(w[0]-w[1]-w[2]+w[3]);
    return "Next block at one "+size.toFixed(6)+". Uniform bound "+(Math.sqrt(2/k)/(n+1)).toFixed(6)+".";
  },
  "every-residue-has-infinitely-many-primes": ([s,n]) => {
    const composite=Array(n+1).fill(false), totals=[0,0,0,0];
    for(let p=2;p<=n;p++)if(!composite[p]){
      for(let j=p*p;j<=n;j+=p)composite[j]=true;
      if(p!==5) totals[p%5-1]+=Math.exp(-s*Math.log(p)/100);
    }
    return "Weighted sums "+totals.map(v=>v.toFixed(4)).join(", ")+".";
  },
  "the-price-between-neighbors": ([cut,r]) => {
    const c=cut===1?6:r+5;
    return "Line prices "+c+" and "+(cut===1?7-r:c)+".";
  },
  "expose-the-hidden-partition": ([w,h]) => {
    const gap=Math.sqrt(w*w+h*h)-h;
    return "Sum "+(gap+2*h).toFixed(2)+", repeated "+(2*h).toFixed(2)+", extra "+gap.toFixed(2)+".";
  },
  "a-weight-is-not-an-evaluation": ([x]) => {
    const orders={2:[1,2,4],6:[1,2,3],10:[1,2,7],4:[2,3,5],12:[2,3,4],3:[0,0,0],8:[3,3,3]};
    const [t,m,v]=orders[x];
    return "Order "+t+". Formal "+m+", actual "+v+".";
  },
  "the-word-mass-after-a-cut": ([n,k]) => {
    const choose=(a,b)=>{let c=1;for(let i=1;i<=b;i++) c=c*(a+1-i)/i;return c;};
    const start=Math.floor(n/k)+1;
    let mass=0;
    for(let i=start;i<=n;i++)for(let j=start;j<=n-i;j++)mass+=choose(n,i)*choose(n-i,j);
    return "Retained "+(mass*100/3**n).toFixed(2)+" percent.";
  },
  "a-minus-sign-lost-in-the-type": ([p,n]) => "Signed "+signs(p+1-n)+", natural "+(n>p+1?0:p+1-n)+".",
  "an-omitted-hecke-equation": ([s,q]) => "Normalized gap "+(8*s*s*q)+".",
  "no-common-row": ([a,b]) => {
    const choices=[[],["U"],["V"],["U","V"]];
    const same=choices[a].filter(x=>choices[b].includes(x)).length;
    return "Covered places "+[a,b].filter(Boolean).length+". Common witnesses "+same+".";
  },
  "a-signed-order-at-a-point": ([u,k]) =>
    (u<=0||k===0||[[2,1],[2,2],[4,-1]].some(([x,y])=>u===x&&k===y)?"Pass":"Fail")+" on the order clauses.",
  "calibrate-a-cubic-probe": ([p,d]) => {
    const readings={
      3:[0,0,0,0], 13:[-6,6,6,-6], 17:[0,0,0,0], 29:[10,-10,10,-10],
      41:[-10,10,-10,10], 257:[-2,-2,2,2], 269:[26,26,26,26],
    }[p];
    const k=readings[0], obs=readings[[1,-11,5,-55].indexOf(d)];
    return "Calibration "+k+". Observation "+obs+". "+(p===3?"Base trace zero.":p===17?"Plane trace zero.":"Ratio "+(obs/k)+".");
  },
  "recover-a-box-of-labels": ([u,v,p]) => {
    const even=(10+p)/2, u0=(10+u)/2, v0=(10+v)/2;
    const first=(u0+v0+even-10)/2;
    const counts=[first,v0-first,u0-first,even-first];
    return "Proposed counts "+counts.join(", ")+". "+(counts.every(x=>Number.isInteger(x)&&x>=0)?"Possible.":"Impossible.");
  },
  "workshop-defend-the-probes": ([a,b,y]) => {
    const actual={17:0,73:6,101:4,257:2,269:26};
    const distinct=new Set([a,b].filter(p=>[73,101,257].includes(p))).size;
    return "Paid readings "+actual[a]+" and "+actual[b]+". Candidates "+(4>>distinct)+". "+
      ({0:"Sealed.",52:"Try again. The reading is −52.","-52":"Correct. The reading is −52."})[y];
  },
};

const recoveryChecks = {
  "the-second-input": ([x,y]) => "First coordinates "+signs(x)+" and "+signs(x+y)+".",
  "footsteps-of-a-column": ([y,n]) => {
    let v=1;
    for(let k=0;k<n;k++) v+=y;
    return "After "+n+" steps the first coordinate is "+signs(v)+".";
  },
  "workshop-beyond-the-trace": ([n,c]) => {
    if(c) return c===1?"Readings 0 and 0.":"Readings 2 and 1.";
    let [a,b,d,e]=[1,0,0,1];
    for(let i=0;i<n;i++) [a,b,d,e]=[b,-a-2*b,e,-d-2*e];
    return "Readings "+signs(n%2?-2:2)+" and "+signs(a+e)+".";
  },
  "forget-the-horizontal-coordinate": ([x,y,k])=>"Recorded row "+signs(k*y)+".",
  "tilt-the-lift": ([m,t])=>"Difference "+signs([5-t,1,0][m])+".",
  "workshop-when-the-join-splits": ([r,m])=>{
    if(2*(2+r)===0) return "Singular.";
    const fits=[-2,-1,-.5,0,.5,1,2].filter(t=>2*t+(m===1?1:r)===(2+r)*t);
    return fits.length===0?"No section.":fits.length===1?"One section.":"Every lift works.";
  },
  "average-the-two-drops": ([t,x,y])=>"Midpoint coordinate "+signs(x+y)+".",
  "the-unchanged-average": ([w,y])=>"Gap "+signs((w-2)*y)+".",
  "workshop-three-lines-on-trial": ([p,b])=>"Stable lines including the horizontal one: "+(b%p===0?p+1:1)+".",
  "the-quarter-turn-equations": ([a,c,d])=>"Determinant "+signs((d?1:-1)*c*c-a*a)+". Rank "+(d&&c===a?(a?1:0):a+c?2:0)+".",
  "the-bar-in-the-character-pairing": ([a,b,h])=>"Average "+((h?a===b:(a+b)%4===0)?1:0)+".",
  "three-boxes-six-elements": ([a,m])=>"Numerator "+[12,3-m,3+m][a]+".",
  "a-word-acts-twice": ([g,h])=>{const v=["abc","bca","cab","acb","bac","cba"]; const out=[...v[h]].map(x=>v[g]["abc".indexOf(x)]);return "Product "+["e","r","r²","s","rs","r²s"][v.indexOf(out.join(""))]+". Images "+out.join(", ")+".";
  },
  "the-seven-dimensional-report": ([k])=>["Counts 1, 2, 2.","Impossible report.","Counts 1, 1, 2.","Impossible report.","Counts 0, 1, 1."][k],
  "workshop-a-subgroup-in-the-dark": ([a,b,c])=>"Ranks "+[a+c,a+b,a].join(", ")+". "+(b*c?"Minimum fails.":"Minimum agrees."),
  "choose-a-cubic-on-purpose": ([m])=>"Discriminant "+signs(4*m**3-27)+". "+([0,2].includes(m)?"Rational root.":m===3?"Square discriminant.":"Both screens pass."),
  "a-basis-made-of-root-differences": ([x,y,g])=>"Output "+[[0,1,2],[2,0,1],[0,2,1],[1,2,0]][g].map(i=>signs([x,y,-x-y][i])).join(", ")+".",
  "two-computations-of-one-trace": ([g,d])=>{const h=d?[0,2,1,3,5,4][g]:g,v=[[1,0],[-1,1],[0,-1],[1,-1],[0,1],[-1,0]][h];return "Trace "+signs([2,-1,-1,0,0,0][g])+". First column ("+v.map(x=>signs(x)).join(", ")+").";},
  "let-the-factors-give-the-orbits": ([p])=>"Roots "+({2:"none",5:"2",7:"5",11:"6",13:"none",23:"3, 10",59:"4, 13, 42",101:"20, 89, 93"})[p]+". "+(p===23?"Repeated root. Check inertia.":"Plane trace "+signs([2,13].includes(p)?-1:p<59?0:2)+"."),
  "a-direction-the-cubic-misses": ([p,a])=>{const h=[2,1,5,4,3,0][[2,3,5,11,13,29].indexOf(p)];return "Arithmetic exponent "+(a*h%6)+". Geometric exponent "+(a*(6-h)%6)+".";},
  "check-the-three-coefficients": ([g,t])=>{const y=[[1,-2,1],[1,0,-1],[1,1,1]].map(row=>row.reduce((s,c,i)=>s+c*t**i,0));return "Value "+signs(y[g])+". Matches "+y.filter(v=>v===y[g]).length+".";},
  "one-usable-prime-per-class": ([k,b])=>{const t=[[1,0],[1,1],[2,2],[0,0]][k].concat(b===3?2:b===59||b===101?0:1);return "Classes "+new Set(t).size+" of 3. "+(t.includes(2)?"Rows separated.":"Rows still agree.");},
  "a-character-beyond-every-finite-list": ([m,p])=>{const d=m**2+1,c=new Set(Array.from({length:p},(_,i)=>i*i%p));return "D = "+d+". Roots "+(p===2?2:d%p===0?1:c.has(d%p)?2:0)+".";},
  "workshop-a-prime-the-examiner-missed": ([m,j])=>{const u=m===5?[1,2,3,4]:[1,3,5,7],v=m===5?[1,3,2,4]:u;return "Hidden "+u[j]+". Inverse "+v[j]+". "+(u[j]===v[j]?"No help from inversion.":"Recover by conjugation.");},
  "two-lattices-one-rational-mirror": ([p,a,b])=>"Image ("+((a+p-b)%p)+", "+((2*b+p)%p)+"). "+(a===0&&b===0?"The input was zero.":p===2&&a*b!==0?"A nonzero class vanished.":"Nonzero image."),
  "three-invisible-signs": ([p,n])=>{let c=1;for(let i=0;i<n;i++)c=(c+c)%p;return "Traces "+(n%p)+" and "+((n*(p-1))%p)+". At 1 the polynomials give 0 and "+c+".";},
  "zeroes-below-the-first-block": ([b,c,z])=>"Determinant "+signs(-6-z*(b+3*c))+". "+(!z?"The line is invariant.":b+3*c===0?"Coincidence at this input.":"Product fails."),
  "characters-beyond-a-finite-group": ([a,b])=>"Dimension "+(a+b)+". Trace "+signs(2*a-b)+". Selected copies "+a+".",
  "a-measurement-for-an-extension": ([m,n,x])=>"Displacements "+signs(2*m-n)+" and "+signs(2*m+n)+". "+(m!==0&&Math.abs(2*m)===Math.abs(n)?"One action is the identity here.":"The identity test does not separate them here."),
  "workshop-what-traces-determine": ([k,p])=>p===0?(k===2?"Refuted. The sign lines remain nontrivial.":"Supported. Both layers are trivial in each action."):"Refuted. The fixed dimensions differ.",
};

const reciprocityChecks = {
  "which-error-is-smaller": ([p,x]) => {
    const order = n => [p,p**2,p**3,p**4,p**5].filter(q=>(n*n+1)%q===0).length;
    return "Depths "+order(2)+" and "+order(x)+".";
  },
  "let-the-derivative-pick": ([a,t]) => {
    const m=a<5?5:25, y=a+m*t;
    return "Child "+y+" leaves scaled remainder "+((y*y+1)%(5*m))/m+".";
  },
  "workshop-a-root-with-no-child": ([c,m]) => {
    let answers=[0];
    for(let q=1;q<=m;q*=3){
      const next=answers.flatMap(x=>[x,x+q,x+2*q]).filter(x=>(x*x-c)%(3*q)===0);
      if(q===m) return answers.length+" roots modulo "+q+" and "+next.length+" modulo "+3*q+".";
      answers=next;
    }
  },
  "a-ninth-residue": ([a,b]) => {
    const c=(a*a+b*b)%3;
    for(let u=0;u<3;u++)for(let v=0;v<3;v++){
      if((a*u-b*v+9)%3===1 && (a*v+b*u)%3===0) return "Constant "+c+". Inverse pair ("+u+", "+v+").";
    }
    return "Constant 0. The zero pair has no inverse.";
  },
  "one-product-two-readings": ([d,a,b]) => {
    const cols=[[a,b],[d*b,a]];
    return "Trace "+signs(cols[0][0]+cols[1][1])+", norm "+signs(cols[0][0]*cols[1][1]-cols[0][1]*cols[1][0])+".";
  },
  "a-tower-with-two-staircases": ([r,s]) => "Via "+(s?"π":"i")+" the norm is "+(r**4-4*r*r+16)+".",
  "workshop-two-quadratic-ports": ([p,d]) => {
    const roots=Array.from({length:p},(_,j)=>j).filter(x=>(x*x-d)%p===0).length;
    const units=[p*p-1,p*(p-1),(p-1)**2][roots];
    return units+" units among "+p*p+" pairs.";
  },
  "no-more-hidden-halves": ([d,m,b]) =>
    "Remainder "+(m%2-(d%4)*(b%2)+8)%4+" modulo 4.",
  "the-vanishing-generator": ([d,p]) => {
    if(p===2) return "Distinct roots 1 and "+(d%8===1?2:0)+".";
    const size=d%p===0?1:Array.from({length:p},(_,j)=>j*j%p).includes(d%p)?2:0;
    return "Distinct roots "+size+" and "+size+".";
  },
  "why-the-index-is-squared": ([c,k]) =>
    "Discriminants "+(4*c+1)+" and "+((4*c+1)*k*k)+". Ratio "+k*k+".",
  "who-keeps-the-chosen-prime": ([p,s,t]) => {
    const key=(s===1?"":"s")+(t===1?"":"t");
    return ((p===3?["","st"]:["","t"]).includes(key)
      ? key==="st"?"Same prime, new digit":"Every digit fixed":"Different prime")+".";
  },
  "a-clock-for-quotient-fields": ([k]) => {
    const total=[4,2,2,1,1,1].slice(0,k).reduce((a,b)=>a+b,0);
    return "Upper time "+total/4+". Image order "+(total>8?1:2)+".";
  },
  "workshop-two-wild-signs": ([j,d]) => {
    const size=n=>1+Number(n%2**(j+1)===0);
    return "At precision "+(j+1)+" the orders are "+size(d?12:4)+" and "+size(d?24:8)+".";
  },
  "three-coordinates-one-survivor": ([x,y,z]) => {
    const a=[x,y,z].map((q,j)=>(q+[y,x,-z][j])/2);
    return "Projection ("+a.map(signs).join(", ")+").";
  },
  "two-characters-one-inertia-group": ([a,b]) => {
    const [f,w,e]=[[0,0,0],[1,1,2],[1,2,3],[1,2,3]][a%2+2*(b%2)];
    return "First "+f+", Swan "+w+", exponent "+e+".";
  },
  "fuse-before-discarding": ([v,w]) => v===w?"Tensor coefficients −2 and 1.":"Tensor coefficients 0 and −1.",
  "workshop-restore-the-local-report": ([a,b]) => {
    const [d,e]=[[1,5],[1,5],[1,6],[0,8]][a+2*b];
    return "Degree "+d+", exponent "+e+".";
  },
  "near-one-has-many-depths": ([u,v]) => {
    const n=[3,9,27,81,243,729].filter(q=>u*v%q===1).length;
    return "Product "+u*v+" has gap depth "+n+".";
  },
  "lift-a-norm-with-the-trace": ([v,a]) => {
    const n=2+12*a+18*a*a;
    const d=[3,9,27,81,243].filter(q=>n%q===v%q).length;
    return "Corrected norm "+n+". Matching places through depth "+d+".";
  },
  "workshop-the-unit-that-fails": ([p,k,u]) => {
    const sign=k%2?-1:1;
    const ok=((sign*u)**((p-1)/2)-1)%p===0;
    return "Unramified "+(sign<0?"no":"yes")+", ramified "+(ok?"yes":"no")+".";
  },
  "which-way-does-the-prime-turn": ([f,n]) => {
    const pos=Array.from({length:f},(_,j)=>j).find(j=>(n-j)%f===0);
    const neg=Array.from({length:f},(_,j)=>j).find(j=>(n+j)%f===0);
    return "Arithmetic "+pos+", geometric "+neg+". "+(2*n%f===0?"Same action.":"Different actions.");
  },
  "restricting-a-turn": ([d,k]) => {
    const red=(n,m)=>n-m*Math.floor(n/m);
    return "Restriction "+red(k,d)+". Included exponent "+red(k*d,12)+", norm exponent "+red(k*d,12)+".";
  },
  "how-many-digits-a-character-sees": ([j,m]) => {
    const rows=[[1,2,4,5,7,8],[1,4,7],[1]][m];
    const yes=rows.filter(a=>a**j%9===1).length;
    return yes+" of "+rows.length+" in the kernel. "+(yes===rows.length?"Trivial here.":"Witness found.");
  },
  "certify-a-small-norm": ([d,k]) => {
    const top=Math.floor(Math.sqrt(4*d)/3);
    return "Cost "+(3*k)**2+", budget "+4*d+". "+(k>top?"Excluded.":"Still possible by this test.");
  },
  "six-classes-from-one": ([m,n]) => {
    const rows=Array.from({length:m},(_,j)=>n**(j+1)%m);
    return "Order with infinity "+(1+rows.indexOf(1))+", finite only "+(1+rows.findIndex(r=>r===1||r===m-1))+".";
  },
  "workshop-primes-in-two-moduli": ([p,q,m]) => {
    const same=(p-q)%m===0;
    return "With infinity "+(same?"same":"apart")+", finite only "+(same||(p+q)%m===0?"same":"apart")+".";
  },
  "compile-a-list-of-prime-powers": ([a,b,c]) => {
    const totals=[a,b,c].reduce((s,x,i)=>s.map((n,j)=>i%2===j?n+x:n),[0,0]);
    return "Final exponents "+totals.join(" and ")+". Support size "+totals.filter(Boolean).length+".";
  },
  "three-roots-make-a-quadratic": ([p]) => {
    const f=[0,1,3,6,3,6,2][p%7],g=f%2?1:2;
    return "Degree "+f+" upstairs, "+g+" below. "+(g===1?"Split below.":"Inert below.");
  },
  "workshop-who-lost-a-place": ([x,w]) => {
    const a=[3,15].includes(Math.abs(x))?-1:1,c=(x**3-1)%7===0?1:-1,d=x>0?1:-1;
    const out=({3:a,7:c,0:d,30:a*d,1:1})[w];
    return "Reported product "+out+". "+(out===1?"Pass.":"Failure.");
  },
  "separate-the-sign-at-three": ([n,a]) => {
    const ord=a===-1?2:(a===2?2:1)*3**Math.max(0,n-(a===10?1:0));
    return "Order "+ord+" at root order "+3*3**n+". "+([2,-1].includes(a)?"Swaps cube roots.":"Fixes cube roots.");
  },
  "collect-the-coefficients": ([b,m]) => "Folded weights "+[9%m,(5+b)%m,1].join(", ")+".",
  "check-three-cyclotomic-norms": ([t]) => {
    const r=x=>x-163*Math.floor(x/163);
    const n=r(1-t*t*t);
    return "Product "+n+", next difference "+n+", single cube "+r(1-3*t+3*t*t-t*t*t)+".";
  },
  "when-three-rows-are-enough": ([a,b]) => {
    for(let u=0;u<=2;u++)for(let l=0;l<=22;l++){
      const v=12-9*u-2*l;
      if(a===27*u+3*l+v&&b===81*u+4*l+v)return "Possible with μ = "+u+" and λ = "+l+".";
    }
    return "No law from layer two.";
  },
};

const checks = {
  ...reciprocityChecks,
  ...recoveryChecks,
  ...synthesisChecks,
  ...researchChecks,
  ...convolutionChecks,
  ...spectraChecks,
  ...geometryChecks,
  ...localGlobalChecks,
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
        if (id in reciprocityChecks || id in recoveryChecks || id in synthesisChecks || id in localGlobalChecks || id in geometryChecks || id in spectraChecks || id in convolutionChecks || id in researchChecks || id in proofChecks || id in correspondenceChecks) {
          assert.equal(await still.locator(".static-answer").innerText(), start, id);
          assert.equal(await live.locator(".static-answer").isVisible(), false, id);
        }
        const options = await live.locator(".lab select").evaluateAll(
          list => list.map(s => Array.from(s.options, o => o.value)));
        const inputs = options.reduce(
          (acc, choices) => acc.flatMap(values => choices.map(c => [...values, c])), [[]]);
        for (const values of inputs) {
          for (const [i, value] of values.entries()) {
            const chosen = await live.locator(".lab select").nth(i).selectOption({value});
            assert.deepEqual(chosen, [value], id + " input " + i);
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
