#!/usr/bin/env python3
"""OZ2 item N9 (PROOF.md section 9, item N9 (a)-(g); reviews/R2-response.md "For the certifier"):
implementation B (independent cross-check of oz2_n9.py).

Libraries: fractions.Fraction (stdlib) and sympy (sqrt of rationals, expand, eigenvals for
non-diagonal matrices, factorint for printing). No python-flint, no Arb, no mpmath, no floating point.
Self-contained: imports nothing from the other OZ2 scripts, in particular nothing from oz2_n9.py.

Method of B (different from A at every layer).
  * A map is given by the images T(E_ij) of the matrix units, written from its defining formula (no
    Kraus operators). T(X) = sum_ij X_ij T(E_ij). CP: the Choi matrix C = sum_ij E_ij (x) T(E_ij)
    (real symmetric here) is tested positive semidefinite by an exact sparse LDL^T elimination over Q
    (a zero pivot forces a zero row). Tr-preservation: Tr T(E_ij) = delta_ij; tau-preservation:
    Tr T(E_ij)/m = delta_ij/n; unitality (n = m): sum_i T(E_ii) = I_m.
  * phi must be diagonal; phi^(1/2) = diag(sympy.sqrt(phi_ii)) (checked: its square is phi).
    T(phi^(1/2)) is formed from the images with sympy entries. Hilbert-Schmidt: sum_ac Y_ac Y_ca,
    expanded by sympy, must be rational. Spectral norm: largest eigenvalue of Y^2 (diagonal: largest
    diagonal entry; otherwise sympy eigenvals), must be rational. No flatness assumption.
  * Spectra: diagonal matrices read off; otherwise sympy eigenvals (must be rational).
  * Entropies are kept as pairs (N, R) meaning (1/N) ln R, N > 0 integer, R > 0 rational:
    -lambda ln lambda = (1/q) ln((q/p)^p) for lambda = p/q. Printing converts to the prime form.
  * Sign of D = 4G/ln b - LHS, F = 4G - LHS ln b:
      ln b = c (b = e^c):    sign of (4/N) ln R - c LHS, with ln R enclosed by rational bounds from the
                             artanh series ln y = 2 sum z^(2j+1)/(2j+1), z = (y-1)/(y+1) in [0, 1/3],
                             remainder <= 2 z^(2K+1)/((2K+1)(1-z^2)), after R = 2^k y, y in [1, 2).
      ln b = r ln q:         sign of ln(R^a / q^e) with integers a, e: exact comparison of rationals.
  * FACT lines: exact integer/rational comparisons, with e enclosed by sum_{j<=K} 1/j! < e <
    sum_{j<=K} 1/j! + 1/(K! K).
No tolerance anywhere. Every computed value and decision is compared with the claim of PROOF.md
section 9 item N9 (transcribed independently below); any difference prints MISMATCH and exit code 1.
"""
import sys
sys.stdout.reconfigure(newline="\n")
from fractions import Fraction as Q
from math import factorial, gcd
import sympy as sp

