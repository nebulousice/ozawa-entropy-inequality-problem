#!/usr/bin/env python3
"""OZ2 item N9 (PROOF.md section 9, item N9 (a)-(g); reviews/R2-response.md "For the certifier"):
implementation A.

Library: python-flint (fmpq, fmpz.factor, fmpq_mat, fmpq_mat.charpoly + fmpq_poly.factor, arb at
256 bits). Self-contained: imports nothing from the other OZ2 scripts.

Method of A.
  * A map is given by weighted real Kraus operators, T(X) = sum_k w_k A_k X A_k^T with w_k > 0
    rational, so it is CP by construction. The Kraus form is checked against an independent formula
    of the map on every matrix unit. Tr-preservation: sum w A^T A = I_n; tau-preservation:
    sum w A^T A = (m/n) I_n; unitality (n = m only): sum w A A^T = I_m.
  * phi must be flat (phi^2 = mu phi, checked exactly), so phi^(1/2) = phi / sqrt(mu) and
    T(phi^(1/2))^2 = T(phi)^2 / mu exactly. Hilbert-Schmidt: Tr[T(phi)^2]/mu. Spectral norm:
    (largest eigenvalue of T(phi)^2)/mu, eigenvalues from the factored characteristic polynomial.
    An Arb enclosure of Tr[T(phi^(1/2))^2], built from Arb square roots of the diagonal of phi, must
    contain the exact rational (consistency check).
  * Spectra: characteristic polynomial over Q, factored by flint; every factor must be linear.
  * Entropies are Q-linear forms in {1, ln p : p prime} (key 0 = the constant 1). Conventions on M_k
    (omega = X / Tr X; s_k, theta_k of the reading):
      F    theta_k Tr eta(X)            N    theta_k Tr eta(s_k omega)
      B    Tr eta(omega)                Bp   Tr eta(omega) - ln k   (B')
      Bpp  (1/k) Tr eta(omega)  (B'')   Bppp Tr eta(k omega)        (B''')
  * Sign of D = 4G/ln b - LHS: ln b > 0 first; sign D = sign F, F = 4G - LHS ln b. F the zero form:
    holds-equal. Otherwise F is evaluated in Arb (256-bit balls) and decided only if the ball excludes 0.
  * RULE lines: the sign of D_b for every b > 1 from the b-free LHS and G.
  * FACT lines: the scalar facts named in PROOF.md section 9 item N9, decided by Arb.
No tolerance anywhere, no floating point. Every computed value and decision is compared with the claim
of PROOF.md section 9 item N9 (transcribed below); any difference prints MISMATCH and exit code 1.
"""
import sys
sys.stdout.reconfigure(newline="\n")
from flint import fmpq, fmpz, fmpq_mat, arb, ctx, __version__ as FLINT_VERSION

ctx.prec = 256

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
_run_header("python-flint %s, Arb precision %d bits" % (FLINT_VERSION, ctx.prec))
assert not (arb("0 +/- 1") > 0) and not (arb("0 +/- 1") < 0)  # Arb comparisons are certain-only

# ---------------------------------------------------------------- matrices
def zeros(r, c):
    return fmpq_mat(r, c)

def eye(n):
    M = zeros(n, n)
    for i in range(n):
        M[i, i] = 1
    return M

def unit(r, c, i, j):
    M = zeros(r, c)
    M[i, j] = 1
    return M

def diag(*xs):
    M = zeros(len(xs), len(xs))
    for i, x in enumerate(xs):
        M[i, i] = fmpq(x)
    return M

def tr(M):
    t = fmpq(0)
    for i in range(M.nrows()):
        t += M[i, i]
    return t

