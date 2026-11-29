#!/usr/bin/env python3
"""OZ2-P1 cross-check (implementation B): pure Python, fractions.Fraction only (no flint, no mpmath,
no sympy, no floats in any decision).

Same items as oz2_p1.py, decided by a different method:
  * channels given by their action on matrix units, T(E_ij), from which the Choi matrix
    C = sum_ij E_ij (x) T(E_ij) is built; complete positivity = C >= 0, decided by exact symmetric
    Gaussian elimination (LDL^T with zero-pivot test); trace preservation = Tr T(E_ij) = delta_ij;
    the channel is applied as T(X) = sum_ij X_ij T(E_ij) (Choi blocks);
  * phi is checked to be diagonal; ||T(phi^{1/2})||_2^2 = sum_{i,k} sqrt(phi_ii phi_kk) <T(E_ii),T(E_kk)>_HS,
    where every sqrt(phi_ii phi_kk) must be an exact rational square root (isqrt), else the item is
    reported not certifiable;
  * T(phi) is checked to be diagonal; its spectrum is its diagonal; entropies are kept as
    sum_i c_i ln(x_i) over rationals x_i (no prime factorisation);
  * with N the lcm of the denominators of the c_i, N * gain = ln R for the rational
    R = prod x_i^(N c_i). Then, with LHS = p/q,
       base 2 : sign(D) = sign(2^(-N p) R^(4 q) - 1)            (exact integers; no transcendental fact)
       base e : sign(D) = sign(ln R - N LHS / 4)                  (one comparison ln R vs a rational t)
    and ln R vs t is decided with the artanh series and an explicit remainder bound (CERT.md):
       for y > 1, z = (y-1)/(y+1):  L_K = 2 sum_{k<K} z^(2k+1)/(2k+1) <= ln y <= L_K + 2 z^(2K+1)/((2K+1)(1-z^2)).
    The transcendental fact used is printed for every item.
Exit status 0 iff every item is decided and every decision equals the claim of BRIEF.md 1.3 / OZ2-6.
"""
import hashlib
import math
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from fractions import Fraction as Q