def _run_header(libline):
    import datetime, hashlib, os, platform, subprocess
    here = os.path.dirname(os.path.abspath(__file__))
    me = os.path.basename(__file__)
    def git(*a):
        try:
            return subprocess.run(["git", "-C", here] + list(a), capture_output=True, text=True).stdout.strip()
        except OSError:
            return ""
    commit = git("rev-parse", "HEAD") or "unknown"
    dirty = git("status", "--porcelain", "--", ".")
    sha = hashlib.sha256(open(os.path.join(here, me), "rb").read()).hexdigest()
    print("command : python %s" % me)
    print("date    : %s" % datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    print("commit  : %s%s" % (commit, " (cert/ has uncommitted files)" if dirty else ""))
    print("script  : %s sha256 %s" % (me, sha))
    print("python  : %s" % sys.version.replace(chr(10), " "))
    print("library : %s" % libline)
    print("platform: %s" % platform.platform())
    print()
_run_header("sympy %s; fractions (stdlib)" % sp.__version__)

def lcm(a, b):
    return a * b // gcd(a, b)

# ---------------------------------------------------------------- sparse rational matrices
class Mat:
    """Sparse matrix {(r, c): Fraction} of shape (nr, nc)."""
    def __init__(self, nr, nc, ent=None):
        self.nr, self.nc = nr, nc
        self.e = {k: v for k, v in (ent or {}).items() if v != 0}
    def __add__(self, o):
        d = dict(self.e)
        for k, v in o.e.items():
            d[k] = d.get(k, Q(0)) + v
        return Mat(self.nr, self.nc, d)
    def scale(self, c):
        return Mat(self.nr, self.nc, {k: c * v for k, v in self.e.items()})
    def __eq__(self, o):
        return (self.nr, self.nc, self.e) == (o.nr, o.nc, o.e)
    def trace(self):
        return sum((v for (r, c), v in self.e.items() if r == c), Q(0))
    def is_diag(self):
        return all(r == c for (r, c) in self.e)
    def get(self, r, c):
        return self.e.get((r, c), Q(0))

def ident(n, c=Q(1)):
    return Mat(n, n, {(i, i): Q(c) for i in range(n)})

def dmat(xs):
    return Mat(len(xs), len(xs), {(i, i): Q(x) for i, x in enumerate(xs)})

# ---------------------------------------------------------------- maps by images of matrix units
class Images:
    def __init__(self, name, n, m, img):
        self.name, self.n, self.m, self.img = name, n, m, img
        self.cache = {(i, j): img(i, j) for i in range(n) for j in range(n)}
    def apply(self, X):
        Y = Mat(self.m, self.m)
        for (i, j), v in X.e.items():
            Y = Y + self.cache[(i, j)].scale(v)
        return Y

def psd_ldl(entries, size):
    """Exact PSD test of a real symmetric sparse matrix {(r, c): Fraction} by LDL^T elimination."""
    rows = {}
    for (r, c), v in entries.items():
        assert entries.get((c, r), Q(0)) == v, "Choi matrix not symmetric"
        rows.setdefault(r, {})[c] = v
    for k in range(size):
        rk = rows.get(k, {})
        d = rk.get(k, Q(0))
        if d < 0:
            return False
        if d == 0:
            if any(v != 0 for c, v in rk.items() if c > k):
                return False
            continue
        nz = [(c, v) for c, v in rk.items() if c > k and v != 0]
        for i, vi in nz:
            ri = rows.setdefault(i, {})
            for j, vj in nz:
                ri[j] = ri.get(j, Q(0)) - vi * vj / d
    return True

def channel_checks(T):
    n, m = T.n, T.m
    choi = {}
    for (i, j), M in T.cache.items():
        for (a, c), v in M.e.items():
            choi[(i * m + a, j * m + c)] = v
    cp = psd_ldl(choi, n * m)
    tp = all(T.cache[(i, j)].trace() == (1 if i == j else 0) for i in range(n) for j in range(n))
    taup = all(T.cache[(i, j)].trace() / m == (Q(1, n) if i == j else 0) for i in range(n) for j in range(n))
    if n == m:
        S = Mat(m, m)
        for i in range(n):
            S = S + T.cache[(i, i)]
        un = "true" if S == ident(m) else "false"
    else:
        un = "n.a."
    return cp, tp, taup, un

def E(m, a, c):
    return Mat(m, m, {(a, c): Q(1)})

def kron_I2(n, i, j):
    return Mat(2 * n, 2 * n, {(2 * i + t, 2 * j + t): Q(1) for t in range(2)})

MAPS = {}
def addmap(name, n, m, img):
    MAPS[name] = Images(name, n, m, img)

d_ = lambda i, j: 1 if i == j else 0
addmap("repl", 2, 2, lambda i, j: E(2, 0, 0).scale(Q(d_(i, j))))
addmap("Tr", 2, 1, lambda i, j: ident(1, d_(i, j)))
addmap("tau2", 2, 1, lambda i, j: ident(1, Q(d_(i, j), 2)))
addmap("e0", 1, 2, lambda i, j: E(2, 0, 0))
for mm in (2, 10, 11, 17, 18):
    addmap("unif%d" % mm, 1, mm, (lambda k: (lambda i, j: ident(k, Q(1, k))))(mm))
for nn in (3, 4):
    addmap("tau%d" % nn, nn, 1, (lambda k: (lambda i, j: ident(1, Q(d_(i, j), k))))(nn))
for nn in (2, 4, 16):
    addmap("xI2_%d" % nn, nn, 2 * nn, (lambda k: (lambda i, j: kron_I2(k, i, j)))(nn))
addmap("replP2", 3, 3, lambda i, j: dmat([Q(1, 2), Q(1, 2), 0]).scale(Q(d_(i, j))))
for dd in (11, 18):
    addmap("dep%d" % dd, dd, dd, (lambda k: (lambda i, j: ident(k, Q(d_(i, j), k))))(dd))
addmap("repl32", 3, 2, lambda i, j: E(2, 0, 0).scale(Q(d_(i, j))))

# ---------------------------------------------------------------- (1/N) ln R values
def lv_term(lam):
    """-lam ln lam as (N, R)."""
    lam = Q(lam)
    assert lam >= 0
    if lam == 0:
        return (1, Q(1))
    p, q = lam.numerator, lam.denominator
    return (q, Q(q, p) ** p)

def lv_add(x, y):
    N = lcm(x[0], y[0])
    return (N, x[1] ** (N // x[0]) * y[1] ** (N // y[0]))

def lv_scale(c, x):
    c = Q(c)
    if c == 0:
        return (1, Q(1))
    N, R = x[0] * c.denominator, x[1] ** abs(c.numerator)
    if c.numerator < 0:
        R = 1 / R
    return (N, R)

def lv_ln(q):
    return (1, Q(q))

def lv_form(x):
    """(1/N) ln R as a dict {p: Fraction} (prime form)."""
    N, R = x
    f = {}
    for p, e in sp.factorint(R.numerator).items():
        f[int(p)] = f.get(int(p), Q(0)) + Q(int(e), N)
    for p, e in sp.factorint(R.denominator).items():
        f[int(p)] = f.get(int(p), Q(0)) - Q(int(e), N)
    return {k: v for k, v in f.items() if v != 0}

def form_str(const, f):
    parts = [str(const)] if const != 0 else []
    parts += ["%s*ln%d" % (f[p], p) for p in sorted(f)]
    return " + ".join(parts) if parts else "0"

# ---------------------------------------------------------------- spectra, entropies
def eigs(X):
    if X.is_diag():
        return [X.get(i, i) for i in range(X.nr)]
    M = sp.Matrix(X.nr, X.nr, lambda r, c: sp.Rational(X.get(r, c).numerator, X.get(r, c).denominator))
    out = []
    for ev, mult in M.eigenvals().items():
        ev = sp.nsimplify(ev)
        assert ev.is_Rational, "non-rational eigenvalue"
        out += [Q(int(ev.p), int(ev.q))] * mult
    assert len(out) == X.nr
    return out

def tr_eta(lams, c=Q(1)):
    """Tr eta(c X) for X with eigenvalues lams, as (N, R)."""
    acc = (1, Q(1))
    for l in lams:
        assert l >= 0, "not PSD"
        acc = lv_add(acc, lv_term(c * l))
    return acc

def entropy(X, k, dens, ent, conv):
    lams = eigs(X)
    t = sum(lams, Q(0))
    th = Q(1) if ent == "Tr" else Q(1, k)
    sk = 1 if dens == "Tr" else k
    if conv == "F":
        return lv_scale(th, tr_eta(lams))
    if conv == "N":
        return lv_scale(th, tr_eta(lams, Q(sk) / t))
    if conv == "B":
        return tr_eta(lams, 1 / t)
    if conv == "Bp":
        return lv_add(tr_eta(lams, 1 / t), lv_scale(-1, lv_ln(k)))
    if conv == "Bpp":
        return lv_scale(Q(1, k), tr_eta(lams, 1 / t))
    if conv == "Bppp":
        return tr_eta(lams, Q(k) / t)
    raise ValueError(conv)

LABEL = {"R1": ("Tr", "Tr", "Tr"), "R2": ("Tr", "Tr", "tau"), "R3": ("Tr", "tau", "Tr"), "R4": ("Tr", "tau", "tau"),
         "R5": ("tau", "Tr", "Tr"), "R6": ("tau", "Tr", "tau"), "R7": ("tau", "tau", "Tr"), "R8": ("tau", "tau", "tau"),
         "S(Tr,Tr)": ("Tr", "op", "Tr"), "S(Tr,tau)": ("Tr", "op", "tau"),
         "S(tau,Tr)": ("tau", "op", "Tr"), "S(tau,tau)": ("tau", "op", "tau")}

def compute(T, phi, label, conv):
    n, m = T.n, T.m
    dens, norm, ent = LABEL[label]
    assert phi.nr == n and phi.is_diag()
    assert phi.trace() == (1 if dens == "Tr" else n), "phi not a density of the reading"
    rt = {}
    for i in range(n):
        v = phi.get(i, i)
        if v != 0:
            s = sp.sqrt(sp.Rational(v.numerator, v.denominator))
            assert sp.expand(s * s) == sp.Rational(v.numerator, v.denominator)
            rt[i] = s
    Y = {}
    for i, s in rt.items():
        for (a, c), v in T.cache[(i, i)].e.items():
            Y[(a, c)] = Y.get((a, c), 0) + s * sp.Rational(v.numerator, v.denominator)
    def rat(x):
        x = sp.nsimplify(sp.expand(x))
        assert x.is_Rational, "not rational: %s" % x
        return Q(int(x.p), int(x.q))
    if norm == "op":
        Y2 = {}
        for (a, b), u in Y.items():
            for (b2, c), w in Y.items():
                if b == b2:
                    Y2[(a, c)] = Y2.get((a, c), 0) + u * w
        Y2q = Mat(m, m, {k: rat(v) for k, v in Y2.items()})
        sq = max(eigs(Y2q)) if Y2q.e else Q(0)
        LHS = 1 - sq
    else:
        hs = rat(sum((u * Y.get((c, a), 0) for (a, c), u in Y.items()), sp.Integer(0)))
        LHS = 1 - (hs if norm == "Tr" else hs / m)
    Tphi = T.apply(phi)
    G = lv_add(entropy(Tphi, m, dens, ent, conv), lv_scale(-1, entropy(phi, n, dens, ent, conv)))
    return LHS, G

# ---------------------------------------------------------------- rigorous signs
def ln_bounds_unit(y, K):
    """Rational lo <= ln y <= hi for y in [1, 2]."""
    z = (y - 1) / (y + 1)
    s, zp = Q(0), z
    for j in range(K):
        s += zp / (2 * j + 1)
        zp *= z * z
    rem = 2 * zp / ((2 * K + 1) * (1 - z * z))
    return 2 * s, 2 * s + rem

def ln_bounds(R, K):
    R = Q(R)
    assert R > 0
    if R < 1:
        lo, hi = ln_bounds(1 / R, K)
        return -hi, -lo
    k = R.numerator.bit_length() - R.denominator.bit_length()
    while Q(2) ** k > R:
        k -= 1
    while Q(2) ** (k + 1) <= R:
        k += 1
    y = R / Q(2) ** k
    l2lo, l2hi = ln_bounds_unit(Q(2), K)
    ylo, yhi = ln_bounds_unit(y, K)
    return k * l2lo + ylo, k * l2hi + yhi

def sign_const(A, R, B):
    """sign of A ln R - B, A > 0 rational."""
    if R == 1:
        return (B < 0) - (B > 0)
    for K in (10, 20, 40, 80, 160):
        lo, hi = ln_bounds(R, K)
        if A * lo - B > 0:
            return 1
        if A * hi - B < 0:
            return -1
    raise RuntimeError("undecided")

def sign_log(a, R, e, q):
    """sign of a ln R - e ln q with integers a > 0, e: compare R^a with q^e exactly."""
    lhs, rhs = Q(R) ** a, Q(q) ** e
    return (lhs > rhs) - (lhs < rhs)

def base(spec):
    if spec == "ln":
        return ("c", Q(1))
    if spec == "b=e^4":
        return ("c", Q(4))
    if spec == "log2":
        return ("log", 2, Q(1))
    body = spec[2:]
    q, r = body.split("^") if "^" in body else (body, "1")
    return ("log", int(q), Q(int(r)))

def decide_x(LHS, G, spec):
    L = base(spec)
    N, R = G
    gf = lv_form(G)
    if L[0] == "c":
        c = L[1]
        assert c > 0
        sg = sign_const(Q(4, N), R, LHS * c)
        if not gf:
            D = str(-LHS)
        else:
            D = form_str(-LHS, {p: 4 * v / c for p, v in gf.items()})
    else:
        q, r = L[1], L[2]
        assert q > 1 and r > 0
        A, Bc = Q(4, N), LHS * r            # F = A ln R - Bc ln q
        M = lcm(A.denominator, Bc.denominator)
        sg = sign_log(int(A * M), R, int(Bc * M), q)
        lf = {p: r * v for p, v in lv_form(lv_ln(q)).items()}
        ratio = None
        if not gf:
            ratio = Q(0)
        elif set(gf) == set(lf):
            rs = {gf[p] / lf[p] for p in gf}
            if len(rs) == 1:
                ratio = rs.pop()
        if ratio is not None:
            D = str(4 * ratio - LHS)
        else:
            Ff = {p: 4 * gf.get(p, Q(0)) - LHS * lf.get(p, Q(0)) for p in set(gf) | set(lf)}
            Ff = {p: v for p, v in Ff.items() if v != 0}
            D = "(%s)/(%s)" % (form_str(0, Ff), form_str(0, lf))
    return {1: "holds-strict", 0: "holds-equal", -1: "fails"}[sg], D

def rule_x(LHS, G):
    N, R = G
    gf = lv_form(G)
    head = "D_b = 4*(%s)/ln b - (%s); " % (form_str(0, gf), LHS)
    gs = (R > 1) - (R < 1)
    if LHS == 0:
        return head + ("LHS=0, G<0: D_b<0 for every b>1" if gs < 0 else
                       "LHS=0, G>0: D_b>0 for every b>1" if gs > 0 else "LHS=0, G=0: D_b=0 for every b>1")
    Lf = {p: 4 * v / LHS for p, v in gf.items()}
    ls = gs if LHS > 0 else -gs
    tail = ""
    if Lf and all(v.denominator == 1 for v in Lf.values()):
        b = Q(1)
        for p, v in Lf.items():
            b *= Q(p) ** int(v)
        tail = "; b*=exp(Lstar)=%s" % b
    s = form_str(0, Lf)
    if LHS > 0:
        if ls <= 0:
            return head + "LHS>0, Lstar=%s<=0: D_b<0 for every b>1" % s
        return head + "LHS>0, Lstar=%s>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar%s" % (s, tail)
    if ls <= 0:
        return head + "LHS<0, Lstar=%s<=0: D_b>0 for every b>1" % s
    return head + "LHS<0, Lstar=%s>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar%s" % (s, tail)

# ---------------------------------------------------------------- claims and cases
bad = 0
def expect(key, what, got, want):
    global bad
    if want is not None and got != want:
        bad += 1
        print("MISMATCH %s %s: computed %s, claimed %s" % (key, what, got, want))

def run(item, conv, label, spec, mapname, phiname, phi, want):
    """want = (LHS, G, D, decision) as printed strings."""
    T = MAPS[mapname]
    key = "%s:%s:%s-%s:%s@%s" % (item, conv, label, spec, mapname, phiname)
    LHS, G = compute(T, phi, label, conv)
    dec, D = decide_x(LHS, G, spec)
    gs = form_str(0, lv_form(G))
    print("VALUE %s LHS=%s G=%s D=%s" % (key, LHS, gs, D))
    print("DECISION %s %s" % (key, dec))
    for what, got, w in zip(("LHS", "G", "D", "decision"), (str(LHS), gs, D, dec), want):
        expect(key, what, got, w)

def runrule(item, conv, label, mapname, phiname, phi, want_tail):
    LHS, G = compute(MAPS[mapname], phi, label, conv)
    r = rule_x(LHS, G)
    key = "%s:%s:%s:%s@%s" % (item, conv, label, mapname, phiname)
    print("RULE %s %s" % (key, r))
    expect(key, "rule", r.split("; ", 1)[1], want_tail)

fl, hs, he = "fails", "holds-strict", "holds-equal"
R18 = ["R%d" % j for j in range(1, 9)]
TRD = {"R1", "R2", "R3", "R4"}
lhs_repl = dict(zip(R18, ["-1", "-1", "0", "0", "-3", "-3", "-1", "-1"]))
def repl_phi(L):
    return ("I2/2", dmat([Q(1, 2), Q(1, 2)])) if L in TRD else ("I2", dmat([1, 1]))
ONE, I2H, I2, I3 = dmat([1]), dmat([Q(1, 2), Q(1, 2)]), dmat([1, 1]), dmat([1, 1, 1])
def nE(n):
    return dmat([n] + [0] * (n - 1))

print("oz2_n9_x.py (implementation B, sympy %s + fractions; no flint, no Arb, no floats)" % sp.__version__)

print("\n== Channel checks (images of matrix units; Choi matrix PSD by exact LDL^T)")
want_ch = {"repl": ("true", "true", "false"), "Tr": ("true", "false", "n.a."), "tau2": ("false", "true", "n.a."),
           "e0": ("true", "false", "n.a."), "tau3": ("false", "true", "n.a."), "tau4": ("false", "true", "n.a."),
           "replP2": ("true", "true", "false"), "repl32": ("true", "false", "n.a."),
           "dep11": ("true", "true", "true"), "dep18": ("true", "true", "true"),
           "unif2": ("true", "false", "n.a."), "unif10": ("true", "false", "n.a."), "unif11": ("true", "false", "n.a."),
           "unif17": ("true", "false", "n.a."), "unif18": ("true", "false", "n.a."),
           "xI2_2": ("false", "true", "n.a."), "xI2_4": ("false", "true", "n.a."), "xI2_16": ("false", "true", "n.a.")}
for name in sorted(MAPS):
    T = MAPS[name]
    cp, tp, taup, un = channel_checks(T)
    got = ("true" if tp else "false", "true" if taup else "false", un)
    print("VALUE CH:%s n=%d m=%d CP=%s TP=%s tauP=%s unital=%s" % (name, T.n, T.m, "true" if cp else "false", got[0], got[1], un))
    expect("CH:" + name, "CP", cp, True)
    expect("CH:" + name, "TP/tauP/unital", got, want_ch[name])

# (a) convention N
print("\n== N9 (a): convention N")
gN = dict(zip(R18, ["-1*ln2", "-1/2*ln2", "-1*ln2", "-1/2*ln2", "-2*ln2", "-1*ln2", "-2*ln2", "-1*ln2"]))
dln = dict(zip(R18, ["1 + -4*ln2", "1 + -2*ln2", "-4*ln2", "-2*ln2", "3 + -8*ln2", "3 + -4*ln2", "1 + -8*ln2", "1 + -4*ln2"]))
dl2 = dict(zip(R18, ["-3", "-1", "-4", "-2", "-5", "-1", "-7", "-3"]))
for L in R18:
    pn, ph = repl_phi(L)
    run("N9a", "N", L, "ln", "repl", pn, ph, (lhs_repl[L], gN[L], dln[L], hs if L == "R6" else fl))
    run("N9a", "N", L, "log2", "repl", pn, ph, (lhs_repl[L], gN[L], dl2[L], fl))
run("N9a", "N", "R6", "ln", "e0", "1", ONE, ("0", "-1*ln2", "-4*ln2", fl))
run("N9a", "N", "R5", "ln", "e0", "1", ONE, ("0", "-2*ln2", "-8*ln2", fl))
run("N9a", "N", "R5", "log2", "e0", "1", ONE, ("0", "-2*ln2", "-8", fl))
runrule("N9a", "N", "R5", "e0", "1", ONE, "LHS=0, G<0: D_b<0 for every b>1")
runrule("N9a", "N", "R6", "e0", "1", ONE, "LHS=0, G<0: D_b<0 for every b>1")
run("N9a", "N", "R8", "b=e^4", "e0", "1", ONE, ("1/2", "-1*ln2", "-1/2 + -1*ln2", fl))
run("N9a", "N", "R1", "b=e^4", "tau2", "I2/2", I2H, ("1/2", "-1*ln2", "-1/2 + -1*ln2", fl))
for L in ("R5", "R6", "R7", "R8"):
    for sp_ in ("ln", "log2"):
        run("N9a", "N", L, sp_, "Tr", "I2", I2, ("-3", "0", "3", hs))

# (b) variant B''
print("\n== N9 (b): variant B''")
dln = dict(zip(R18, ["1 + -2*ln2", "1 + -2*ln2", "-2*ln2", "-2*ln2", "3 + -2*ln2", "3 + -2*ln2", "1 + -2*ln2", "1 + -2*ln2"]))
dl2 = dict(zip(R18, ["-1", "-1", "-2", "-2", "1", "1", "-1", "-1"]))
for L in R18:
    pn, ph = repl_phi(L)
    dec = hs if L in ("R5", "R6") else fl
    run("N9b", "Bpp", L, "ln", "repl", pn, ph, (lhs_repl[L], "-1/2*ln2", dln[L], dec))
    run("N9b", "Bpp", L, "log2", "repl", pn, ph, (lhs_repl[L], "-1/2*ln2", dl2[L], dec))
for L in ("R5", "R6"):
    run("N9b", "Bpp", L, "ln", "tau2", "I2", I2, ("0", "-1/2*ln2", "-2*ln2", fl))
    run("N9b", "Bpp", L, "log2", "tau2", "I2", I2, ("0", "-1/2*ln2", "-2", fl))
    runrule("N9b", "Bpp", L, "tau2", "I2", I2, "LHS=0, G<0: D_b<0 for every b>1")
    run("N9b", "Bpp", L, "ln", "unif11", "1", ONE, ("10/11", "1/11*ln11", "-10/11 + 4/11*ln11", fl))
    run("N9b", "Bpp", L, "log2", "unif18", "1", ONE, ("17/18", "1/18*ln2 + 1/9*ln3", "(-13/18*ln2 + 4/9*ln3)/(1*ln2)", fl))
    run("N9b", "Bpp", L, "ln", "unif10", "1", ONE, ("9/10", "1/10*ln2 + 1/10*ln5", "-9/10 + 2/5*ln2 + 2/5*ln5", hs))
    run("N9b", "Bpp", L, "log2", "unif17", "1", ONE, ("16/17", "1/17*ln17", "(-16/17*ln2 + 4/17*ln17)/(1*ln2)", hs))
runrule("N9b", "Bpp", "R5", "unif11", "1", ONE, "LHS>0, Lstar=2/5*ln11>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar")
runrule("N9b", "Bpp", "R5", "unif18", "1", ONE,
        "LHS>0, Lstar=4/17*ln2 + 8/17*ln3>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar")

# (c) variant B'''
print("\n== N9 (c): variant B'''")
dln = dict(zip(R18, ["1 + -8*ln2", "1 + -8*ln2", "-8*ln2", "-8*ln2", "3 + -8*ln2", "3 + -8*ln2", "1 + -8*ln2", "1 + -8*ln2"]))
dl2 = dict(zip(R18, ["-7", "-7", "-8", "-8", "-5", "-5", "-7", "-7"]))
for L in R18:
    pn, ph = repl_phi(L)
    run("N9c", "Bppp", L, "ln", "repl", pn, ph, (lhs_repl[L], "-2*ln2", dln[L], fl))
    run("N9c", "Bppp", L, "log2", "repl", pn, ph, (lhs_repl[L], "-2*ln2", dl2[L], fl))

# (d) R6, (S-tau), F
print("\n== N9 (d): R6, (S-tau), convention F")
p3, p4 = dmat([Q(3, 2), Q(3, 2), 0]), dmat([Q(4, 3), Q(4, 3), Q(4, 3), 0])
run("N9d", "F", "R6", "b=2^8", "tau3", "3/2P2", p3, ("1/3", "-1*ln2 + 1*ln3", "(-20/3*ln2 + 4*ln3)/(8*ln2)", fl))
run("N9d", "F", "R6", "b=2^7", "tau3", "3/2P2", p3, ("1/3", "-1*ln2 + 1*ln3", "(-19/3*ln2 + 4*ln3)/(7*ln2)", hs))
run("N9d", "F", "R6", "b=e^4", "tau3", "3/2P2", p3, ("1/3", "-1*ln2 + 1*ln3", "-1/3 + -1*ln2 + 1*ln3", hs))
runrule("N9d", "F", "R6", "tau3", "3/2P2", p3,
        "LHS>0, Lstar=-12*ln2 + 12*ln3>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar; b*=exp(Lstar)=531441/4096")
run("N9d", "F", "R6", "b=100", "tau4", "4/3P3", p4, ("1/4", "2*ln2 + -1*ln3", "(15/2*ln2 + -4*ln3 + -1/2*ln5)/(2*ln2 + 2*ln5)", fl))
run("N9d", "F", "R6", "b=e^4", "tau4", "4/3P3", p4, ("1/4", "2*ln2 + -1*ln3", "-1/4 + 2*ln2 + -1*ln3", hs))
runrule("N9d", "F", "R6", "tau4", "4/3P3", p4,
        "LHS>0, Lstar=32*ln2 + -16*ln3>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar; b*=exp(Lstar)=4294967296/43046721")

# (e) R5, (S-tau), F
print("\n== N9 (e): R5, (S-tau), convention F, X -> X (x) I2")
run("N9e", "F", "R5", "ln", "xI2_2", "2E00", nE(2), ("-3", "-2*ln2", "3 + -8*ln2", fl))
run("N9e", "F", "R5", "log2", "xI2_2", "2E00", nE(2), ("-3", "-2*ln2", "-5", fl))
run("N9e", "F", "R5", "b=2^4", "xI2_4", "4E00", nE(4), ("-7", "-8*ln2", "-1", fl))
run("N9e", "F", "R5", "b=2^8", "xI2_16", "16E00", nE(16), ("-31", "-64*ln2", "-1", fl))
runrule("N9e", "F", "R5", "xI2_2", "2E00", nE(2), "LHS<0, Lstar=8/3*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar")
runrule("N9e", "F", "R5", "xI2_4", "4E00", nE(4), "LHS<0, Lstar=32/7*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar")
runrule("N9e", "F", "R5", "xI2_16", "16E00", nE(16), "LHS<0, Lstar=256/31*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar")
run("N9e", "F", "R6", "ln", "xI2_2", "2E00", nE(2), ("-3", "0", "3", hs))
run("N9e", "F", "R6", "log2", "xI2_2", "2E00", nE(2), ("-3", "0", "3", hs))

# (f) spectral norm
print("\n== N9 (f): spectral norm, variants B, B', B'', B''' (N supplementary)")
for cv in ("B", "Bp"):
    for S in ("S(Tr,Tr)", "S(Tr,tau)"):
        run("N9f", cv, S, "ln", "repl", "I2/2", I2H, ("-1", "-1*ln2", "1 + -4*ln2", fl))
        run("N9f", cv, S, "log2", "repl", "I2/2", I2H, ("-1", "-1*ln2", "-3", fl))
    for S in ("S(tau,Tr)", "S(tau,tau)"):
        run("N9f", cv, S, "log2", "repl", "I2", I2, ("-3", "-1*ln2", "-1", fl))
        run("N9f", cv, S, "ln", "repl", "I2", I2, ("-3", "-1*ln2", "3 + -4*ln2", hs))
        run("N9f", cv, S, "ln", "replP2", "I3", I3, ("-5/4", "1*ln2 + -1*ln3", "5/4 + 4*ln2 + -4*ln3", fl))
        run("N9f", cv, S, "log2", "replP2", "I3", I3, ("-5/4", "1*ln2 + -1*ln3", "(21/4*ln2 + -4*ln3)/(1*ln2)", fl))
for S in ("S(Tr,Tr)", "S(Tr,tau)", "S(tau,Tr)", "S(tau,tau)"):
    t = S.startswith("S(tau")
    pn, ph, lh = ("I2", I2, "-3") if t else ("I2/2", I2H, "-1")
    run("N9f", "Bppp", S, "ln", "repl", pn, ph, (lh, "-2*ln2", "3 + -8*ln2" if t else "1 + -8*ln2", fl))
    run("N9f", "Bppp", S, "log2", "repl", pn, ph, (lh, "-2*ln2", "-5" if t else "-7", fl))
for S in ("S(Tr,Tr)", "S(Tr,tau)"):
    run("N9f", "Bpp", S, "ln", "repl", "I2/2", I2H, ("-1", "-1/2*ln2", "1 + -2*ln2", fl))
    run("N9f", "Bpp", S, "log2", "repl", "I2/2", I2H, ("-1", "-1/2*ln2", "-1", fl))
for S in ("S(tau,Tr)", "S(tau,tau)"):
    run("N9f", "Bpp", S, "ln", "dep11", "11E00", nE(11), ("10/11", "1/11*ln11", "-10/11 + 4/11*ln11", fl))
    run("N9f", "Bpp", S, "log2", "dep18", "18E00", nE(18), ("17/18", "1/18*ln2 + 1/9*ln3", "(-13/18*ln2 + 4/9*ln3)/(1*ln2)", fl))
    run("N9f", "Bpp", S, "ln", "replP2", "I3", I3, ("-5/4", "1/3*ln2 + -1/3*ln3", "5/4 + 4/3*ln2 + -4/3*ln3", hs))
    run("N9f", "Bpp", S, "ln", "repl", "I2", I2, ("-3", "-1/2*ln2", "3 + -2*ln2", hs))
    run("N9f", "Bpp", S, "log2", "repl", "I2", I2, ("-3", "-1/2*ln2", "1", hs))
for S, g, a, b in (("S(Tr,Tr)", "-1*ln2", "1 + -4*ln2", "-3"), ("S(Tr,tau)", "-1/2*ln2", "1 + -2*ln2", "-1"),
                   ("S(tau,Tr)", "-2*ln2", "3 + -8*ln2", "-5")):
    t = S.startswith("S(tau")
    pn, ph, lh = ("I2", I2, "-3") if t else ("I2/2", I2H, "-1")
    run("N9f", "N", S, "ln", "repl", pn, ph, (lh, g, a, fl))
    run("N9f", "N", S, "log2", "repl", pn, ph, (lh, g, b, fl))
run("N9f", "N", "S(tau,tau)", "ln", "replP2", "I3", I3, ("-5/4", "1*ln2 + -1*ln3", "5/4 + 4*ln2 + -4*ln3", fl))
run("N9f", "N", "S(tau,tau)", "log2", "replP2", "I3", I3, ("-5/4", "1*ln2 + -1*ln3", "(21/4*ln2 + -4*ln3)/(1*ln2)", fl))

# (g) Proposition 7.3
print("\n== N9 (g): finite witnesses of Proposition 7.3")
for L in ("R5", "R6"):
    run("N9g", "B", L, "ln", "tau2", "I2", I2, ("0", "-1*ln2", "-4*ln2", fl))
    run("N9g", "B", L, "log2", "tau2", "I2", I2, ("0", "-1*ln2", "-4", fl))
    runrule("N9g", "B", L, "tau2", "I2", I2, "LHS=0, G<0: D_b<0 for every b>1")
    run("N9g", "B", L, "b=2^8", "unif2", "1", ONE, ("1/2", "1*ln2", "0", he))
    run("N9g", "B", L, "b=2^9", "unif2", "1", ONE, ("1/2", "1*ln2", "-1/18", fl))
    runrule("N9g", "B", L, "unif2", "1", ONE,
            "LHS>0, Lstar=8*ln2>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar; b*=exp(Lstar)=256")
for L in ("R7", "R8"):
    run("N9g", "B", L, "b=e^4", "e0", "1", ONE, ("1/2", "0", "-1/2", fl))
    runrule("N9g", "B", L, "e0", "1", ONE, "LHS>0, Lstar=0<=0: D_b<0 for every b>1")
for L in ("R1", "R2"):
    run("N9g", "Bp", L, "b=e^4", "e0", "1", ONE, ("0", "-1*ln2", "-1*ln2", fl))
    runrule("N9g", "Bp", L, "e0", "1", ONE, "LHS=0, G<0: D_b<0 for every b>1")
    run("N9g", "Bp", L, "b=e^4", "tau2", "I2/2", I2H, ("1/2", "0", "-1/2", fl))
    runrule("N9g", "Bp", L, "tau2", "I2/2", I2H, "LHS>0, Lstar=0<=0: D_b<0 for every b>1")
for L in ("R5", "R6"):
    run("N9g", "Bppp", L, "ln", "e0", "1", ONE, ("0", "-2*ln2", "-8*ln2", fl))
    run("N9g", "Bppp", L, "log2", "e0", "1", ONE, ("0", "-2*ln2", "-8", fl))
    runrule("N9g", "Bppp", L, "e0", "1", ONE, "LHS=0, G<0: D_b<0 for every b>1")
for L in ("R1", "R2"):
    run("N9g", "B", L, "b=e^4", "tau2", "I2/2", I2H, ("1/2", "-1*ln2", "-1/2 + -1*ln2", fl))
for L in ("R7", "R8"):
    run("N9g", "B", L, "b=e^4", "tau2", "I2", I2, ("0", "-1*ln2", "-1*ln2", fl))
    run("N9g", "Bp", L, "b=e^4", "e0", "1", ONE, ("1/2", "-1*ln2", "-1/2 + -1*ln2", fl))
for L in ("R5", "R6"):
    runrule("N9g", "Bp", L, "e0", "1", ONE, "LHS=0, G<0: D_b<0 for every b>1")

print("\n== optional: Remark 3.2 pair (T: M3 -> M2, phi = 3E00), R6-ln, B'' and B'''")
run("N9r", "Bpp", "R6", "ln", "repl32", "3E00", nE(3), ("-2", "0", "2", hs))
run("N9r", "Bppp", "R6", "ln", "repl32", "3E00", nE(3), ("-2", "-2*ln2 + 3*ln3", "2 + -8*ln2 + 12*ln3", hs))

# ---------------------------------------------------------------- scalar facts
print("\n== Scalar facts (exact integers / rationals; e enclosed by its series)")
K = 12
E_LO = sum((Q(1, factorial(j)) for j in range(K + 1)), Q(0))
E_HI = E_LO + Q(1, factorial(K) * K)
def fact(text, ok, how):
    print("FACT %s %s   [%s]" % (text, "true" if ok else "FALSE", how))
    expect("FACT " + text, "truth", ok, True)
fact("ln11<5/2", Q(11) ** 2 < E_LO ** 5, "11^2 < e_lo^5 < e^5")
fact("ln10>9/4", E_HI ** 9 < Q(10) ** 4, "e^9 < e_hi^9 < 10^4")
fact("18^4<2^17", 18 ** 4 < 2 ** 17, "integers")
fact("17^4>2^16", 17 ** 4 > 2 ** 16, "integers")
fact("(3/2)^3<2^2", Q(3, 2) ** 3 < 4, "rationals")
fact("(3/2)^12>2^7", Q(3, 2) ** 12 > 2 ** 7, "rationals")
fact("4^16<100*3^16", 4 ** 16 < 100 * 3 ** 16, "integers")
fact("ln(3/2)>5/16", E_HI ** 5 < Q(3, 2) ** 16, "e^5 < e_hi^5 < (3/2)^16")
fact("ln(3/2)>1/3", E_HI < Q(3, 2) ** 3, "e < e_hi < (3/2)^3")
fact("ln(4/3)>1/4", E_HI < Q(4, 3) ** 4, "e < e_hi < (4/3)^4")
fact("ln2>3/8", E_HI ** 3 < 2 ** 8, "e^3 < e_hi^3 < 2^8")
fact("ln2<3/2", Q(2) ** 2 < E_LO ** 3, "2^2 < e_lo^3 < e^3")

print()
if bad:
    print("%d MISMATCH line(s)" % bad)
    print("FAIL")
    sys.exit(1)
print("all values and decisions equal the claims of PROOF.md section 9 item N9")
print("PASS")
