#!/usr/bin/env python3
"""OZ2 items N4-N8 (PROOF.md section 9; reviews/R1-response.md "For the certifier"): implementation A.

Library: python-flint (fmpq, fmpq_mat, fmpq_poly.factor, fmpz.factor, arb at 256 bits).
Self-contained: imports nothing from the other OZ2 scripts.

Method of A.
  * A map is given by weighted Kraus operators, T(X) = sum_k w_k A_k X A_k^T (w_k > 0 rational,
    A_k rational), so it is CP by construction. The Kraus form is checked against the defining formula
    of the map on every matrix unit. Tr-preservation: sum w A^T A = I_n; tau-preservation:
    sum w A^T A = (m/n) I_n; unitality (n = m): sum w A A^T = I_m.
  * phi must be flat (phi^2 = mu phi, checked exactly), so phi^(1/2) = phi / sqrt(mu) and
    Tr[T(phi^(1/2))^2] = Tr[T(phi)^2] / mu exactly. An Arb enclosure of Tr[T(phi^(1/2))^2] built from
    Arb square roots of the diagonal of phi must contain that rational (consistency check).
  * Spectra: characteristic polynomial over Q, factored by flint; every factor must be linear.
  * Entropies are Q-linear forms in {1, ln p : p prime} (key 0 = the constant 1).
  * ln b is such a form too (b = e^k, or b = q^r with q integer, r rational).
  * Sign of D = 4G/ln b - LHS: ln b > 0 is decided first; then sign D = sign F with
    F = 4G - LHS*ln b. If F is the zero form, D = 0 exactly (holds-equal). Otherwise F is evaluated in
    Arb (256-bit balls for ln p) and decided only if the ball excludes 0. No tolerance anywhere.
Every computed value and decision is compared with the claim of PROOF.md section 9 (N4-N8) and
Proposition 7.1; any difference prints a MISMATCH line and the script exits 1.
"""
import sys
sys.stdout.reconfigure(newline="\n")
from flint import fmpq, fmpz, fmpq_mat, arb, ctx, __version__ as FLINT_VERSION

ctx.prec = 256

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
_run_header("python-flint %s, Arb precision %d bits" % (FLINT_VERSION, ctx.prec))
assert not (arb("0 +/- 1") > 0) and not (arb("0 +/- 1") < 0)  # comparisons are certain-only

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

def tr(M):
    t = fmpq(0)
    for i in range(M.nrows()):
        t += M[i, i]
    return t

def mstr(M):
    return "[" + ";".join(",".join(str(M[i, j]) for j in range(M.ncols())) for i in range(M.nrows())) + "]"

# ---------------------------------------------------------------- linear forms in {1, ln p}
def fadd(*fs):
    out = {}
    for f in fs:
        for k, v in f.items():
            out[k] = out.get(k, fmpq(0)) + v
    return {k: v for k, v in out.items() if v != 0}

def fscale(c, f):
    return {k: c * v for k, v in f.items() if c * v != 0}

def ln_rat(q):
    """ln of a positive rational as a form."""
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
    parts = []
    for k in sorted(f):
        parts.append(str(f[k]) if k == 0 else "%s*ln%d" % (f[k], k))
    return " + ".join(parts)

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
    raise RuntimeError("Arb ball does not exclude 0 for form " + fstr(f))

def fratio(f, g):
    """r with f = r*g as forms (g nonzero), or None."""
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
    """Tr eta(X) = -sum lambda ln lambda as a form; X >= 0 checked on the spectrum."""
    f = {}
    for lam, mult in spectrum(X):
        assert lam >= 0, "matrix not PSD"
        if lam != 0:
            f = fadd(f, fscale(-lam * mult, ln_rat(lam)))
    return f

# ---------------------------------------------------------------- channels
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
                assert self(E) == self.defn(E), "Kraus form != definition at E_%d%d" % (i, j)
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
            TI = U
        else:
            un, TI = "n.a.", None
        return tp, taup, un, TI

