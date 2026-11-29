#!/usr/bin/env python3
"""OZ2 items N4-N8 (PROOF.md section 9; reviews/R1-response.md "For the certifier"): implementation B.

Library: sympy (exact Matrix, diagonalize, sqrt, eigenvals, charpoly, factorint) and
fractions.Fraction. No python-flint, no Arb, no floating point. Self-contained: imports nothing from
the other OZ2 scripts (in particular nothing from oz2_n48.py).

Method of B (different from A at every layer).
  * A map is given by the images T(E_ij) of the matrix units, written from its defining formula.
    T(X) = sum_ij X_ij T(E_ij). CP: the Choi matrix C = sum_ij E_ij (x) T(E_ij) is real symmetric,
    and it is PSD iff the coefficients of its characteristic polynomial alternate in sign (all roots
    are real; p(-x) has no positive root iff ...; see the note in CERT.md section 2b).
    Tr-preservation: Tr T(E_ij) = delta_ij; tau-preservation: Tr T(E_ij) = (m/n) delta_ij;
    unitality (n = m): sum_i T(E_ii) = I_m.
  * phi^(1/2) is computed by sympy as P diag(sqrt(lambda)) P^T from an orthonormal diagonalization;
    T(phi^(1/2)) is formed from the images, and Tr[T(phi^(1/2))^2] is simplified exactly and must be
    rational.
  * Spectra: sympy eigenvals (exact); every eigenvalue must be a nonnegative rational.
  * Entropies: dictionaries {0: const, p: coeff of ln p} with Fraction coefficients, from factorint.
  * Signs: a form c0 + sum c_p ln p is scaled to integers k0 + sum k_p ln p, and its sign is the sign of
    R e^k0 - 1, R = prod p^k_p rational. R is exact; e^k0 is enclosed by rational bounds from the
    exponential series, e_lo(K) = sum_{j<=K} 1/j! < e < e_lo(K) + 1/(K! K). If k0 = 0 the comparison
    of R with 1 is exact. No tolerance anywhere.
Every computed value and decision is compared with the claim of PROOF.md section 9 (N4-N8) and
Proposition 7.1; any difference prints a MISMATCH line and the script exits 1.
"""
import sys
sys.stdout.reconfigure(newline="\n")
from fractions import Fraction as Q
from math import factorial, gcd
import sympy as sp

def _run_header(libline):
    """Run header: command, UTC date, commit, script sha256, interpreter and library versions."""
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
_run_header("sympy %s (mpmath %s present but not used); fractions (stdlib)" % (sp.__version__, __import__("mpmath").__version__))

# ---------------------------------------------------------------- forms
def frac(x):
    x = sp.Rational(x)
    return Q(int(x.p), int(x.q))

def f_add(*fs):
    acc = {}
    for f in fs:
        for k in f:
            acc[k] = acc.get(k, Q(0)) + f[k]
    return {k: v for k, v in acc.items() if v != 0}

def f_mul(c, f):
    return {k: c * v for k, v in f.items() if c * v != 0}

def f_ln(x):
    x = frac(x)
    assert x > 0
    out = {}
    for p, e in sp.factorint(x.numerator).items():
        out = f_add(out, {int(p): Q(e)})
    for p, e in sp.factorint(x.denominator).items():
        out = f_add(out, {int(p): Q(-e)})
    return out

def f_str(f):
    if not f:
        return "0"
    return " + ".join(str(f[k]) if k == 0 else "%s*ln%d" % (f[k], k) for k in sorted(f))

def e_bounds(K):
    lo = sum((Q(1, factorial(j)) for j in range(K + 1)), Q(0))
    return lo, lo + Q(1, factorial(K) * K)

