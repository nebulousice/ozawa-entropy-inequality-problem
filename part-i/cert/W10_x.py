"""W10_x.py -- independent cross-check for the base-10 witnesses W10a, W10b, W10c of
ozawa-entropy-variation (PROOF.md section 8.4, Proposition 8.2, and section 11).

Pure Python: integers and fractions.Fraction only.  No python-flint, mpmath, numpy, sympy, gmpy2
(asserted at the end: those modules must be absent from sys.modules), no floats, and no call to
decimal (which the standard fractions module imports for its own use).  No code is shared
with W10.py or with OZ-1_x.py.

Two independent decisions per inequality, both strict, both required to agree:

 (1) EXACT, logarithm-free.  For every item, delta = sum_j c_j ln(lam_j) with rational c_j and
     rational eigenvalues lam_j > 0 (c_j = -lam for the eigenvalues lam of omega = (rho+sigma)/2,
     c_j = +lam/2 for those of rho and of sigma).  With kappa = L2 / (8 Tr(S A^2)) (L2 the
     squared left term) the statement  L2 - 8 (delta / ln 10) Tr(S A^2) > 0  is equivalent
     (Tr(S A^2) > 0, ln 10 > 0) to  delta < kappa ln 10.  Let N be the lcm of the denominators of
     all c_j and of kappa; then e_j = N c_j and K = N kappa are integers and, exp being strictly
     increasing,
         delta < kappa ln 10   <=>   prod_j lam_j^(e_j) < 10^K,
     an identity between integers after clearing denominators, decided exactly.  delta > 0 is
     decided the same way (prod_j lam_j^(e_j) > 1).
 (2) RATIONAL ENCLOSURES of the logarithms by a different series from those of W10.py (Arb) and
     OZ-1_x.py (atanh):  x = 2^k y with 1/2 <= y <= 1, and
         ln y = - sum_{n>=1} (1-y)^n / n,   0 <= tail after K terms <= (1-y)^(K+1) / ((K+1) y),
         ln 2 = sum_{n>=1} 1 / (n 2^n),     0 <= tail after K terms <= 1 / ((K+1) 2^K).
     Interval arithmetic on Fractions; the statement holds iff the lower end of the interval of
     L2 - 8 (delta/ln 10) Tr(S A^2) is > 0.  An interval containing 0 is FAIL.

Eigenvalues are obtained exactly from the characteristic polynomial x^2 - tr x + det (the
discriminant must be the square of a rational; perfect-square test by math.isqrt), not read off
the diagonal.  |rho - sigma| is obtained by Cayley-Hamilton: D = rho - sigma has tr D = 0, so
D^2 = (-det D) I (checked by multiplying out), and |D| = sqrt(D^2) = s I with s = sqrt(-det D)
rational (perfect-square test).  The matrices are typed in literally.

Run:  python W10_x.py     (exit 0 and final line "PASS" iff everything certifies)
"""
import datetime
import hashlib
import math
import os
import platform
import subprocess
import sys
from fractions import Fraction as Q

sys.stdout.reconfigure(newline="\n")
BAD = []


def report(label, ok):
    print(("  ok    " if ok else "  FAIL  ") + label)
    if not ok:
        BAD.append(label)