def row(n, j):
    return unit(1, n, 0, j)

def col(m, i):
    return unit(m, 1, i, 0)

def scalar(x):
    M = zeros(1, 1)
    M[0, 0] = x
    return M

H = fmpq(1, 2)
MAPS = {
    # the five Part 1 maps (N8)
    "id_M2": Kraus("id_M2", 2, 2, [(fmpq(1), eye(2))], lambda X: X),
    "id_M1": Kraus("id_M1", 1, 1, [(fmpq(1), eye(1))], lambda X: X),
    "repl": Kraus("repl", 2, 2, [(fmpq(1), unit(2, 2, 0, 0)), (fmpq(1), unit(2, 2, 0, 1))],
                  lambda X: unit(2, 2, 0, 0) * tr(X)),
    "Tr": Kraus("Tr", 2, 1, [(fmpq(1), row(2, 0)), (fmpq(1), row(2, 1))], lambda X: scalar(tr(X))),
    "tau2": Kraus("tau2", 2, 1, [(H, row(2, 0)), (H, row(2, 1))], lambda X: scalar(tr(X) * H)),
    # new maps of N5-N7
    "idxtau2": None,  # filled below
    "e0": Kraus("e0", 1, 2, [(fmpq(1), col(2, 0))], lambda X: unit(2, 2, 0, 0) * X[0, 0]),
    "half": Kraus("half", 1, 2, [(H, col(2, 0)), (H, col(2, 1))], lambda X: eye(2) * (X[0, 0] * H)),
}
# id_{M2} (x) tau_2 : M_4 = M_2 (x) M_2 -> M_2, basis |a b> at index 2a+b; Kraus 2^(-1/2) (I_2 (x) <j|)
def _K(j):
    A = zeros(2, 4)
    for a in range(2):
        A[a, 2 * a + j] = 1
    return A
def _ptr(X):
    Y = zeros(2, 2)
    for a in range(2):
        for c in range(2):
            Y[a, c] = (X[2 * a, 2 * c] + X[2 * a + 1, 2 * c + 1]) * H
    return Y
MAPS["idxtau2"] = Kraus("idxtau2", 4, 2, [(H, _K(0)), (H, _K(1))], _ptr)
# Remark 3.2 map (optional spot check): T: M3 -> M2, T(X) = Tr(X) E00, Kraus E_0j (2x3)
MAPS["repl32"] = Kraus("repl32", 3, 2, [(fmpq(1), unit(2, 3, 0, j)) for j in range(3)],
                       lambda X: unit(2, 2, 0, 0) * tr(X))
for n in (2, 3, 4, 5):
    MAPS["Tr_M%d" % n] = Kraus("Tr_M%d" % n, n, 1, [(fmpq(1), row(n, j)) for j in range(n)],
                               lambda X: scalar(tr(X)))

# ---------------------------------------------------------------- readings and conventions
READ = {"R1": ("Tr", "Tr", "Tr"), "R2": ("Tr", "Tr", "tau"), "R3": ("Tr", "tau", "Tr"),
        "R4": ("Tr", "tau", "tau"), "R5": ("tau", "Tr", "Tr"), "R6": ("tau", "Tr", "tau"),
        "R7": ("tau", "tau", "Tr"), "R8": ("tau", "tau", "tau")}

def lnb(spec):
    """spec: 'e' | 'e^4' | (q, r) meaning b = q^r."""
    if spec == "e":
        return {0: fmpq(1)}
    if spec == "e^4":
        return {0: fmpq(4)}
    q, r = spec
    return fscale(fmpq(r), ln_rat(q))