def f_sign(f):
    if not f:
        return 0, 0
    den = 1
    for v in f.values():
        den = den * v.denominator // gcd(den, v.denominator)
    k = {key: int(v * den) for key, v in f.items()}
    k0 = k.pop(0, 0)
    R = Q(1)
    for p, e in k.items():
        R *= Q(p) ** e
    if k0 == 0:
        assert R != 1
        return (1 if R > 1 else -1), 0
    K = 4
    while K <= 400:
        lo, hi = e_bounds(K)
        if k0 > 0:
            elo, ehi = lo ** k0, hi ** k0
        else:
            elo, ehi = 1 / hi ** (-k0), 1 / lo ** (-k0)
        if R * elo > 1:
            return 1, K
        if R * ehi < 1:
            return -1, K
        K *= 2
    raise RuntimeError("exp-series bounds did not separate for " + f_str(f))

def f_over(f, g):
    """r with f = r*g, or None."""
    if not f:
        return Q(0)
    if sorted(f) != sorted(g):
        return None
    ratios = {f[k] / g[k] for k in g}
    return ratios.pop() if len(ratios) == 1 else None

# ---------------------------------------------------------------- maps by images of matrix units
def E(n, i, j):
    M = sp.zeros(n, n)
    M[i, j] = 1
    return M

class ImageMap:
    def __init__(self, name, n, m, img):
        self.name, self.n, self.m = name, n, m
        self.img = {(i, j): sp.Matrix(img(i, j)) for i in range(n) for j in range(n)}

    def __call__(self, X):
        Y = sp.zeros(self.m, self.m)
        for (i, j), Tij in self.img.items():
            if X[i, j] != 0:
                Y += X[i, j] * Tij
        return Y

    def choi_psd(self):
        n, m = self.n, self.m
        C = sp.zeros(n * m, n * m)
        for (i, j), Tij in self.img.items():
            for a in range(m):
                for c in range(m):
                    C[i * m + a, j * m + c] += Tij[a, c]
        assert C == C.T
        coeffs = sp.Poly(C.charpoly(sp.Symbol("x")).as_expr(), sp.Symbol("x")).all_coeffs()
        N = len(coeffs) - 1          # coeffs[k] multiplies x^(N-k)
        return all((-1) ** k * c >= 0 for k, c in enumerate(coeffs))

    def flags(self):
        n, m = self.n, self.m
        trs = {ij: Tij.trace() for ij, Tij in self.img.items()}
        tp = all(trs[(i, j)] == (1 if i == j else 0) for (i, j) in trs)
        taup = all(trs[(i, j)] == (sp.Rational(m, n) if i == j else 0) for (i, j) in trs)
        if n == m:
            TI = sp.zeros(m, m)
            for i in range(n):
                TI += self.img[(i, i)]
            un = "true" if TI == sp.eye(m) else "false"
        else:
            TI, un = None, "n.a."
        return tp, taup, un, TI

def d(i, j):
    return 1 if i == j else 0

