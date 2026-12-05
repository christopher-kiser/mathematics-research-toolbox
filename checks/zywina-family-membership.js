// Run with: node checks/zywina-family-membership.js
// This checks the hypotheses and two point substitutions, not analytic rank.
function verifyZywinaExample() {
  const requireCheck = (ok, claim) => { if (!ok) throw new Error(claim); };
  function isPrime(x) {
    if (x < 2n) return false;
    for (let d = 2n; d * d <= x; d++) if (x % d === 0n) return false;
    return true;
  }
  const triple = (m, n) => [m, m + 16n * n ** 2n, m + 25n * n ** 2n];
  const admissible = (m, n) => m > 0n && n > 0n &&
    triple(m, n).every(p => isPrime(p) && p % 24n === 11n);

  const rejected = triple(11n, 6n);
  requireCheck(rejected.every(isPrime), "The old example really does pass primality");
  requireCheck(rejected[2] === 911n && rejected[2] % 24n === 23n,
    "911 is the original failing residue");
  requireCheck(!admissible(11n, 6n), "Reject the old input");

  const m = 659n, n = 12n;
  requireCheck(admissible(m, n), "The replacement must pass every family hypothesis");
  const [, p, q] = triple(m, n);
  requireCheck(p === 2963n && q === 4259n, "Replacement prime triple");
  const A = -5n * p, B = 4n * p * q;
  requireCheck(A === -14815n && B === 50477668n, "Curve coefficients");
  for (const [x, y] of [[p, 6n * n * p], [36n * n ** 2n, 12n * n * (m - 2n * n ** 2n)]]) {
    requireCheck(y * y === x * (x * x + A * x + B), "Point substitution");
  }
  return "PASS: rejects (11,6), accepts (659,12), and checks both point substitutions.";
}
if (typeof console !== "undefined") console.log(verifyZywinaExample());