def values(T, phi, label, conv):
    n, m = T.n, T.m
    assert phi.nrows() == n
    dens, norm, ent = READ[label]
    s = fmpq(1) if dens == "Tr" else fmpq(n)
    assert tr(phi) == s, "phi is not a density of the reading"
    kappa = fmpq(1) if norm == "Tr" else fmpq(1, m)
    # flat input: phi^2 = mu phi
    mu = tr(phi * phi) / tr(phi)
    assert phi * phi == phi * mu
    Tphi = T(phi)
    sq = tr(Tphi * Tphi) / mu          # = Tr[T(phi^(1/2))^2]
    # Arb consistency: phi diagonal, phi^(1/2) = diag(sqrt(phi_ii)), definition-level enclosure
    for i in range(n):
        for j in range(n):
            assert i == j or phi[i, j] == 0
    Ysum = [[arb(0) for _ in range(m)] for _ in range(m)]
    for w, A in T.ops:
        for a in range(m):
            for c in range(m):
                Ysum[a][c] += arb(w) * sum((arb(A[a, i]) * arb(phi[i, i]).sqrt() * arb(A[c, i]) for i in range(n)), arb(0))
    enc = sum((Ysum[a][c] * Ysum[c][a] for a in range(m) for c in range(m)), arb(0))
    assert enc.contains(arb(sq)), "Arb enclosure of Tr[T(phi^1/2)^2] misses the exact value"
    LHS = 1 - kappa * sq
    if conv == "F":
        th_m = fmpq(1) if ent == "Tr" else fmpq(1, m)
        th_n = fmpq(1) if ent == "Tr" else fmpq(1, n)
        G = fadd(fscale(th_m, eta_trace(Tphi)), fscale(-th_n, eta_trace(phi)))
    else:
        wT = Tphi * (1 / tr(Tphi))
        wp = phi * (1 / tr(phi))
        G = fadd(eta_trace(wT), fscale(fmpq(-1), eta_trace(wp)))
        if conv == "Bp":
            G = fadd(G, fscale(fmpq(-1), ln_rat(m)), ln_rat(n))
    return LHS, G, Tphi, sq

def decide(LHS, G, L):
    assert fsign(L) == 1, "ln b must be > 0"
    F = fadd(fscale(fmpq(4), G), fscale(-LHS, L))
    sg = fsign(F)
    dec = {1: "holds-strict", 0: "holds-equal", -1: "fails"}[sg]
    r = fratio(G, L)
    if r is not None:
        D = str(4 * r - LHS)
    elif set(L) == {0}:
        D = fstr(fscale(1 / L[0], F))
    else:
        D = "(%s)/(%s)" % (fstr(F), fstr(L))
    return dec, D

def rule(LHS, G):
    """Sign of D_b for every b > 1, from the b-free LHS and G (ln b = L > 0 arbitrary)."""
    gs = fsign(G)
    if LHS == 0:
        return "LHS=0: sign D_b = sign G = %+d for every b>1" % gs if gs else "LHS=0, G=0: D_b=0 for every b>1"
    Ls = fscale(4 / LHS, G)          # D_b = LHS*(Ls/L - 1)
    ss = fsign(Ls)
    if LHS > 0:
        if ss <= 0:
            return "LHS>0, Lstar=%s<=0: D_b<0 for every b>1" % fstr(Ls)
        return "LHS>0, Lstar=%s>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar" % fstr(Ls)
    if ss <= 0:
        return "LHS<0, Lstar=%s<=0: D_b>0 for every b>1" % fstr(Ls)
    return "LHS<0, Lstar=%s>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar" % fstr(Ls)

# ---------------------------------------------------------------- inputs
def diag(*xs):
    M = zeros(len(xs), len(xs))
    for i, x in enumerate(xs):
        M[i, i] = fmpq(x)
    return M

LN2 = "1*ln2"
fails, nmis = 0, 0
def check(key, what, got, claim):
    global nmis
    if claim is not None and got != claim:
        nmis += 1
        print("MISMATCH %s %s: computed %s, claimed %s" % (key, what, got, claim))