def run_header():
    me = os.path.abspath(__file__)
    folder = os.path.dirname(me)
    try:
        head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=folder, capture_output=True,
                              text=True).stdout.strip()
        st = subprocess.run(["git", "status", "--porcelain", "--", os.path.basename(me)],
                            cwd=folder, capture_output=True, text=True).stdout.strip()
    except Exception as exc:  # pragma: no cover
        head, st = "unavailable (%s)" % exc, ""
    with open(me, "rb") as fh:
        data = fh.read()
    lfdata = data.replace(b"\r\n", b"\n")
    gitblob = hashlib.sha1(b"blob " + str(len(lfdata)).encode() + b"\0" + lfdata).hexdigest()
    print("command : python %s" % " ".join([os.path.basename(me)] + sys.argv[1:]))
    print("cwd     : %s" % os.getcwd())
    print("date    : %s" % datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"))
    print("commit  : %s%s" % (head, ("  (script status: %s)" % st) if st else ""))
    print("script  : sha256 %s ; sha256 of LF form %s ; git blob of LF form %s"
          % (hashlib.sha256(data).hexdigest(), hashlib.sha256(lfdata).hexdigest(), gitblob))
    print("python  : %s (%s); libraries: standard library only (fractions, math.isqrt)"
          % (sys.version.split()[0], platform.platform()))
    print()


# ------------------------------------------------------------ rational intervals
class Iv:
    __slots__ = ("a", "b")

    def __init__(self, a, b=None):
        a = Q(a)
        b = a if b is None else Q(b)
        assert type(a) is Q and type(b) is Q and a <= b
        self.a, self.b = a, b

    @staticmethod
    def lift(v):
        return v if isinstance(v, Iv) else Iv(v)

    def __add__(self, o):
        o = Iv.lift(o)
        return Iv(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __sub__(self, o):
        o = Iv.lift(o)
        return Iv(self.a - o.b, self.b - o.a)

    def __rsub__(self, o):
        return Iv.lift(o) - self

    def __mul__(self, o):
        o = Iv.lift(o)
        c = (self.a * o.a, self.a * o.b, self.b * o.a, self.b * o.b)
        return Iv(min(c), max(c))

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = Iv.lift(o)
        assert o.a > 0 or o.b < 0
        return self * Iv(1 / o.b, 1 / o.a)

    def __rtruediv__(self, o):
        return Iv.lift(o) / self


def show(v, places=30):
    """exact decimal digits of a Fraction, truncated toward -infinity (display only)."""
    n = math.floor(v * 10 ** places)
    sign = "-" if n < 0 else ""
    n = abs(n)
    return "%s%d.%0*d" % (sign, n // 10 ** places, places, n % 10 ** places)


def show_iv(v, places=30):
    return "[%s, %s]" % (show(v.a, places), show(v.b, places))


# ------------------------------------------------------------ logarithm enclosures
TERMS = 400


def _ln2():
    s, p = Q(0), Q(1)
    for n in range(1, TERMS + 1):
        p /= 2
        s += p / n
    return Iv(s, s + Q(1, (TERMS + 1) * 2 ** TERMS))


LN2 = _ln2()


def ln_iv(x):
    x = Q(x)
    assert x > 0
    k = 0
    y = x
    while y > 1:
        y /= 2
        k += 1
    while y < Q(1, 2):
        y *= 2
        k -= 1
    w = 1 - y                      # 0 <= w <= 1/2
    s, p = Q(0), Q(1)
    for n in range(1, TERMS + 1):
        p *= w
        s += p / n
    tail = p * w / ((TERMS + 1) * y)
    return k * LN2 + Iv(-s - tail, -s)


# ------------------------------------------------------------ exact 2x2 algebra
def mm(X, Y):
    return [[sum(X[i][r] * Y[r][j] for r in range(2)) for j in range(2)] for i in range(2)]


def lin(a, X, b, Y):
    return [[a * X[i][j] + b * Y[i][j] for j in range(2)] for i in range(2)]


def trace(X):
    return X[0][0] + X[1][1]


def determinant(X):
    return X[0][0] * X[1][1] - X[0][1] * X[1][0]


def rat_sqrt(v):
    v = Q(v)
    assert v >= 0
    rn, rd = math.isqrt(v.numerator), math.isqrt(v.denominator)
    if rn * rn == v.numerator and rd * rd == v.denominator:
        return Q(rn, rd)
    return None


def eigenvalues(X):
    """exact eigenvalues (with multiplicity) of a symmetric 2x2 rational matrix."""
    assert X[0][1] == X[1][0]
    t, d = trace(X), determinant(X)
    r = rat_sqrt(t * t - 4 * d)
    assert r is not None, "eigenvalues not rational"
    lo, hi = (t - r) / 2, (t + r) / 2
    # Vieta check
    assert lo + hi == t and lo * hi == d
    return [hi, lo]


def is_psd(X):
    return X[0][1] == X[1][0] and min(eigenvalues(X)) >= 0


def lcm_den(values):
    m = 1
    for v in values:
        m = m * Q(v).denominator // math.gcd(m, Q(v).denominator)
    return m


# ------------------------------------------------------------ one item
def run_item(tag, rho, sigma, A, want_psd, left_terms, quoted_L2, quoted_T):
    print("%s: rho = %s, sigma = %s, A = %s" % (tag, fmt(rho), fmt(sigma), fmt(A)))
    report("%s: rho and sigma symmetric, trace 1, eigenvalues >= 0 (exact)" % tag,
           all(trace(M) == 1 and is_psd(M) for M in (rho, sigma)))
    report("%s: A symmetric (exact)" % tag, A[0][1] == A[1][0])
    if want_psd:
        report("%s: A >= 0, eigenvalues %s (exact)" % (tag, ", ".join(str(v) for v in eigenvalues(A))), is_psd(A))
    D = lin(1, rho, -1, sigma)
    S = lin(1, rho, 1, sigma)
    W = lin(Q(1, 2), rho, Q(1, 2), sigma)
    T = trace(mm(S, mm(A, A)))
    report("%s: Tr(S A^2) = %s, equal to the value %s quoted in PROOF.md section 11 (exact)"
           % (tag, T, quoted_T), T == quoted_T and T > 0)
    D2 = mm(D, D)
    nd = -determinant(D)
    report("%s: tr D = 0 and D^2 = (-det D) I = %s I (Cayley-Hamilton, multiplied out; exact)" % (tag, nd),
           trace(D) == 0 and D2 == [[nd, 0], [0, nd]])
    s = rat_sqrt(nd)
    report("%s: |D| = s I with s = sqrt(-det D) = %s rational (exact)" % (tag, s), s is not None and s >= 0)
    absD = [[s, Q(0)], [Q(0), s]]
    report("%s: |D| >= 0 and |D|^2 = D^2 (exact)" % tag, mm(absD, absD) == D2 and s >= 0)
    lefts = {"Tr((rho-sigma)A)": trace(mm(D, A)), "Tr(|rho-sigma|A)": trace(mm(absD, A))}
    # delta = sum c_j ln lam_j
    terms = []
    for coeff, M in ((Q(-1), W), (Q(1, 2), rho), (Q(1, 2), sigma)):
        for lam in eigenvalues(M):
            assert lam > 0, "zero eigenvalue would need 0 ln 0; none expected here"
            terms.append((coeff * lam, lam))
    print("  eigenvalues (exact): omega %s, rho %s, sigma %s"
          % tuple(", ".join(str(v) for v in eigenvalues(M)) for M in (W, rho, sigma)))
    delta_iv = Iv(0)
    for c, lam in terms:
        delta_iv = delta_iv + c * ln_iv(lam)
    ln10 = ln_iv(10)
    print("  delta    in %s" % show_iv(delta_iv))
    print("  delta_10 in %s" % show_iv(delta_iv / ln10))
    report("%s: enclosure of delta has width < 10^-100" % tag, delta_iv.b - delta_iv.a < Q(1, 10 ** 100))
    # exact delta > 0:  prod lam^(N c) > 1
    Nd = lcm_den([c for c, _ in terms])
    num, den = 1, 1
    for c, lam in terms:
        e = c * Nd
        assert e.denominator == 1
        e = e.numerator
        if e >= 0:
            num *= lam.numerator ** e
            den *= lam.denominator ** e
        else:
            num *= lam.denominator ** (-e)
            den *= lam.numerator ** (-e)
    report("%s: delta > 0 exactly: prod lam_j^(%d c_j) > 1 (integers of %d and %d bits)"
           % (tag, Nd, num.bit_length(), den.bit_length()), num > den)
    report("%s: delta > 0 by the enclosure (lower end > 0)" % tag, delta_iv.a > 0)
    for name in left_terms:
        L = lefts[name]
        L2 = L * L
        report("%s: %s = %s, %s^2 = %s, equal to the value %s quoted in PROOF.md section 11 (exact)"
               % (tag, name, L, name, L2, quoted_L2), L2 == quoted_L2)
        kappa = L2 / (8 * T)
        N = lcm_den([c for c, _ in terms] + [kappa])
        K = kappa * N
        assert K.denominator == 1
        K = K.numerator
        num, den = 1, 1
        for c, lam in terms:
            e = c * N
            assert e.denominator == 1
            e = e.numerator
            if e >= 0:
                num *= lam.numerator ** e
                den *= lam.denominator ** e
            else:
                num *= lam.denominator ** (-e)
                den *= lam.numerator ** (-e)
        exact_ok = num < 10 ** K * den
        report("%s [%s]: EXACT: kappa = L2/(8 Tr(S A^2)) = %s, N = %d: prod lam_j^(N c_j) < 10^%d "
               "(integers of %d and %d bits), so delta < kappa ln 10, so %s^2 - 8 delta_10 Tr(S A^2) > 0"
               % (tag, name, kappa, N, K, num.bit_length(), (10 ** K * den).bit_length(), name), exact_ok)
        Qiv = L2 - 8 * (delta_iv / ln10) * T
        quo = L2 / ((delta_iv / ln10) * T)
        print("  %s^2 - 8 delta_10 Tr(S A^2) in %s" % (name, show_iv(Qiv)))
        print("  quotient %s^2 / (delta_10 Tr(S A^2)) in %s" % (name, show_iv(quo)))
        report("%s [%s]: ENCLOSURE: lower end of %s^2 - 8 delta_10 Tr(S A^2) > 0" % (tag, name, name), Qiv.a > 0)
        report("%s [%s]: the two decisions agree" % (tag, name), exact_ok == (Qiv.a > 0))
        report("%s [%s]: quotient > 8 (lower end of the enclosure)" % (tag, name), quo.a > 8)
    print()
    return delta_iv


def fmt(M):
    return "[[%s, %s], [%s, %s]]" % (M[0][0], M[0][1], M[1][0], M[1][1])


def dg(a, b):
    return [[Q(a), Q(0)], [Q(0), Q(b)]]


def main():
    run_header()
    ln10 = ln_iv(10)
    print("ln 10 in %s" % show_iv(ln10))
    report("enclosure of ln 10 has width < 10^-100", ln10.b - ln10.a < Q(1, 10 ** 100))
    report("ln 10 > 21/10 (lower end of the enclosure)", ln10.a > Q(21, 10))
    report("hand arithmetic of section 8.4: (396/100)(21/10) = 8316/1000 > 8 and "
           "(396/102)(21/10) = 8316/1020 > 8 (exact)",
           Q(396, 100) * Q(21, 10) == Q(8316, 1000) > 8 and Q(396, 102) * Q(21, 10) == Q(8316, 1020) > 8)
    print()
    rho_ab = [[Q(11, 20), Q(0)], [Q(0), Q(9, 20)]]
    sig_ab = [[Q(9, 20), Q(0)], [Q(0), Q(11, 20)]]
    I2 = [[Q(1), Q(0)], [Q(0), Q(1)]]
    A_b = [[Q(1, 10), Q(0)], [Q(0), Q(-1, 10)]]
    rho_c = [[Q(11, 1000), Q(0)], [Q(0), Q(989, 1000)]]
    sig_c = [[Q(9, 1000), Q(0)], [Q(0), Q(991, 1000)]]
    A_c = [[Q(1), Q(0)], [Q(0), Q(0)]]
    da = run_item("W10a", rho_ab, sig_ab, I2, True, ["Tr(|rho-sigma|A)"], Q(1, 25), Q(2))
    run_item("W10b", rho_ab, sig_ab, A_b, False, ["Tr((rho-sigma)A)"], Q(1, 2500), Q(1, 50))
    dc = run_item("W10c", rho_c, sig_c, A_c, True, ["Tr((rho-sigma)A)", "Tr(|rho-sigma|A)"],
                  Q(1, 250000), Q(1, 50))
    # the hand chain of PROOF.md section 8.4 (proof of Proposition 8.2): delta = phi(t)/2 with
    # t^2 <= phi(t) <= t^2/(1-t^2) for W10a/b; delta <= (alpha s^2/2)(1+2 alpha)/(1-s^2) for W10c
    t = Q(1, 10)
    report("W10a/b: t^2/2 < delta < t^2/(2(1-t^2)) (enclosure; hand bounds of section 8.4)",
           da.a > t * t / 2 and da.b < t * t / (2 * (1 - t * t)))
    s, al = Q(1, 10), Q(1, 100)
    report("W10c: 0 < delta <= (alpha s^2/2)(1+2 alpha)/(1-s^2) (enclosure; hand bound of section 8.4)",
           dc.a > 0 and dc.b <= al * s * s / 2 * (1 + 2 * al) / (1 - s * s))
    print()
    banned = [m for m in ("flint", "mpmath", "numpy", "sympy", "gmpy2") if m in sys.modules]
    report("no flint / mpmath / numpy / sympy / gmpy2 module loaded (decimal is imported by the standard "
           "fractions module itself and is never called here)", not banned)
    print()
    if BAD:
        print("FAIL: %d check(s) failed: %s" % (len(BAD), "; ".join(BAD)))
        sys.exit(1)
    print("PASS: W10 cross-check (pure Fraction; exact power comparison and series enclosures agree).")
    print("      In base 10, W10a, W10b, W10c (both left terms) are strictly positive.")


if __name__ == "__main__":
    main()