half = sp.Rational(1, 2)
MAPS = {
    "id_M2": ImageMap("id_M2", 2, 2, lambda i, j: E(2, i, j)),
    "id_M1": ImageMap("id_M1", 1, 1, lambda i, j: [[1]]),
    "repl": ImageMap("repl", 2, 2, lambda i, j: d(i, j) * E(2, 0, 0)),
    "Tr": ImageMap("Tr", 2, 1, lambda i, j: [[d(i, j)]]),
    "tau2": ImageMap("tau2", 2, 1, lambda i, j: [[half * d(i, j)]]),
    # X (x) Y -> tau_2(Y) X on M_4 = M_2 (x) M_2, index 2a+b: E_{(a,b),(c,e)} -> delta_be/2 E_ac
    "idxtau2": ImageMap("idxtau2", 4, 2, lambda i, j: half * d(i % 2, j % 2) * E(2, i // 2, j // 2)),
    "e0": ImageMap("e0", 1, 2, lambda i, j: E(2, 0, 0)),
    "half": ImageMap("half", 1, 2, lambda i, j: half * sp.eye(2)),
}
# Remark 3.2 map (optional spot check): T: M3 -> M2, E_ij -> delta_ij E00
MAPS["repl32"] = ImageMap("repl32", 3, 2, lambda i, j: d(i, j) * E(2, 0, 0))
for _n in (2, 3, 4, 5):
    MAPS["Tr_M%d" % _n] = ImageMap("Tr_M%d" % _n, _n, 1, lambda i, j: [[d(i, j)]])

# ---------------------------------------------------------------- readings, conventions, values
READ = {"R1": "TTT", "R2": "TTt", "R3": "TtT", "R4": "Ttt", "R5": "tTT", "R6": "tTt", "R7": "ttT", "R8": "ttt"}

def sqrtm(phi):
    if phi.shape == (1, 1):
        return sp.Matrix([[sp.sqrt(phi[0, 0])]])
    P, Dg = phi.diagonalize(normalize=True)
    S = sp.diag(*[sp.sqrt(Dg[i, i]) for i in range(Dg.shape[0])])
    R = sp.simplify(P * S * P.T)
    assert sp.simplify(R * R - phi) == sp.zeros(*phi.shape)
    return R

def S_eta(X):
    ev = X.eigenvals()
    assert sum(ev.values()) == X.shape[0]
    out = {}
    for lam, mult in ev.items():
        assert lam.is_Rational and lam >= 0, "eigenvalue not a nonnegative rational: %s" % lam
        if lam != 0:
            out = f_add(out, f_mul(-frac(lam) * mult, f_ln(lam)))
    return out

def lnb(spec):
    if spec == "e":
        return {0: Q(1)}
    if spec == "e^4":
        return {0: Q(4)}
    q, r = spec
    return f_mul(Q(r), f_ln(q))

def values(T, phi, lab, conv):
    n, m = T.n, T.m
    dens, norm, ent = READ[lab]
    s = 1 if dens == "T" else n
    assert phi.trace() == s
    kappa = sp.Integer(1) if norm == "T" else sp.Rational(1, m)
    Y = T(sqrtm(phi))
    sq = sp.nsimplify(sp.expand((Y.T * Y).trace()), rational=False)
    sq = sp.radsimp(sq)
    assert sq.is_Rational, "Tr[T(phi^1/2)^2] not rational: %s" % sq
    LHS = frac(1 - kappa * sq)
    Tphi = T(phi)
    if conv == "F":
        tm = Q(1) if ent == "T" else Q(1, m)
        tn = Q(1) if ent == "T" else Q(1, n)
        G = f_add(f_mul(tm, S_eta(Tphi)), f_mul(-tn, S_eta(phi)))
    else:
        G = f_add(S_eta(Tphi / Tphi.trace()), f_mul(Q(-1), S_eta(phi / phi.trace())))
        if conv == "Bp":
            G = f_add(G, f_mul(Q(-1), f_ln(m)), f_ln(n))
    return LHS, G, Tphi, sq

DEC = {1: "holds-strict", 0: "holds-equal", -1: "fails"}

def decide(LHS, G, L):
    sL, _ = f_sign(L)
    assert sL == 1
    F = f_add(f_mul(Q(4), G), f_mul(-LHS, L))
    sg, K = f_sign(F)
    r = f_over(G, L)
    if r is not None:
        D = str(4 * r - LHS)
    elif list(L) == [0]:
        D = f_str(f_mul(1 / L[0], F))
    else:
        D = "(%s)/(%s)" % (f_str(F), f_str(L))
    return DEC[sg], D, K

def rule(LHS, G):
    gs, _ = f_sign(G)
    if LHS == 0:
        return ("LHS=0: sign D_b = sign G = %+d for every b>1" % gs) if gs else "LHS=0, G=0: D_b=0 for every b>1"
    Ls = f_mul(4 / LHS, G)
    ss, _ = f_sign(Ls)
    if LHS > 0:
        if ss <= 0:
            return "LHS>0, Lstar=%s<=0: D_b<0 for every b>1" % f_str(Ls)
        return "LHS>0, Lstar=%s>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar" % f_str(Ls)
    if ss <= 0:
        return "LHS<0, Lstar=%s<=0: D_b>0 for every b>1" % f_str(Ls)
    return "LHS<0, Lstar=%s>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar" % f_str(Ls)

def mat_str(M):
    return "[" + ";".join(",".join(str(M[i, j]) for j in range(M.shape[1])) for i in range(M.shape[0])) + "]"

# ---------------------------------------------------------------- claims (PROOF.md section 9, Prop. 7.1)
mism = 0
def expect(key, what, got, claim):
    global mism
    if claim is not None and got != claim:
        mism += 1
        print("MISMATCH %s %s: computed %s, claimed %s" % (key, what, got, claim))

def run(key, T, phi, lab, conv, base, claim):
    LHS, G, Tphi, sq = values(MAPS[T], phi, lab, conv)
    dec, D, K = decide(LHS, G, lnb(base))
    print("VALUE %s LHS=%s G=%s D=%s" % (key, LHS, f_str(G), D))
    print("DECISION %s %s" % (key, dec))
    for what, got, c in zip(("LHS", "G", "D", "decision"), (str(LHS), f_str(G), D, dec), claim):
        expect(key, what, got, c)

def run_rule(key, T, phi, lab, claim):
    LHS, G, _, _ = values(MAPS[T], phi, lab, "F")
    r = rule(LHS, G)
    print("RULE %s closed form D_b = 4*(%s)/ln b - (%s); %s" % (key, f_str(G), LHS, r))
    expect(key, "rule", r, claim)

def dg(*xs):
    return sp.diag(*[sp.Rational(x) for x in xs])

print("oz2_n48_x.py (implementation B, sympy %s, fractions; exp-series rational bounds)" % sp.__version__)
print()
print("== Channel checks (images of matrix units; CP by the Choi matrix)")
CH = {"id_M2": (True, True, True, "true"), "id_M1": (True, True, True, "true"), "repl": (True, True, True, "false"),
      "Tr": (True, True, False, "n.a."), "tau2": (True, False, True, "n.a."), "idxtau2": (True, False, True, "n.a."),
      "e0": (True, True, False, "n.a."), "half": (True, True, False, "n.a."),
      "Tr_M2": (True, True, False, "n.a."), "Tr_M3": (True, True, False, "n.a."),
      "Tr_M4": (True, True, False, "n.a."), "Tr_M5": (True, True, False, "n.a."),
      "repl32": (True, True, False, "n.a.")}
for name, T in MAPS.items():
    cp = T.choi_psd()
    tp, taup, un, TI = T.flags()
    print("VALUE CH:%s n=%d m=%d CP=%s TP=%s tauP=%s unital=%s" % (name, T.n, T.m, str(cp).lower(), str(tp).lower(), str(taup).lower(), un))
    expect("CH:" + name, "flags", (cp, tp, taup, un), CH[name])

print()
print("== N8: unitality of the five Part 1 maps, T(I) = sum_i T(E_ii) from the images")
N8 = {"id_M2": ("true", "[1,0;0,1]"), "id_M1": ("true", "[1]"), "repl": ("false", "[2,0;0,0]"),
      "Tr": ("n.a.", "n.a."), "tau2": ("n.a.", "n.a.")}
for name in ("id_M2", "id_M1", "repl", "Tr", "tau2"):
    tp, taup, un, TI = MAPS[name].flags()
    s = mat_str(TI) if TI is not None else "n.a."
    print("VALUE N8:%s T(I)=%s" % (name, s))
    print("DECISION N8:%s unital=%s" % (name, un))
    expect("N8:" + name, "unital", un, N8[name][0])
    expect("N8:" + name, "T(I)", s, N8[name][1])

print()
print("== N4: repl on M2 at phi = s I2/2, conventions B and B', all 16 labels")
C_LHS = dict(zip(READ, ["-1", "-1", "0", "0", "-3", "-3", "-1", "-1"]))
C_D2 = dict(zip(READ, ["-3", "-3", "-4", "-4", "-1", "-1", "-3", "-3"]))
C_DE = dict(zip(READ, ["1 + -4*ln2", "1 + -4*ln2", "-4*ln2", "-4*ln2", "3 + -4*ln2", "3 + -4*ln2", "1 + -4*ln2", "1 + -4*ln2"]))
C_DD = dict(zip(READ, ["fails"] * 4 + ["holds-strict"] * 2 + ["fails"] * 2))
for conv in ("B", "Bp"):
    for lab in READ:
        s = 1 if READ[lab][0] == "T" else 2
        phi = dg(sp.Rational(s, 2), sp.Rational(s, 2))
        run("N4:%s:%s-ln:repl" % (conv, lab), "repl", phi, lab, conv, "e", (C_LHS[lab], "-1*ln2", C_DE[lab], C_DD[lab]))
        run("N4:%s:%s-log2:repl" % (conv, lab), "repl", phi, lab, conv, (2, 1), (C_LHS[lab], "-1*ln2", C_D2[lab], "fails"))

print()
print("== N5: convention B, tau-density, Tr-norm, natural log (labels R5-ln, R6-ln); and convention F, R6-ln")
for lab in ("R5", "R6"):
    run("N5i:B:%s-ln:tau2@I2" % lab, "tau2", dg(1, 1), lab, "B", "e", ("0", "-1*ln2", "-4*ln2", "fails"))
    run("N5ii:B:%s-ln:idxtau2@I4" % lab, "idxtau2", dg(1, 1, 1, 1), lab, "B", "e", ("-1", "-1*ln2", "1 + -4*ln2", "fails"))
Yh = MAPS["idxtau2"](sqrtm(dg(1, 1, 1, 1)))
print("VALUE N5ii:T(phi^(1/2))=%s" % mat_str(Yh))
expect("N5ii", "T(phi^1/2)", mat_str(Yh), "[1,0;0,1]")
run("N5i:F:R6-ln:tau2@I2", "tau2", dg(1, 1), "R6", "F", "e", ("0", "0", "0", "holds-equal"))
run("N5ii:F:R6-ln:idxtau2@I4", "idxtau2", dg(1, 1, 1, 1), "R6", "F", "e", ("-1", "0", "1", "holds-strict"))

print()
print("== N6: T: M1 -> M2, T(1) = E00, phi = 1")
for lab in ("R5", "R6"):
    run("N6:Bp:%s-ln:e0@1" % lab, "e0", dg(1), lab, "Bp", "e", ("0", "-1*ln2", "-4*ln2", "fails"))
run("N6:F:R6-ln:e0@1", "e0", dg(1), "R6", "F", "e", ("0", "0", "0", "holds-equal"))
for bn, b in (("ln", "e"), ("log2", (2, 1)), ("b=e^4", "e^4")):
    run("N6:F:R8-%s:e0@1" % bn, "e0", dg(1), "R8", "F", b, ("1/2", "0", "-1/2", "fails"))
run_rule("N6:F:R8:e0@1", "e0", dg(1), "R8", "LHS>0, Lstar=0<=0: D_b<0 for every b>1")

print()
print("== N7: convention F, general base b (Proposition 7.1)")
Ph = dg(half, half)
run("N7i:F:R1-b=e^4:tau2@I2/2", "tau2", Ph, "R1", "F", "e^4", ("1/2", "-1/2*ln2", "-1/2 + -1/2*ln2", "fails"))
run("N7i:F:R1-ln:tau2@I2/2", "tau2", Ph, "R1", "F", "e", ("1/2", "-1/2*ln2", "-1/2 + -2*ln2", "fails"))
run("N7i:F:R1-log2:tau2@I2/2", "tau2", Ph, "R1", "F", (2, 1), ("1/2", "-1/2*ln2", "-5/2", "fails"))
run_rule("N7i:F:R1:tau2@I2/2", "tau2", Ph, "R1", "LHS>0, Lstar=-4*ln2<=0: D_b<0 for every b>1")
C_N7ii = {2: ("-1", "-1*ln2", "1 + -4*ln2", "4*ln2"), 3: ("-2", "-2*ln3", "2 + -8*ln3", "4*ln3"),
          4: ("-3", "-6*ln2", "3 + -24*ln2", "8*ln2"), 5: ("-4", "-4*ln5", "4 + -16*ln5", "4*ln5")}
for n in (2, 3, 4, 5):
    phi = sp.zeros(n, n)
    phi[0, 0] = n
    cl, cg, cde, cls = C_N7ii[n]
    run("N7ii:F:R6-ln:Tr_M%d@%dE00" % (n, n), "Tr_M%d" % n, phi, "R6", "F", "e", (cl, cg, cde, "fails"))
    run("N7ii:F:R6-b=%d^4:Tr_M%d@%dE00" % (n, n, n), "Tr_M%d" % n, phi, "R6", "F", (n, 4), (cl, cg, "0", "holds-equal"))
    run_rule("N7ii:F:R6:Tr_M%d@%dE00" % (n, n), "Tr_M%d" % n, phi, "R6",
             "LHS<0, Lstar=%s>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar" % cls)
P2 = dg(2, 0)
for bn, b, cd, cdec in (("ln", "e", "-1/2 + 4*ln2", "holds-strict"), ("b=2^8", (2, 8), "0", "holds-equal"),
                        ("b=2^9", (2, 9), "-1/18", "fails")):
    run("N7iii:F:R6-%s:tau2@2E00" % bn, "tau2", P2, "R6", "F", b, ("1/2", "1*ln2", cd, cdec))
run_rule("N7iii:F:R6:tau2@2E00", "tau2", P2, "R6", "LHS>0, Lstar=8*ln2>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar")
for bn, b, cd, cdec in (("ln", "e", "-1/2 + 4*ln2", "holds-strict"), ("b=2^8", (2, 8), "0", "holds-equal"),
                        ("b=2^9", (2, 9), "-1/18", "fails")):
    run("N7iv:F:R5-%s:half@1" % bn, "half", dg(1), "R5", "F", b, ("1/2", "1*ln2", cd, cdec))
run_rule("N7iv:F:R5:half@1", "half", dg(1), "R5", "LHS>0, Lstar=8*ln2>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar")
for bn, b, cd, cdec in (("b=2^16", (2, 16), "0", "holds-equal"), ("b=2^17", (2, 17), "-1/34", "fails")):
    run("N7v:F:R5-%s:tau2@2E00" % bn, "tau2", P2, "R5", "F", b, ("1/2", "2*ln2", cd, cdec))
run_rule("N7v:F:R5:tau2@2E00", "tau2", P2, "R5", "LHS>0, Lstar=16*ln2>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar")
# Proposition 7.1 item 1
LT = "LHS<0, Lstar=%s>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar"
C_I1 = {"R1": LT % "4*ln2", "R2": LT % "2*ln2", "R3": "LHS=0: sign D_b = sign G = -1 for every b>1",
        "R4": "LHS=0: sign D_b = sign G = -1 for every b>1", "R5": LT % "8/3*ln2", "R6": LT % "4/3*ln2",
        "R7": LT % "8*ln2", "R8": LT % "4*ln2"}
for lab in READ:
    s = 1 if READ[lab][0] == "T" else 2
    run_rule("N7.1:F:%s:repl" % lab, "repl", dg(sp.Rational(s, 2), sp.Rational(s, 2)), lab, C_I1[lab])
for lab in ("R3", "R4"):
    run_rule("N7.1:F:%s:id_M2" % lab, "id_M2", Ph, lab, "LHS>0, Lstar=0<=0: D_b<0 for every b>1")
run_rule("N7.1:F:R6:Tr", "Tr", dg(1, 1), "R6", LT % "8/3*ln2")
SIDES = {"R6:repl": [((2, Q(5, 4)), "2^(5/4)", "-1/5", "fails"), ((2, Q(4, 3)), "2^(4/3)", "0", "holds-equal"),
                     ((2, Q(3, 2)), "2^(3/2)", "1/3", "holds-strict")],
         "R5:repl": [((2, Q(5, 2)), "2^(5/2)", "-1/5", "fails"), ((2, Q(8, 3)), "2^(8/3)", "0", "holds-equal"),
                     ((2, 3), "2^3", "1/3", "holds-strict")],
         "R6:Tr": [((2, Q(5, 2)), "2^(5/2)", "-1/5", "fails"), ((2, Q(8, 3)), "2^(8/3)", "0", "holds-equal"),
                   ((2, 3), "2^3", "1/3", "holds-strict")]}
for k, pts in SIDES.items():
    lab, T = k.split(":")
    G = "-1*ln2" if k == "R6:repl" else "-2*ln2"
    for b, bn, cd, cdec in pts:
        run("N7.1:F:%s-b=%s:%s@I2" % (lab, bn, T), T, dg(1, 1), lab, "F", b, ("-3", G, cd, cdec))

print()
print("== Optional spot check (R1-response): Remark 3.2 pair under B and B' (tau-density, Tr-norm, ln)")
for lab in ("R5", "R6"):
    run("OPT:B:%s-ln:repl32@3E00" % lab, "repl32", dg(3, 0, 0), lab, "B", "e", ("-2", "0", "2", "holds-strict"))
    run("OPT:Bp:%s-ln:repl32@3E00" % lab, "repl32", dg(3, 0, 0), lab, "Bp", "e",
        ("-2", "-1*ln2 + 1*ln3", "2 + -4*ln2 + 4*ln3", "holds-strict"))

print()
print("== Scalar facts (signs of forms in {1, ln p}, exp-series bounds)")
FACTS = [("F7a", {0: Q(-2, 3), 2: Q(1)}), ("F7b", f_add({0: Q(5, 6)}, f_mul(Q(-1), f_ln(sp.Rational(9, 4))))),
         ("F2a", {0: Q(-1, 2), 2: Q(1)}), ("F2b", {0: Q(3, 4), 2: Q(-1)}),
         ("ORD1", {2: Q(4, 3)}), ("ORD2", {0: Q(4), 2: Q(-8, 3)}), ("ORD3", {0: Q(-4), 2: Q(8)}), ("ORD4", {2: Q(8)})]
for tag, f in FACTS:
    sg, K = f_sign(f)
    how = ("exp series, K=%d terms" % K) if K else "no constant term: exact rational comparison"
    print("FACT %s form=%s sign=%+d   [%s]" % (tag, f_str(f), sg, how))
    expect("FACT " + tag, "sign", sg, 1)
print("NOTE (B only) rational steps of the hand proof of F7 in PROOF.md section 2.6, checked exactly:")
for txt, ok in (("65/24 + 1/100 = 6524/2400", Q(65, 24) + Q(1, 100) == Q(6524, 2400)),
                ("6524/2400 < 11/4", Q(6524, 2400) < Q(11, 4)),
                ("(11/4)^2 = 121/16 < 8", Q(11, 4) ** 2 == Q(121, 16) and Q(121, 16) < 8),
                ("(9/4)^6 = 531441/4096 < 130", Q(9, 4) ** 6 == Q(531441, 4096) and Q(531441, 4096) < 130),
                ("(8/3)^5 = 32768/243 > 134", Q(8, 3) ** 5 == Q(32768, 243) and Q(32768, 243) > 134),
                ("e_lo(4) = 65/24 > 8/3 (F1 lower bound)", e_bounds(4)[0] == Q(65, 24) and Q(65, 24) > Q(8, 3))):
    print("NOTE   %s: %s" % (txt, ok))
    expect("NOTE " + txt, "truth", ok, True)

print()
if mism:
    print("MISMATCHES: %d" % mism)
    print("FAIL")
    sys.exit(1)
print("all values and decisions equal the claims of PROOF.md section 9 (N4-N8) and Proposition 7.1")
print("PASS")