def item(key, T, phi, label, conv, base, claim):
    LHS, G, Tphi, sq = values(MAPS[T], phi, label, conv)
    dec, D = decide(LHS, G, lnb(base))
    print("VALUE %s LHS=%s G=%s D=%s" % (key, LHS, fstr(G), D))
    print("DECISION %s %s" % (key, dec))
    cl, cg, cd, cdec = claim
    check(key, "LHS", str(LHS), cl)
    check(key, "G", fstr(G), cg)
    check(key, "D", D, cd)
    check(key, "decision", dec, cdec)
    return LHS, G, Tphi, sq

def rule_item(key, T, phi, label, claim_rule):
    LHS, G, _, _ = values(MAPS[T], phi, label, "F")
    r = rule(LHS, G)
    print("RULE %s closed form D_b = 4*(%s)/ln b - (%s); %s" % (key, fstr(G), LHS, r))
    check(key, "rule", r, claim_rule)

print("oz2_n48.py (implementation A, python-flint %s, arb prec %d bits)" % (FLINT_VERSION, ctx.prec))
print()
print("== Channel checks (Kraus form = definition on all matrix units; CP by construction)")
CLAIM_CH = {  # (Tr-preserving, tau-preserving, unital)
    "id_M2": (True, True, "true"), "id_M1": (True, True, "true"), "repl": (True, True, "false"),
    "Tr": (True, False, "n.a."), "tau2": (False, True, "n.a."), "idxtau2": (False, True, "n.a."),
    "e0": (True, False, "n.a."), "half": (True, False, "n.a."),
    "Tr_M2": (True, False, "n.a."), "Tr_M3": (True, False, "n.a."), "Tr_M4": (True, False, "n.a."),
    "Tr_M5": (True, False, "n.a."), "repl32": (True, False, "n.a."),
}
for name, T in MAPS.items():
    tp, taup, un, TI = T.checks()
    print("VALUE CH:%s n=%d m=%d CP=true TP=%s tauP=%s unital=%s" % (name, T.n, T.m, str(tp).lower(), str(taup).lower(), un))
    check("CH:" + name, "flags", (tp, taup, un), CLAIM_CH[name])

print()
print("== N8: unitality of the five Part 1 maps, T(I) computed from the Kraus operators")
CLAIM_N8 = {"id_M2": ("true", "[1,0;0,1]"), "id_M1": ("true", "[1]"), "repl": ("false", "[2,0;0,0]"),
            "Tr": ("n.a.", None), "tau2": ("n.a.", None)}
for name in ("id_M2", "id_M1", "repl", "Tr", "tau2"):
    tp, taup, un, TI = MAPS[name].checks()
    TIs = mstr(TI) if TI is not None else "n.a."
    print("VALUE N8:%s T(I)=%s" % (name, TIs))
    print("DECISION N8:%s unital=%s" % (name, un))
    check("N8:" + name, "unital", un, CLAIM_N8[name][0])
    if CLAIM_N8[name][1] is not None:
        check("N8:" + name, "T(I)", TIs, CLAIM_N8[name][1])

print()
print("== N4: repl on M2 at phi = s I2/2, conventions B and B', all 16 labels")
LHS_N4 = {"R1": "-1", "R2": "-1", "R3": "0", "R4": "0", "R5": "-3", "R6": "-3", "R7": "-1", "R8": "-1"}
D2_N4 = {"R1": "-3", "R2": "-3", "R3": "-4", "R4": "-4", "R5": "-1", "R6": "-1", "R7": "-3", "R8": "-3"}
DE_N4 = {"R1": ("1 + -4*ln2", "fails"), "R2": ("1 + -4*ln2", "fails"), "R3": ("-4*ln2", "fails"),
         "R4": ("-4*ln2", "fails"), "R5": ("3 + -4*ln2", "holds-strict"), "R6": ("3 + -4*ln2", "holds-strict"),
         "R7": ("1 + -4*ln2", "fails"), "R8": ("1 + -4*ln2", "fails")}