# ---------------------------------------------------------------- linear forms in {1, ln p}
def fadd(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = out.get(k, fmpq(0)) + v
    return {k: v for k, v in out.items() if v != 0}

def fscale(c, f):
    c = fmpq(c)
    return {k: c * v for k, v in f.items() if c * v != 0}

def ln_rat(q):
    q = fmpq(q)
    assert q > 0
    f = {}
    for p, e in fmpz(q.p).factor():
        f = fadd(f, {int(p): fmpq(int(e))})
    for p, e in fmpz(q.q).factor():
        f = fadd(f, {int(p): fmpq(-int(e))})
    return f

def fstr(f):
    if not f:
        return "0"
    return " + ".join(str(f[k]) if k == 0 else "%s*ln%d" % (f[k], k) for k in sorted(f))

def farb(f):
    v = arb(0)
    for k, c in f.items():
        v += arb(c) * (arb(1) if k == 0 else arb(k).log())
    return v

def fsign(f):
    if not f:
        return 0
    v = farb(f)
    if v > 0:
        return 1
    if v < 0:
        return -1
    raise RuntimeError("Arb ball does not exclude 0 for " + fstr(f))

def fratio(f, g):
    if not f:
        return fmpq(0)
    if set(f) != set(g):
        return None
    k0 = next(iter(g))
    r = f[k0] / g[k0]
    return r if all(f[k] == r * g[k] for k in g) else None

# ---------------------------------------------------------------- spectra and entropy
def spectrum(X):
    n = X.nrows()
    if n == 1:
        return [(X[0, 0], 1)]
    c, facs = X.charpoly().factor()
    roots, tot = [], 0
    for poly, mult in facs:
        assert poly.degree() == 1, "non-rational eigenvalue"
        cf = poly.coeffs()
        roots.append((-cf[0] / cf[1], int(mult)))
        tot += int(mult)
    assert tot == n
    return roots

def eta_trace(X):
    f = {}
    for lam, mult in spectrum(X):
        assert lam >= 0, "matrix not PSD"
        if lam != 0:
            f = fadd(f, fscale(-lam * mult, ln_rat(lam)))
    return f

# ---------------------------------------------------------------- channels (Kraus form)
class Kraus:
    def __init__(self, name, n, m, ops, defn):
        self.name, self.n, self.m, self.ops, self.defn = name, n, m, ops, defn
        for w, A in ops:
            assert w > 0 and A.nrows() == m and A.ncols() == n

    def __call__(self, X):
        Y = zeros(self.m, self.m)
        for w, A in self.ops:
            Y = Y + (A * X * A.transpose()) * w
        return Y

    def checks(self):
        n, m = self.n, self.m
        for i in range(n):
            for j in range(n):
                E = unit(n, n, i, j)
                assert self(E) == self.defn(E), "%s: Kraus form != definition at E_%d%d" % (self.name, i, j)
        S = zeros(n, n)
        for w, A in self.ops:
            S = S + (A.transpose() * A) * w
        tp = S == eye(n)
        taup = S == eye(n) * fmpq(m, n)
        if n == m:
            U = zeros(m, m)
            for w, A in self.ops:
                U = U + (A * A.transpose()) * w
            un = "true" if U == eye(m) else "false"
        else:
            un = "n.a."
        return tp, taup, un

def row(n, j):
    return unit(1, n, 0, j)

def col(m, i):
    return unit(m, 1, i, 0)

def scalar(x):
    M = zeros(1, 1)
    M[0, 0] = x
    return M

def proj(d, r):
    return diag(*([1] * r + [0] * (d - r)))

MAPS = {}
def addmap(K):
    MAPS[K.name] = K

addmap(Kraus("repl", 2, 2, [(fmpq(1), unit(2, 2, 0, 0)), (fmpq(1), unit(2, 2, 0, 1))],
             lambda X: unit(2, 2, 0, 0) * tr(X)))
addmap(Kraus("Tr", 2, 1, [(fmpq(1), row(2, 0)), (fmpq(1), row(2, 1))], lambda X: scalar(tr(X))))
addmap(Kraus("tau2", 2, 1, [(fmpq(1, 2), row(2, j)) for j in range(2)], lambda X: scalar(tr(X) / 2)))
addmap(Kraus("e0", 1, 2, [(fmpq(1), col(2, 0))], lambda X: unit(2, 2, 0, 0) * X[0, 0]))
for _m in (2, 10, 11, 17, 18):
    addmap(Kraus("unif%d" % _m, 1, _m, [(fmpq(1, _m), col(_m, j)) for j in range(_m)],
                 (lambda mm: (lambda X: eye(mm) * (X[0, 0] / mm)))(_m)))
for _n in (3, 4):
    addmap(Kraus("tau%d" % _n, _n, 1, [(fmpq(1, _n), row(_n, j)) for j in range(_n)],
                 (lambda nn: (lambda X: scalar(tr(X) / nn)))(_n)))
def _xI2_ops(n):
    ops = []
    for j in range(2):
        A = zeros(2 * n, n)
        for a in range(n):
            A[2 * a + j, a] = 1          # basis |a> (x) |j> of C^n (x) C^2 at index 2a+j
        ops.append((fmpq(1), A))
    return ops
def _xI2_def(n):
    def f(X):
        Y = zeros(2 * n, 2 * n)
        for a in range(n):
            for c in range(n):
                for j in range(2):
                    Y[2 * a + j, 2 * c + j] = X[a, c]
        return Y
    return f
for _n in (2, 4, 16):
    addmap(Kraus("xI2_%d" % _n, _n, 2 * _n, _xI2_ops(_n), _xI2_def(_n)))
addmap(Kraus("replP2", 3, 3, [(fmpq(1, 2), unit(3, 3, i, j)) for i in range(2) for j in range(3)],
             lambda X: proj(3, 2) * (tr(X) / 2)))
for _d in (11, 18):
    addmap(Kraus("dep%d" % _d, _d, _d, [(fmpq(1, _d), unit(_d, _d, i, j)) for i in range(_d) for j in range(_d)],
                 (lambda dd: (lambda X: eye(dd) * (tr(X) / dd)))(_d)))
addmap(Kraus("repl32", 3, 2, [(fmpq(1), unit(2, 3, 0, j)) for j in range(3)], lambda X: unit(2, 2, 0, 0) * tr(X)))

# ---------------------------------------------------------------- readings, conventions, values
READ = {"R1": ("Tr", "Tr", "Tr"), "R2": ("Tr", "Tr", "tau"), "R3": ("Tr", "tau", "Tr"),
        "R4": ("Tr", "tau", "tau"), "R5": ("tau", "Tr", "Tr"), "R6": ("tau", "Tr", "tau"),
        "R7": ("tau", "tau", "Tr"), "R8": ("tau", "tau", "tau")}
SPEC = {"S(Tr,Tr)": ("Tr", "op", "Tr"), "S(Tr,tau)": ("Tr", "op", "tau"),
        "S(tau,Tr)": ("tau", "op", "Tr"), "S(tau,tau)": ("tau", "op", "tau")}

def lnb(spec):
    if spec == "ln":
        return {0: fmpq(1)}
    if spec == "b=e^4":
        return {0: fmpq(4)}
    if spec == "log2":
        return ln_rat(2)
    q, r = spec[2:].split("^") if "^" in spec else (spec[2:], "1")
    return fscale(fmpq(int(r)), ln_rat(int(q)))

def H(X, k, dens, ent, conv):
    """Entropy (natural-log units) of X >= 0 in M_k under the convention."""
    th = fmpq(1) if ent == "Tr" else fmpq(1, k)
    sk = fmpq(1) if dens == "Tr" else fmpq(k)
    if conv == "F":
        return fscale(th, eta_trace(X))
    om = X * (1 / tr(X))
    if conv == "N":
        return fscale(th, eta_trace(om * sk))
    if conv == "B":
        return eta_trace(om)
    if conv == "Bp":
        return fadd(eta_trace(om), fscale(-1, ln_rat(k)))
    if conv == "Bpp":
        return fscale(fmpq(1, k), eta_trace(om))
    if conv == "Bppp":
        return eta_trace(om * k)
    raise ValueError(conv)

def values(T, phi, label, conv):
    n, m = T.n, T.m
    dens, norm, ent = READ[label] if label in READ else SPEC[label]
    s = fmpq(1) if dens == "Tr" else fmpq(n)
    assert phi.nrows() == n and tr(phi) == s, "phi is not a density of the reading"
    mu = tr(phi * phi) / tr(phi)
    assert phi * phi == phi * mu, "phi not flat"
    Tphi = T(phi)
    for i in range(n):
        for j in range(n):
            assert i == j or phi[i, j] == 0
    # Arb consistency check of Tr[T(phi^(1/2))^2] from Arb square roots
    Y = [[arb(0) for _ in range(m)] for _ in range(m)]
    for w, A in T.ops:
        for a in range(m):
            for c in range(m):
                acc = arb(0)
                for i in range(n):
                    if A[a, i] != 0 and A[c, i] != 0:
                        acc += arb(A[a, i]) * arb(phi[i, i]).sqrt() * arb(A[c, i])
                Y[a][c] += arb(w) * acc
    enc = sum((Y[a][c] * Y[c][a] for a in range(m) for c in range(m)), arb(0))
    hs = tr(Tphi * Tphi) / mu
    assert enc.contains(arb(hs)), "Arb enclosure misses Tr[T(phi^1/2)^2]"
    if norm == "op":
        sq = max(lam for lam, _ in spectrum(Tphi * Tphi)) / mu
        LHS = 1 - sq
    else:
        kappa = fmpq(1) if norm == "Tr" else fmpq(1, m)
        sq = hs
        LHS = 1 - kappa * sq
    G = fadd(H(Tphi, m, dens, ent, conv), fscale(-1, H(phi, n, dens, ent, conv)))
    return LHS, G, sq

def decide(LHS, G, L):
    assert fsign(L) == 1, "ln b must be > 0"
    F = fadd(fscale(4, G), fscale(-LHS, L))
    dec = {1: "holds-strict", 0: "holds-equal", -1: "fails"}[fsign(F)]
    r = fratio(G, L)
    if r is not None:
        D = str(4 * r - LHS)
    elif set(L) == {0}:
        D = fstr(fscale(1 / L[0], F))
    else:
        D = "(%s)/(%s)" % (fstr(F), fstr(L))
    return dec, D

def rule(LHS, G):
    head = "D_b = 4*(%s)/ln b - (%s); " % (fstr(G), LHS)
    gs = fsign(G)
    if LHS == 0:
        return head + {-1: "LHS=0, G<0: D_b<0 for every b>1", 1: "LHS=0, G>0: D_b>0 for every b>1",
                       0: "LHS=0, G=0: D_b=0 for every b>1"}[gs]
    Ls = fscale(4 / LHS, G)
    ss = fsign(Ls)
    bstar = ""
    if Ls and 0 not in Ls and all(v.q == 1 for v in Ls.values()):
        b = fmpq(1)
        for p, e in Ls.items():
            b *= fmpq(p) ** int(e.p)
        bstar = "; b*=exp(Lstar)=%s" % b
    if LHS > 0:
        if ss <= 0:
            return head + "LHS>0, Lstar=%s<=0: D_b<0 for every b>1" % fstr(Ls)
        return head + "LHS>0, Lstar=%s>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar%s" % (fstr(Ls), bstar)
    if ss <= 0:
        return head + "LHS<0, Lstar=%s<=0: D_b>0 for every b>1" % fstr(Ls)
    return head + "LHS<0, Lstar=%s>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar%s" % (fstr(Ls), bstar)

# ---------------------------------------------------------------- claims (PROOF.md section 9 item N9)
nmis = 0
def check(key, what, got, claim):
    global nmis
    if claim is not None and got != claim:
        nmis += 1
        print("MISMATCH %s %s: computed %s, claimed %s" % (key, what, got, claim))

def case(item, conv, label, base, mapname, phiname, phi, cl_lhs, cl_g, cl_d, cl_dec):
    T = MAPS[mapname]
    key = "%s:%s:%s-%s:%s@%s" % (item, conv, label, base, mapname, phiname)
    LHS, G, sq = values(T, phi, label, conv)
    dec, D = decide(LHS, G, lnb(base))
    print("VALUE %s LHS=%s G=%s D=%s" % (key, LHS, fstr(G), D))
    print("DECISION %s %s" % (key, dec))
    check(key, "LHS", str(LHS), cl_lhs)
    check(key, "G", fstr(G), cl_g)
    check(key, "D", D, cl_d)
    check(key, "decision", dec, cl_dec)
    return LHS, G

def caserule(item, conv, label, mapname, phiname, phi, claim_tail):
    T = MAPS[mapname]
    LHS, G, _ = values(T, phi, label, conv)
    r = rule(LHS, G)
    key = "%s:%s:%s:%s@%s" % (item, conv, label, mapname, phiname)
    print("RULE %s %s" % (key, r))
    check(key, "rule", r.split("; ", 1)[1], claim_tail)

LABELS = ["R%d" % j for j in range(1, 9)]
LHS_REPL = {"R1": "-1", "R2": "-1", "R3": "0", "R4": "0", "R5": "-3", "R6": "-3", "R7": "-1", "R8": "-1"}
def sI2(label):
    return diag(1, 1) * (fmpq(1, 2) if READ[label][0] == "Tr" else fmpq(1))
def sname(label):
    return "I2/2" if READ[label][0] == "Tr" else "I2"

FAIL, HS, HE = "fails", "holds-strict", "holds-equal"
print("oz2_n9.py (implementation A, python-flint %s, arb prec %d bits)" % (FLINT_VERSION, ctx.prec))

print("\n== Channel checks (Kraus form = definition on all matrix units; CP by construction)")
EXPECT = {"repl": (True, True, "false"), "Tr": (True, False, "n.a."), "tau2": (False, True, "n.a."),
          "e0": (True, False, "n.a."), "tau3": (False, True, "n.a."), "tau4": (False, True, "n.a."),
          "replP2": (True, True, "false"), "repl32": (True, False, "n.a."),
          "dep11": (True, True, "true"), "dep18": (True, True, "true")}
for _m in (2, 10, 11, 17, 18):
    EXPECT["unif%d" % _m] = (True, False, "n.a.")
for _n in (2, 4, 16):
    EXPECT["xI2_%d" % _n] = (False, True, "n.a.")
for name in sorted(MAPS):
    T = MAPS[name]
    tp, taup, un = T.checks()
    print("VALUE CH:%s n=%d m=%d CP=true TP=%s tauP=%s unital=%s" % (name, T.n, T.m, str(tp).lower(), str(taup).lower(), un))
    check("CH:" + name, "TP/tauP/unital", (tp, taup, un), EXPECT[name])

# ---- (a) convention N
print("\n== N9 (a): convention N")
G_N = {"R1": "-1*ln2", "R2": "-1/2*ln2", "R3": "-1*ln2", "R4": "-1/2*ln2", "R5": "-2*ln2", "R6": "-1*ln2",
       "R7": "-2*ln2", "R8": "-1*ln2"}
D_TA = {"R1": ("1 + -4*ln2", "-3"), "R2": ("1 + -2*ln2", "-1"), "R3": ("-4*ln2", "-4"), "R4": ("-2*ln2", "-2"),
        "R5": ("3 + -8*ln2", "-5"), "R6": ("3 + -4*ln2", "-1"), "R7": ("1 + -8*ln2", "-7"), "R8": ("1 + -4*ln2", "-3")}
for L in LABELS:
    for bi, base in enumerate(("ln", "log2")):
        dec = HS if (L, base) == ("R6", "ln") else FAIL
        case("N9a", "N", L, base, "repl", sname(L), sI2(L), LHS_REPL[L], G_N[L], D_TA[L][bi], dec)
one = diag(1)
case("N9a", "N", "R6", "ln", "e0", "1", one, "0", "-1*ln2", "-4*ln2", FAIL)
case("N9a", "N", "R5", "ln", "e0", "1", one, "0", "-2*ln2", "-8*ln2", FAIL)
case("N9a", "N", "R5", "log2", "e0", "1", one, "0", "-2*ln2", "-8", FAIL)
caserule("N9a", "N", "R5", "e0", "1", one, "LHS=0, G<0: D_b<0 for every b>1")
caserule("N9a", "N", "R6", "e0", "1", one, "LHS=0, G<0: D_b<0 for every b>1")
case("N9a", "N", "R8", "b=e^4", "e0", "1", one, "1/2", "-1*ln2", "-1/2 + -1*ln2", FAIL)
case("N9a", "N", "R1", "b=e^4", "tau2", "I2/2", diag(fmpq(1, 2), fmpq(1, 2)), "1/2", "-1*ln2", "-1/2 + -1*ln2", FAIL)
for L in ("R5", "R6", "R7", "R8"):
    for base in ("ln", "log2"):
        case("N9a", "N", L, base, "Tr", "I2", diag(1, 1), "-3", "0", "3", HS)

# ---- (b) variant B''
print("\n== N9 (b): variant B''")
D_BPP = {"R1": ("1 + -2*ln2", "-1"), "R2": ("1 + -2*ln2", "-1"), "R3": ("-2*ln2", "-2"), "R4": ("-2*ln2", "-2"),
         "R5": ("3 + -2*ln2", "1"), "R6": ("3 + -2*ln2", "1"), "R7": ("1 + -2*ln2", "-1"), "R8": ("1 + -2*ln2", "-1")}
for L in LABELS:
    for bi, base in enumerate(("ln", "log2")):
        dec = HS if L in ("R5", "R6") else FAIL
        case("N9b", "Bpp", L, base, "repl", sname(L), sI2(L), LHS_REPL[L], "-1/2*ln2", D_BPP[L][bi], dec)
for L in ("R5", "R6"):
    case("N9b", "Bpp", L, "ln", "tau2", "I2", diag(1, 1), "0", "-1/2*ln2", "-2*ln2", FAIL)
    case("N9b", "Bpp", L, "log2", "tau2", "I2", diag(1, 1), "0", "-1/2*ln2", "-2", FAIL)
    caserule("N9b", "Bpp", L, "tau2", "I2", diag(1, 1), "LHS=0, G<0: D_b<0 for every b>1")
    case("N9b", "Bpp", L, "ln", "unif11", "1", one, "10/11", "1/11*ln11", "-10/11 + 4/11*ln11", FAIL)
    case("N9b", "Bpp", L, "log2", "unif18", "1", one, "17/18", "1/18*ln2 + 1/9*ln3",
         "(-13/18*ln2 + 4/9*ln3)/(1*ln2)", FAIL)
    case("N9b", "Bpp", L, "ln", "unif10", "1", one, "9/10", "1/10*ln2 + 1/10*ln5", "-9/10 + 2/5*ln2 + 2/5*ln5", HS)
    case("N9b", "Bpp", L, "log2", "unif17", "1", one, "16/17", "1/17*ln17", "(-16/17*ln2 + 4/17*ln17)/(1*ln2)", HS)
caserule("N9b", "Bpp", "R5", "unif11", "1", one,
         "LHS>0, Lstar=2/5*ln11>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar")
caserule("N9b", "Bpp", "R5", "unif18", "1", one,
         "LHS>0, Lstar=4/17*ln2 + 8/17*ln3>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar")

# ---- (c) variant B'''
print("\n== N9 (c): variant B'''")
D_BPPP = {"R1": ("1 + -8*ln2", "-7"), "R2": ("1 + -8*ln2", "-7"), "R3": ("-8*ln2", "-8"), "R4": ("-8*ln2", "-8"),
          "R5": ("3 + -8*ln2", "-5"), "R6": ("3 + -8*ln2", "-5"), "R7": ("1 + -8*ln2", "-7"), "R8": ("1 + -8*ln2", "-7")}
for L in LABELS:
    for bi, base in enumerate(("ln", "log2")):
        case("N9c", "Bppp", L, base, "repl", sname(L), sI2(L), LHS_REPL[L], "-2*ln2", D_BPPP[L][bi], FAIL)

# ---- (d) R6, (S-tau), convention F: T_3, T_4
print("\n== N9 (d): R6, (S-tau), convention F")
P3 = diag(fmpq(3, 2), fmpq(3, 2), 0)
P4 = diag(fmpq(4, 3), fmpq(4, 3), fmpq(4, 3), 0)
case("N9d", "F", "R6", "b=2^8", "tau3", "3/2P2", P3, "1/3", "-1*ln2 + 1*ln3", "(-20/3*ln2 + 4*ln3)/(8*ln2)", FAIL)
case("N9d", "F", "R6", "b=2^7", "tau3", "3/2P2", P3, "1/3", "-1*ln2 + 1*ln3", "(-19/3*ln2 + 4*ln3)/(7*ln2)", HS)
case("N9d", "F", "R6", "b=e^4", "tau3", "3/2P2", P3, "1/3", "-1*ln2 + 1*ln3", "-1/3 + -1*ln2 + 1*ln3", HS)
caserule("N9d", "F", "R6", "tau3", "3/2P2", P3,
         "LHS>0, Lstar=-12*ln2 + 12*ln3>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar; b*=exp(Lstar)=531441/4096")
case("N9d", "F", "R6", "b=100", "tau4", "4/3P3", P4, "1/4", "2*ln2 + -1*ln3",
     "(15/2*ln2 + -4*ln3 + -1/2*ln5)/(2*ln2 + 2*ln5)", FAIL)
case("N9d", "F", "R6", "b=e^4", "tau4", "4/3P3", P4, "1/4", "2*ln2 + -1*ln3", "-1/4 + 2*ln2 + -1*ln3", HS)
caserule("N9d", "F", "R6", "tau4", "4/3P3", P4,
         "LHS>0, Lstar=32*ln2 + -16*ln3>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar; b*=exp(Lstar)=4294967296/43046721")

# ---- (e) R5, (S-tau), convention F: X -> X (x) I_2
print("\n== N9 (e): R5, (S-tau), convention F, X -> X (x) I2")
def nE00(n):
    return diag(*([n] + [0] * (n - 1)))
case("N9e", "F", "R5", "ln", "xI2_2", "2E00", nE00(2), "-3", "-2*ln2", "3 + -8*ln2", FAIL)
case("N9e", "F", "R5", "log2", "xI2_2", "2E00", nE00(2), "-3", "-2*ln2", "-5", FAIL)
case("N9e", "F", "R5", "b=2^4", "xI2_4", "4E00", nE00(4), "-7", "-8*ln2", "-1", FAIL)
case("N9e", "F", "R5", "b=2^8", "xI2_16", "16E00", nE00(16), "-31", "-64*ln2", "-1", FAIL)
caserule("N9e", "F", "R5", "xI2_2", "2E00", nE00(2), "LHS<0, Lstar=8/3*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar")
caserule("N9e", "F", "R5", "xI2_4", "4E00", nE00(4), "LHS<0, Lstar=32/7*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar")
caserule("N9e", "F", "R5", "xI2_16", "16E00", nE00(16), "LHS<0, Lstar=256/31*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar")
case("N9e", "F", "R6", "ln", "xI2_2", "2E00", nE00(2), "-3", "0", "3", HS)
case("N9e", "F", "R6", "log2", "xI2_2", "2E00", nE00(2), "-3", "0", "3", HS)

# ---- (f) spectral norm under B, B', B'', B''' (and N, supplementary)
print("\n== N9 (f): spectral norm, variants B, B', B'', B''' (N supplementary)")
I22, I2, I3 = diag(fmpq(1, 2), fmpq(1, 2)), diag(1, 1), diag(1, 1, 1)
for conv in ("B", "Bp"):
    for S in ("S(Tr,Tr)", "S(Tr,tau)"):
        case("N9f", conv, S, "ln", "repl", "I2/2", I22, "-1", "-1*ln2", "1 + -4*ln2", FAIL)
        case("N9f", conv, S, "log2", "repl", "I2/2", I22, "-1", "-1*ln2", "-3", FAIL)
    for S in ("S(tau,Tr)", "S(tau,tau)"):
        case("N9f", conv, S, "log2", "repl", "I2", I2, "-3", "-1*ln2", "-1", FAIL)
        case("N9f", conv, S, "ln", "repl", "I2", I2, "-3", "-1*ln2", "3 + -4*ln2", HS)
        case("N9f", conv, S, "ln", "replP2", "I3", I3, "-5/4", "1*ln2 + -1*ln3", "5/4 + 4*ln2 + -4*ln3", FAIL)
        case("N9f", conv, S, "log2", "replP2", "I3", I3, "-5/4", "1*ln2 + -1*ln3", "(21/4*ln2 + -4*ln3)/(1*ln2)", FAIL)
for S in SPEC:
    tau = SPEC[S][0] == "tau"
    case("N9f", "Bppp", S, "ln", "repl", "I2" if tau else "I2/2", I2 if tau else I22, "-3" if tau else "-1",
         "-2*ln2", "3 + -8*ln2" if tau else "1 + -8*ln2", FAIL)
    case("N9f", "Bppp", S, "log2", "repl", "I2" if tau else "I2/2", I2 if tau else I22, "-3" if tau else "-1",
         "-2*ln2", "-5" if tau else "-7", FAIL)
for S in ("S(Tr,Tr)", "S(Tr,tau)"):
    case("N9f", "Bpp", S, "ln", "repl", "I2/2", I22, "-1", "-1/2*ln2", "1 + -2*ln2", FAIL)
    case("N9f", "Bpp", S, "log2", "repl", "I2/2", I22, "-1", "-1/2*ln2", "-1", FAIL)
for S in ("S(tau,Tr)", "S(tau,tau)"):
    case("N9f", "Bpp", S, "ln", "dep11", "11E00", nE00(11), "10/11", "1/11*ln11", "-10/11 + 4/11*ln11", FAIL)
    case("N9f", "Bpp", S, "log2", "dep18", "18E00", nE00(18), "17/18", "1/18*ln2 + 1/9*ln3",
         "(-13/18*ln2 + 4/9*ln3)/(1*ln2)", FAIL)
    case("N9f", "Bpp", S, "ln", "replP2", "I3", I3, "-5/4", "1/3*ln2 + -1/3*ln3", "5/4 + 4/3*ln2 + -4/3*ln3", HS)
    case("N9f", "Bpp", S, "ln", "repl", "I2", I2, "-3", "-1/2*ln2", "3 + -2*ln2", HS)
    case("N9f", "Bpp", S, "log2", "repl", "I2", I2, "-3", "-1/2*ln2", "1", HS)
# convention N (supplementary; PROOF.md section 7.2: "A, N: the F values")
for S, G, Dl, D2 in (("S(Tr,Tr)", "-1*ln2", "1 + -4*ln2", "-3"), ("S(Tr,tau)", "-1/2*ln2", "1 + -2*ln2", "-1"),
                     ("S(tau,Tr)", "-2*ln2", "3 + -8*ln2", "-5")):
    tau = SPEC[S][0] == "tau"
    case("N9f", "N", S, "ln", "repl", "I2" if tau else "I2/2", I2 if tau else I22, "-3" if tau else "-1", G, Dl, FAIL)
    case("N9f", "N", S, "log2", "repl", "I2" if tau else "I2/2", I2 if tau else I22, "-3" if tau else "-1", G, D2, FAIL)
case("N9f", "N", "S(tau,tau)", "ln", "replP2", "I3", I3, "-5/4", "1*ln2 + -1*ln3", "5/4 + 4*ln2 + -4*ln3", FAIL)
case("N9f", "N", "S(tau,tau)", "log2", "replP2", "I3", I3, "-5/4", "1*ln2 + -1*ln3", "(21/4*ln2 + -4*ln3)/(1*ln2)", FAIL)

# ---- (g) finite witnesses of Proposition 7.3
print("\n== N9 (g): finite witnesses of Proposition 7.3")
for L in ("R5", "R6"):          # B, (tau, Tr)
    case("N9g", "B", L, "ln", "tau2", "I2", I2, "0", "-1*ln2", "-4*ln2", FAIL)
    case("N9g", "B", L, "log2", "tau2", "I2", I2, "0", "-1*ln2", "-4", FAIL)
    caserule("N9g", "B", L, "tau2", "I2", I2, "LHS=0, G<0: D_b<0 for every b>1")
    case("N9g", "B", L, "b=2^8", "unif2", "1", one, "1/2", "1*ln2", "0", HE)
    case("N9g", "B", L, "b=2^9", "unif2", "1", one, "1/2", "1*ln2", "-1/18", FAIL)
    caserule("N9g", "B", L, "unif2", "1", one,
             "LHS>0, Lstar=8*ln2>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar; b*=exp(Lstar)=256")
for L in ("R7", "R8"):          # B, (tau, tau)
    case("N9g", "B", L, "b=e^4", "e0", "1", one, "1/2", "0", "-1/2", FAIL)
    caserule("N9g", "B", L, "e0", "1", one, "LHS>0, Lstar=0<=0: D_b<0 for every b>1")
for L in ("R1", "R2"):          # B', (Tr, Tr)
    case("N9g", "Bp", L, "b=e^4", "e0", "1", one, "0", "-1*ln2", "-1*ln2", FAIL)
    caserule("N9g", "Bp", L, "e0", "1", one, "LHS=0, G<0: D_b<0 for every b>1")
    case("N9g", "Bp", L, "b=e^4", "tau2", "I2/2", I22, "1/2", "0", "-1/2", FAIL)
    caserule("N9g", "Bp", L, "tau2", "I2/2", I22, "LHS>0, Lstar=0<=0: D_b<0 for every b>1")
for L in ("R5", "R6"):          # B''', (tau, Tr)
    case("N9g", "Bppp", L, "ln", "e0", "1", one, "0", "-2*ln2", "-8*ln2", FAIL)
    case("N9g", "Bppp", L, "log2", "e0", "1", one, "0", "-2*ln2", "-8", FAIL)
    caserule("N9g", "Bppp", L, "e0", "1", one, "LHS=0, G<0: D_b<0 for every b>1")
# supplementary: the other finite witnesses named in the proof of Proposition 7.3
for L in ("R1", "R2"):          # B, (Tr, Tr), b = e^4, (S-tau)
    case("N9g", "B", L, "b=e^4", "tau2", "I2/2", I22, "1/2", "-1*ln2", "-1/2 + -1*ln2", FAIL)
for L in ("R7", "R8"):          # B, (tau, tau), (S-tau); B', (tau, tau), (S-Tr)
    case("N9g", "B", L, "b=e^4", "tau2", "I2", I2, "0", "-1*ln2", "-1*ln2", FAIL)
    case("N9g", "Bp", L, "b=e^4", "e0", "1", one, "1/2", "-1*ln2", "-1/2 + -1*ln2", FAIL)
for L in ("R5", "R6"):          # B', (tau, Tr), (S-Tr)
    caserule("N9g", "Bp", L, "e0", "1", one, "LHS=0, G<0: D_b<0 for every b>1")

# ---- optional: Remark 3.2 pair under B'' and B''' (reviews/R2-response.md item 9)
print("\n== optional: Remark 3.2 pair (T: M3 -> M2, phi = 3E00), R6-ln, B'' and B'''")
case("N9r", "Bpp", "R6", "ln", "repl32", "3E00", nE00(3), "-2", "0", "2", HS)
case("N9r", "Bppp", "R6", "ln", "repl32", "3E00", nE00(3), "-2", "-2*ln2 + 3*ln3", "2 + -8*ln2 + 12*ln3", HS)

# ---- scalar facts
print("\n== Scalar facts (Arb, 256 bits)")
def fact(text, ok):
    print("FACT %s %s   [Arb 256-bit ball]" % (text, "true" if ok else "FALSE"))
    check("FACT " + text, "truth", ok, True)
ln = lambda x: arb(x).log()
fact("ln11<5/2", ln(11) < arb(5) / 2)
fact("ln10>9/4", ln(10) > arb(9) / 4)
fact("18^4<2^17", 4 * ln(18) < 17 * ln(2))
fact("17^4>2^16", 4 * ln(17) > 16 * ln(2))
fact("(3/2)^3<2^2", 3 * ln(fmpq(3, 2)) < 2 * ln(2))
fact("(3/2)^12>2^7", 12 * ln(fmpq(3, 2)) > 7 * ln(2))
fact("4^16<100*3^16", 16 * ln(4) < ln(100) + 16 * ln(3))
fact("ln(3/2)>5/16", ln(fmpq(3, 2)) > arb(5) / 16)
fact("ln(3/2)>1/3", ln(fmpq(3, 2)) > arb(1) / 3)
fact("ln(4/3)>1/4", ln(fmpq(4, 3)) > arb(1) / 4)
fact("ln2>3/8", ln(2) > arb(3) / 8)
fact("ln2<3/2", ln(2) < arb(3) / 2)

print()
if nmis:
    print("%d MISMATCH line(s)" % nmis)
    print("FAIL")
    sys.exit(1)
print("all values and decisions equal the claims of PROOF.md section 9 item N9")
print("PASS")