def banner():
    me = os.path.abspath(__file__)
    folder = os.path.dirname(me)
    try:
        rev = subprocess.check_output(["git", "-C", folder, "rev-parse", "HEAD"], text=True).strip()
        st = subprocess.check_output(["git", "-C", folder, "status", "--porcelain", "--", "."], text=True)
        rev += " (cert/ has uncommitted files)" if st.strip() else " (cert/ clean)"
    except Exception as exc:
        rev = "unknown (%s)" % exc
    digest = hashlib.sha256(open(me, "rb").read()).hexdigest()
    print("command : python " + " ".join([os.path.basename(me)] + sys.argv[1:]))
    print("date    : " + datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    print("commit  : " + rev)
    print("script  : %s sha256 %s" % (os.path.basename(me), digest))
    print("python  : " + sys.version.replace("\n", " "))
    print("libs    : fractions (stdlib) only")
    print("platform: " + platform.platform())


# ------------------------------------------------------------------ plain list-of-lists matrices
def zeros(r, c):
    return [[Q(0)] * c for _ in range(r)]


def munit(k, i, j):
    M = zeros(k, k)
    M[i][j] = Q(1)
    return M


def ident(k):
    return [[Q(int(i == j)) for j in range(k)] for i in range(k)]


def madd(A, B, c=Q(1)):
    return [[a + c * b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def hs(A, B):  # <A,B> = Tr(A^T B), real matrices
    return sum(a * b for ra, rb in zip(A, B) for a, b in zip(ra, rb))


def is_diag(A):
    return all(A[i][j] == 0 for i in range(len(A)) for j in range(len(A)) if i != j)


def psd(M):
    """Exact PSD test for a symmetric rational matrix (Gaussian elimination, diagonal pivots)."""
    A = [row[:] for row in M]
    n = len(A)
    assert all(A[i][j] == A[j][i] for i in range(n) for j in range(n))
    alive = list(range(n))
    while alive:
        # choose a positive diagonal pivot; a negative diagonal entry refutes PSD;
        # a zero diagonal entry forces its row to vanish.
        for i in alive:
            if A[i][i] < 0:
                return False
            if A[i][i] == 0 and any(A[i][j] != 0 for j in alive):
                return False
        piv = [i for i in alive if A[i][i] > 0]
        if not piv:
            return True  # remaining block is zero
        p = piv[0]
        alive.remove(p)
        for i in alive:
            f = A[i][p] / A[p][p]
            for j in alive:
                A[i][j] -= f * A[p][j]
    return True


class Chan:
    """Channel M_n -> M_m given by unit(i, j) = T(E_ij) (an m x m rational matrix)."""

    def __init__(self, label, n, m, unit):
        self.label, self.n, self.m = label, n, m
        self.img = {(i, j): unit(i, j) for i in range(n) for j in range(n)}

    def choi(self):
        n, m = self.n, self.m
        C = zeros(n * m, n * m)
        for (i, j), B in self.img.items():
            for a in range(m):
                for b in range(m):
                    C[i * m + a][j * m + b] = B[a][b]
        return C

    def apply(self, X):
        out = zeros(self.m, self.m)
        for (i, j), B in self.img.items():
            if X[i][j] != 0:
                out = madd(out, B, X[i][j])
        return out

    def trace_pres(self):
        return all(sum(B[a][a] for a in range(self.m)) == int(i == j) for (i, j), B in self.img.items())

    def tau_pres(self):  # Tr T(E_ij) / m = delta_ij / n
        return all(Q(sum(B[a][a] for a in range(self.m)), self.m) == Q(int(i == j), self.n)
                   for (i, j), B in self.img.items())

    def unital(self):
        return self.apply(ident(self.n)) == ident(self.m)


def delta(i, j):
    return Q(int(i == j))


CHANNELS = {
    "id_M2": Chan("identity on M_2", 2, 2, lambda i, j: munit(2, i, j)),
    "repl": Chan("Tr(X)|0><0| on M_2", 2, 2, lambda i, j: [[delta(i, j), Q(0)], [Q(0), Q(0)]]),
    "Tr": Chan("trace M_2 -> C", 2, 1, lambda i, j: [[delta(i, j)]]),
    "tau2": Chan("Tr/2 M_2 -> C", 2, 1, lambda i, j: [[delta(i, j) / 2]]),
    "id_M1": Chan("identity on M_1", 1, 1, lambda i, j: [[Q(1)]]),
}


def depol(d):
    return Chan("Tr(X) I/%d" % d, d, d, lambda i, j: [[delta(i, j) * delta(a, b) / d for b in range(d)]
                                                    for a in range(d)])


# ------------------------------------------------------------------ exact square roots, logs
def qsqrt(x):
    x = Q(x)
    assert x >= 0
    a, b = math.isqrt(x.numerator), math.isqrt(x.denominator)
    if a * a != x.numerator or b * b != x.denominator:
        raise ValueError("sqrt(%s) irrational: not certifiable by B" % x)
    return Q(a, b)


def ln_bounds(y, K):
    """Rational lo <= ln y <= hi for rational y >= 1 (artanh series, K terms, explicit tail)."""
    y = Q(y)
    assert y >= 1
    if y == 1:
        return Q(0), Q(0)
    z = (y - 1) / (y + 1)
    s, zp = Q(0), z
    for k in range(K):
        s += zp / (2 * k + 1)
        zp *= z * z
    lo = 2 * s
    hi = lo + 2 * zp / ((2 * K + 1) * (1 - z * z))  # zp = z^(2K+1) here
    return lo, hi


def dec_str(x, up, digits=15):
    """Short decimal string of a rational, rounded outward (down if up is False, up if True)."""
    sc = 10 ** digits
    v = x * sc
    k = -((-v.numerator) // v.denominator) if up else v.numerator // v.denominator
    sign = "-" if k < 0 else ""
    k = abs(k)
    return "%s%d.%0*d" % (sign, k // sc, digits, k % sc)


def short(x):
    x = Q(x)
    return str(x) if len(str(x.numerator)) + len(str(x.denominator)) <= 40 else "~" + dec_str(x, False, 12)


def compare_ln(y, t):
    """Decide sign(ln y - t) for rational y > 0, t (t != ln y assumed; t rational, y != 1 or t != 0).
    Returns (sign, fact string)."""
    y, t = Q(y), Q(t)
    if y == 1:
        return (0 if t == 0 else (1 if t < 0 else -1)), "none (ln 1 = 0)"
    if y < 1:  # ln y - t = -(ln(1/y) - (-t))
        sg, fact = compare_ln(1 / y, -t)
        return -sg, fact
    if t <= 0:
        return 1, "none (ln y > 0 for y > 1)"
    K = 1
    while K < 4096:
        lo, hi = ln_bounds(y, K)
        if lo > t:
            return 1, "ln(%s) > %s  [artanh series, %d terms: ln(%s) >= %s]" % (y, t, K, y, dec_str(lo, False))
        if hi < t:
            return -1, "ln(%s) < %s  [artanh series, %d terms + tail: ln(%s) <= %s]" % (y, t, K, y, dec_str(hi, True))
        K *= 2
    raise ValueError("undecided")


# ------------------------------------------------------------------ the printed inequality
READ = {
    "R1": ("Tr", "Tr", "Tr"), "R2": ("Tr", "Tr", "tau"), "R3": ("Tr", "tau", "Tr"),
    "R4": ("Tr", "tau", "tau"), "R5": ("tau", "Tr", "Tr"), "R6": ("tau", "Tr", "tau"),
    "R7": ("tau", "tau", "Tr"), "R8": ("tau", "tau", "tau"),
}


def entropy_terms(X, theta):
    """-theta Tr(X ln X) for diagonal X >= 0 as a list of (coefficient, x) meaning coefficient*ln x."""
    assert is_diag(X), "not diagonal: method B does not apply"
    terms = []
    for i in range(len(X)):
        lam = X[i][i]
        assert lam >= 0
        if lam > 0:
            terms.append((-theta * lam, lam))
    return terms


def decide(ch, rho, rd, base):
    dens, nrm, ent = READ[rd]
    n, m = ch.n, ch.m
    s = Q(1) if dens == "Tr" else Q(n)
    kap = Q(1) if nrm == "Tr" else Q(1, m)
    th_n = Q(1) if ent == "Tr" else Q(1, n)
    th_m = Q(1) if ent == "Tr" else Q(1, m)
    assert sum(rho[i][i] for i in range(n)) == 1 and is_diag(rho)
    phi = [[s * v for v in row] for row in rho]
    # ||T(phi^{1/2})||_2^2 via the Gram matrix of T(E_ii)
    x2 = Q(0)
    for i in range(n):
        for k in range(n):
            pr = phi[i][i] * phi[k][k]
            if pr != 0:
                x2 += qsqrt(pr) * hs(ch.img[(i, i)], ch.img[(k, k)])
    lhs = 1 - kap * x2
    Tphi = ch.apply(phi)
    terms = entropy_terms(Tphi, th_m) + [(-c, x) for c, x in entropy_terms(phi, th_n)]
    merged = {}
    for c, x in terms:  # c ln x + c' ln x = (c + c') ln x
        merged[x] = merged.get(x, Q(0)) + c
    terms = [(c, x) for x, c in merged.items() if c != 0 and x != 1]
    N = 1
    for c, _ in terms:
        N = N * c.denominator // math.gcd(N, c.denominator)
    R = Q(1)
    for c, x in terms:
        e = int(c * N)
        assert e == c * N
        R *= x ** e
    # N * gain = ln R ;  D = -lhs + 4 gain / ln b
    if base == "log2":
        # N q ln2 * D = -N p ln 2 + 4 q ln R = ln(2^(-N p) R^(4q))
        p, q = lhs.numerator, lhs.denominator
        w = Q(2) ** (-N * p) * R ** (4 * q)
        sg = (w > 1) - (w < 1)
        fact = "none (exact: 2^(%d) * (%s)^%d %s 1)" % (-N * p, R, 4 * q, "<" if w < 1 else (">" if w > 1 else "="))
    else:
        # N D = 4 (ln R - N lhs / 4)
        sg, fact = compare_ln(R, N * lhs / 4)
    dec = "fails" if sg < 0 else ("holds-equal" if sg == 0 else "holds-strict")
    return lhs, N, R, dec, fact


def claimed(rd, base, w):
    if w == "id_M2":
        if rd in ("R3", "R4"):
            return "fails"
        return "holds-strict" if rd in ("R5", "R6") else "holds-equal"
    if w == "repl":
        return "holds-strict" if (rd == "R6" and base == "ln") else "fails"
    if w == "Tr":
        return "fails"
    if w == "tau2":
        return "fails" if rd in ("R1", "R2", "R3", "R4") else "holds-equal"
    if w == "id_M1":
        return "holds-equal"
    raise KeyError(w)


def main():
    banner()
    print()
    allgood = True
    print("Channel checks (exact Fractions): CP = Choi matrix PSD (exact elimination).")
    expect_pres = {"id_M2": (True, True), "repl": (True, True), "Tr": (True, False),
                   "tau2": (False, True), "id_M1": (True, True)}
    for key, ch in CHANNELS.items():
        cp, trp, tap = psd(ch.choi()), ch.trace_pres(), ch.tau_pres()
        print("  %-6s %-20s CP=%s Tr-preserving=%s tau-preserving=%s" % (key, ch.label, cp, trp, tap))
        if not cp or (trp, tap) != expect_pres[key]:
            print("  CHECK FAILED:", key)
            allgood = False
    print()
    print("Part 1. 16 readings x witnesses at d = 2 (phi = s I/2), plus n = m = 1 (phi = 1).")
    print("        N*gain = ln R; 'fact' is the only transcendental input used for the decision.")
    facts = []
    neg = {}
    for rd in READ:
        for base in ("ln", "log2"):
            for w, ch in CHANNELS.items():
                rho = [[Q(1, ch.n) if i == j else Q(0) for j in range(ch.n)] for i in range(ch.n)]
                lhs, N, R, dec, fact = decide(ch, rho, rd, base)
                exp = claimed(rd, base, w)
                allgood &= dec == exp
                print("  %s %-4s %-6s LHS=%-5s N=%d R=%-6s -> %-12s (claimed %-12s) fact: %s%s"
                      % (rd, base, w, lhs, N, R, dec, exp, fact, "" if dec == exp else "  <-- MISMATCH"))
                print("DECISION %s-%s:%s %s" % (rd, base, w, dec))
                if not fact.startswith("none"):
                    facts.append(fact.split("  [")[0])
                if w in ("repl", "Tr") and dec == "fails":
                    neg.setdefault((rd, base), []).append(w)
    print()
    print("Answer to the printed question under each reading:")
    for rd in READ:
        for base in ("ln", "log2"):
            ws = neg.get((rd, base), [])
            allgood &= bool(ws)
            extra = ""
            if "repl" not in ws and ws:
                extra = (" (Tr preserves Tr but not tau: valid only if 'TP' means Tr-preserving for n != m;"
                         " the square witnesses decide nothing negative here)")
            print("  %s-%s: %s%s" % (rd, base, "NEGATIVE, witnesses " + ", ".join(ws) if ws else "NO WITNESS", extra))
    print()
    print("Part 2. OZ2-6 (reading R2): completely depolarizing channel on M_d at phi = P_(d-1)/(d-1).")
    for d in range(2, 13):
        ch = depol(d)
        ok_ch = psd(ch.choi()) and ch.trace_pres() and ch.unital()
        allgood &= ok_ch
        rho = [[(Q(1, d - 1) if (i == j and i < d - 1) else Q(0)) for j in range(d)] for i in range(d)]
        for base in ("ln", "log2"):
            lhs, N, R, dec, fact = decide(ch, rho, "R2", base)
            exp = "fails" if d >= (5 if base == "ln" else 7) else "holds-strict"
            good = dec == exp and lhs == Q(1, d) and ok_ch
            allgood &= good
            print("  d=%-2d %-4s CP,TP,unital=%s LHS=%-5s N=%d R=%-14s -> %-12s (claimed %-12s) fact: %s%s"
                  % (d, base, ok_ch, lhs, N, R, dec, exp, fact, "" if good else "  <-- MISMATCH"))
            print("DECISION R2-%s:depol-d%d %s" % (base, d, dec))
            if not fact.startswith("none"):
                facts.append(fact.split("  [")[0])
    # threshold form of OZ2-6: fails iff (d/(d-1))^4 < b
    print("  Threshold form: R2 fails at d iff (d/(d-1))^4 < b.")
    r4 = {d: Q(d, d - 1) ** 4 for d in (4, 5, 6, 7)}
    print("    (4/3)^4 = %s, (5/4)^4 = %s, (6/5)^4 = %s, (7/6)^4 = %s" % (r4[4], r4[5], r4[6], r4[7]))
    s6, s7 = r4[6] >= 2, r4[7] < 2
    print("    base 2 (exact): (6/5)^4 >= 2: %s ; (7/6)^4 < 2: %s" % (s6, s7))
    allgood &= s6 and s7
    print()
    print("Transcendental facts used (natural-log items only; base-2 items are exact rational):")
    for f in sorted(set(facts)):
        print("  " + f)
    print()
    print("PASS" if allgood else "FAIL")
    return 0 if allgood else 1


if __name__ == "__main__":
    sys.exit(main())