for conv in ("B", "Bp"):
    for lab in ("R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"):
        s = 1 if READ[lab][0] == "Tr" else 2
        phi = diag(fmpq(s, 2), fmpq(s, 2))
        item("N4:%s:%s-ln:repl" % (conv, lab), "repl", phi, lab, conv, "e",
             (LHS_N4[lab], "-1*ln2", DE_N4[lab][0], DE_N4[lab][1]))
        d2 = D2_N4[lab]
        item("N4:%s:%s-log2:repl" % (conv, lab), "repl", phi, lab, conv, (2, 1),
             (LHS_N4[lab], "-1*ln2", d2, "fails"))

print()
print("== N5: convention B, tau-density, Tr-norm, natural log (labels R5-ln, R6-ln); and convention F, R6-ln")
for lab in ("R5", "R6"):
    item("N5i:B:%s-ln:tau2@I2" % lab, "tau2", diag(1, 1), lab, "B", "e", ("0", "-1*ln2", "-4*ln2", "fails"))
    _, _, Tphi, sq = item("N5ii:B:%s-ln:idxtau2@I4" % lab, "idxtau2", diag(1, 1, 1, 1), lab, "B", "e",
                          ("-1", "-1*ln2", "1 + -4*ln2", "fails"))
# T(phi^(1/2)) = T(I4) since phi = I4 = phi^(1/2)
TI4 = MAPS["idxtau2"](eye(4))
print("VALUE N5ii:T(phi^(1/2))=%s" % mstr(TI4))
check("N5ii", "T(phi^1/2)", mstr(TI4), "[1,0;0,1]")
item("N5i:F:R6-ln:tau2@I2", "tau2", diag(1, 1), "R6", "F", "e", ("0", "0", "0", "holds-equal"))
item("N5ii:F:R6-ln:idxtau2@I4", "idxtau2", diag(1, 1, 1, 1), "R6", "F", "e", ("-1", "0", "1", "holds-strict"))

print()
print("== N6: T: M1 -> M2, T(1) = E00, phi = 1")
for lab in ("R5", "R6"):
    item("N6:Bp:%s-ln:e0@1" % lab, "e0", diag(1), lab, "Bp", "e", ("0", "-1*ln2", "-4*ln2", "fails"))
item("N6:F:R6-ln:e0@1", "e0", diag(1), "R6", "F", "e", ("0", "0", "0", "holds-equal"))
for bname, b in (("ln", "e"), ("log2", (2, 1)), ("b=e^4", "e^4")):
    item("N6:F:R8-%s:e0@1" % bname, "e0", diag(1), "R8", "F", b, ("1/2", "0", "-1/2", "fails"))
rule_item("N6:F:R8:e0@1", "e0", diag(1), "R8", "LHS>0, Lstar=0<=0: D_b<0 for every b>1")

print()
print("== N7: convention F, general base b (Proposition 7.1)")
# (i) R1, tau2 at I2/2
P = diag(H, H)
item("N7i:F:R1-b=e^4:tau2@I2/2", "tau2", P, "R1", "F", "e^4", ("1/2", "-1/2*ln2", "-1/2 + -1/2*ln2", "fails"))
item("N7i:F:R1-ln:tau2@I2/2", "tau2", P, "R1", "F", "e", ("1/2", "-1/2*ln2", "-1/2 + -2*ln2", "fails"))
item("N7i:F:R1-log2:tau2@I2/2", "tau2", P, "R1", "F", (2, 1), ("1/2", "-1/2*ln2", "-5/2", "fails"))
rule_item("N7i:F:R1:tau2@I2/2", "tau2", P, "R1", "LHS>0, Lstar=-4*ln2<=0: D_b<0 for every b>1")
# (ii) R6, Tr: Mn -> M1 at n E00
for n in (2, 3, 4, 5):
    phi = zeros(n, n)
    phi[0, 0] = n
    G = fstr(fscale(fmpq(-(n - 1)), ln_rat(n)))
    De = fstr(fadd({0: fmpq(n - 1)}, fscale(fmpq(-4 * (n - 1)), ln_rat(n))))
    item("N7ii:F:R6-ln:Tr_M%d@%dE00" % (n, n), "Tr_M%d" % n, phi, "R6", "F", "e", (str(1 - n), G, De, "fails"))
    item("N7ii:F:R6-b=%d^4:Tr_M%d@%dE00" % (n, n, n), "Tr_M%d" % n, phi, "R6", "F", (n, 4),
         (str(1 - n), G, "0", "holds-equal"))
    rule_item("N7ii:F:R6:Tr_M%d@%dE00" % (n, n), "Tr_M%d" % n, phi, "R6",
              "LHS<0, Lstar=%s>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar" % fstr(fscale(fmpq(4), ln_rat(n))))
# (iii) R6, tau2 at 2E00
P2 = diag(2, 0)
for b, bn, cd, cdec in (("e", "ln", "-1/2 + 4*ln2", "holds-strict"), ((2, 8), "b=2^8", "0", "holds-equal"),
                        ((2, 9), "b=2^9", "-1/18", "fails")):
    item("N7iii:F:R6-%s:tau2@2E00" % bn, "tau2", P2, "R6", "F", b, ("1/2", "1*ln2", cd, cdec))
rule_item("N7iii:F:R6:tau2@2E00", "tau2", P2, "R6", "LHS>0, Lstar=8*ln2>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar")
# (iv) R5, T: M1 -> M2, T(1) = I2/2, phi = 1
for b, bn, cd, cdec in (("e", "ln", "-1/2 + 4*ln2", "holds-strict"), ((2, 8), "b=2^8", "0", "holds-equal"),
                        ((2, 9), "b=2^9", "-1/18", "fails")):
    item("N7iv:F:R5-%s:half@1" % bn, "half", diag(1), "R5", "F", b, ("1/2", "1*ln2", cd, cdec))
rule_item("N7iv:F:R5:half@1", "half", diag(1), "R5", "LHS>0, Lstar=8*ln2>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar")
# (v) R5, tau2 at 2E00
for b, bn, cd, cdec in (((2, 16), "b=2^16", "0", "holds-equal"), ((2, 17), "b=2^17", "-1/34", "fails")):
    item("N7v:F:R5-%s:tau2@2E00" % bn, "tau2", P2, "R5", "F", b, ("1/2", "2*ln2", cd, cdec))
rule_item("N7v:F:R5:tau2@2E00", "tau2", P2, "R5", "LHS>0, Lstar=16*ln2>0: D_b<0 iff ln b>Lstar; D_b=0 iff ln b=Lstar")
# Proposition 7.1 item 1 thresholds (d = 2 witnesses at phi = s I2/2): rules, and decisions at
# the thresholds 2^(4/3), 2^(8/3) and on either side.
I1 = {"R1": ("repl", "LHS<0, Lstar=4*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar"),
      "R2": ("repl", "LHS<0, Lstar=2*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar"),
      "R3": ("repl", "LHS=0: sign D_b = sign G = -1 for every b>1"),
      "R4": ("repl", "LHS=0: sign D_b = sign G = -1 for every b>1"),
      "R5": ("repl", "LHS<0, Lstar=8/3*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar"),
      "R6": ("repl", "LHS<0, Lstar=4/3*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar"),
      "R7": ("repl", "LHS<0, Lstar=8*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar"),
      "R8": ("repl", "LHS<0, Lstar=4*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar")}
for lab, (T, cr) in I1.items():
    s = 1 if READ[lab][0] == "Tr" else 2
    rule_item("N7.1:F:%s:repl" % lab, T, diag(fmpq(s, 2), fmpq(s, 2)), lab, cr)
for lab in ("R3", "R4"):
    rule_item("N7.1:F:%s:id_M2" % lab, "id_M2", diag(H, H), lab, "LHS>0, Lstar=0<=0: D_b<0 for every b>1")
rule_item("N7.1:F:R6:Tr", "Tr", diag(1, 1), "R6", "LHS<0, Lstar=8/3*ln2>0: D_b<0 iff ln b<Lstar; D_b=0 iff ln b=Lstar")
I2_ = diag(1, 1)
for key, T, lab, pts in (
        ("repl", "repl", "R6", (((2, fmpq(5, 4)), "2^(5/4)", "-1/5", "fails"), ((2, fmpq(4, 3)), "2^(4/3)", "0", "holds-equal"),
                                ((2, fmpq(3, 2)), "2^(3/2)", "1/3", "holds-strict"))),
        ("repl", "repl", "R5", (((2, fmpq(5, 2)), "2^(5/2)", "-1/5", "fails"), ((2, fmpq(8, 3)), "2^(8/3)", "0", "holds-equal"),
                                ((2, 3), "2^3", "1/3", "holds-strict"))),
        ("Tr", "Tr", "R6", (((2, fmpq(5, 2)), "2^(5/2)", "-1/5", "fails"), ((2, fmpq(8, 3)), "2^(8/3)", "0", "holds-equal"),
                            ((2, 3), "2^3", "1/3", "holds-strict")))):
    for b, bn, cd, cdec in pts:
        G = "-1*ln2" if (T == "repl" and lab == "R6") else "-2*ln2"
        item("N7.1:F:%s-b=%s:%s@I2" % (lab, bn, key), T, I2_, lab, "F", b, ("-3", G, cd, cdec))

print()
print("== Optional spot check (R1-response): Remark 3.2 pair under B and B' (tau-density, Tr-norm, ln)")
for lab in ("R5", "R6"):
    item("OPT:B:%s-ln:repl32@3E00" % lab, "repl32", diag(3, 0, 0), lab, "B", "e", ("-2", "0", "2", "holds-strict"))
    item("OPT:Bp:%s-ln:repl32@3E00" % lab, "repl32", diag(3, 0, 0), lab, "Bp", "e",
         ("-2", "-1*ln2 + 1*ln3", "2 + -4*ln2 + 4*ln3", "holds-strict"))

print()
print("== Scalar facts (signs of forms in {1, ln p}, Arb)")
FACTS = [
    ("F7a: ln2 - 2/3 > 0", {0: fmpq(-2, 3), 2: fmpq(1)}, 1),
    ("F7b: 5/6 - ln(9/4) > 0", fadd({0: fmpq(5, 6)}, fscale(fmpq(-1), ln_rat(fmpq(9, 4)))), 1),
    ("F2a: ln2 - 1/2 > 0 (c_max = 3/ln2 < 6)", {0: fmpq(-1, 2), 2: fmpq(1)}, 1),
    ("F2b: 3/4 - ln2 > 0 (c_max > 4, c_5 = 3/(2 ln2) > 2)", {0: fmpq(3, 4), 2: fmpq(-1)}, 1),
    ("ORD1: ln 2^(8/3) - ln 2^(4/3) > 0", {2: fmpq(4, 3)}, 1),
    ("ORD2: ln e^4 - ln 2^(8/3) > 0", {0: fmpq(4), 2: fmpq(-8, 3)}, 1),
    ("ORD3: ln 2^8 - ln e^4 > 0", {0: fmpq(-4), 2: fmpq(8)}, 1),
    ("ORD4: ln 2^16 - ln 2^8 > 0", {2: fmpq(8)}, 1),
]
for name, f, claim in FACTS:
    sg = fsign(f)
    tag = name.split(":")[0]
    print("FACT %s form=%s sign=%+d   [Arb %s]" % (tag, fstr(f), sg, farb(f).str(15)))
    check("FACT " + tag, "sign", sg, claim)

print()
if nmis:
    print("MISMATCHES: %d" % nmis)
    print("FAIL")
    sys.exit(1)
print("all values and decisions equal the claims of PROOF.md section 9 (N4-N8) and Proposition 7.1")
print("PASS")
