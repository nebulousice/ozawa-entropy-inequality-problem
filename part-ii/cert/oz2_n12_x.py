#!/usr/bin/env python3
"""OZ2 items N1, N2 (PROOF.md section 9 at commit 2ca1294; ledger OZ2-13, OZ2-12): implementation B
(fractions.Fraction only; no flint, no floats in any decision). Uses the helpers of oz2_p1_x.py (same
implementation B); shares no code with A (oz2_p1.py, oz2_n12.py).

Items exactly as in oz2_n12.py (N1: T(X) = Tr(X) E_00, M_3 -> M_2, phi = 3 E_00, reading R6;
N2: spectral-norm readings at T(X) = Tr(X) P_2/2 on M_3, phi = s I_3/3, and at repl on M_2,
phi = s I_2/2; 16 (R_j, b) each, the norm component of R_j being void).

Method B:
  * channels by their images T(E_ij); CP = Choi matrix PSD by exact elimination; Tr / tau preservation
    from Tr T(E_ij);
  * N1 is evaluated by oz2_p1_x.decide (Gram form with exact rational sqrt(phi_ii phi_kk)); the value
    of the gain is checked exactly as an identity between rationals: N*G = ln R and G = c ln y
    <=>  R^den(c) = y^(N num(c));
  * spectral norm: M = Y^T Y = sum_{i,k} sqrt(phi_ii phi_kk) T(E_ii)^T T(E_kk) (phi diagonal, every
    sqrt(phi_ii phi_kk) an exact rational); rank Y = rank M by exact elimination; ||Y||_op^2 = largest
    eigenvalue of M, found as follows: characteristic polynomial by Faddeev-LeVerrier (exact), its
    rational roots by the rational-root test on the integer polynomial, the largest rational root
    lambda*, and a proof that no root exceeds lambda*: after removing every factor (x - lambda*), the
    quotient q has q(lambda*) != 0 and, by Sturm's theorem, no root in (lambda*, U], U a Cauchy bound;
  * entropies as sum c ln x over rationals, merged into N*G = ln R; base 2: exact sign of
    2^(-N p) R^(4q) - 1; base e: ln R vs a rational by the artanh bound (CERT.md section 3).
Exit 0 iff every item is decided and every claimed decision / exact value equals PROOF.md.
"""
import hashlib
import math
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone
from fractions import Fraction as Q

from oz2_p1_x import READ, Chan, compare_ln, decide, entropy_terms, hs, is_diag, psd, qsqrt


def banner():
    me = os.path.abspath(__file__)
    folder = os.path.dirname(me)
    try:
        rev = subprocess.check_output(["git", "-C", folder, "rev-parse", "HEAD"], text=True).strip()
        st = subprocess.check_output(["git", "-C", folder, "status", "--porcelain", "--", "."], text=True)
        rev += " (cert/ has uncommitted files)" if st.strip() else " (cert/ clean)"
    except Exception as exc:
        rev = "unknown (%s)" % exc
    dig = ["%s sha256 %s" % (f, hashlib.sha256(open(os.path.join(folder, f), "rb").read()).hexdigest())
           for f in ("oz2_n12_x.py", "oz2_p1_x.py")]
    print("command : python " + " ".join([os.path.basename(me)] + sys.argv[1:]))
    print("date    : " + datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    print("commit  : " + rev)
    print("script  : " + "; ".join(dig))
    print("python  : " + sys.version.replace("\n", " "))
    print("libs    : fractions (stdlib) only")
    print("platform: " + platform.platform())


def d(i, j):
    return Q(int(i == j))


# ------------------------------------------------------------------ exact linear algebra
def mmul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def transpose(A):
    return [list(r) for r in zip(*A)]


def rank(M):
    A = [r[:] for r in M]
    rk, rows, cols = 0, len(A), len(A[0])
    for c in range(cols):
        piv = next((r for r in range(rk, rows) if A[r][c] != 0), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        for r in range(rows):
            if r != rk and A[r][c] != 0:
                f = A[r][c] / A[rk][c]
                A[r] = [x - f * y for x, y in zip(A[r], A[rk])]
        rk += 1
    return rk


def charpoly(M):
    """Faddeev-LeVerrier: coefficients [c_n=1, c_{n-1}, ..., c_0] of det(x I - M)."""
    n = len(M)
    I = [[d(i, j) for j in range(n)] for i in range(n)]
    coeffs = [Q(1)]
    Mk = [[Q(0)] * n for _ in range(n)]
    c = Q(1)
    for k in range(1, n + 1):
        Mk = [[a + c * b for a, b in zip(ra, rb)] for ra, rb in zip(mmul(M, Mk), I)]  # M_k = M M_{k-1} + c_{n-k+1} I
        AM = mmul(M, Mk)
        c = -sum(AM[i][i] for i in range(n)) / k
        coeffs.append(c)
    return coeffs


def peval(p, x):
    v = Q(0)
    for c in p:
        v = v * x + c
    return v


def pdiv(p, q):
    """Polynomial division (coefficient lists, highest first). Returns (quotient, remainder)."""
    p = p[:]
    out = []
    while len(p) >= len(q):
        f = p[0] / q[0]
        out.append(f)
        p = [a - f * b for a, b in zip(p, q + [Q(0)] * (len(p) - len(q)))][1:]
    while p and p[0] == 0:
        p = p[1:]
    return out, p


def deriv(p):
    n = len(p) - 1
    return [c * (n - i) for i, c in enumerate(p[:-1])]


def sturm_count(p, a, b):
    """Number of distinct real roots of p in (a, b], for p(a) != 0, p(b) != 0 (Sturm)."""
    seq = [p, deriv(p)]
    while len(seq[-1]) > 1:
        _, r = pdiv(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-c for c in r])

    def changes(x):
        vals = [peval(s, x) for s in seq if s]
        vals = [v for v in vals if v != 0]
        return sum(1 for u, v in zip(vals, vals[1:]) if (u < 0) != (v < 0))
    assert peval(p, a) != 0 and peval(p, b) != 0
    return changes(a) - changes(b)


def divisors(n):
    n = abs(n)
    return [k for k in range(1, n + 1) if n % k == 0]


def largest_eigenvalue(M):
    """Exact largest eigenvalue of a rational symmetric PSD matrix with a rational largest root."""
    p = charpoly(M)
    L = 1
    for c in p:
        L = L * c.denominator // math.gcd(L, c.denominator)
    ip = [int(c * L) for c in p]
    while ip[-1] == 0:  # remove factors x
        ip = ip[:-1]
    cands = {Q(0)} if len(ip) < len(p) else set()
    for a in divisors(ip[-1]):
        for b in divisors(ip[0]):
            for sg in (1, -1):
                r = Q(sg * a, b)
                if peval(p, r) == 0:
                    cands.add(r)
    lam = max(cands)
    q = p
    mult = 0
    while peval(q, lam) == 0:
        q, rem = pdiv(q, [Q(1), -lam])
        assert not rem
        mult += 1
    U = 1 + max(abs(c) for c in p[1:]) if len(p) > 1 else Q(1)
    U = Q(U) + 1
    above = 0 if len(q) == 1 else sturm_count(q, lam, U)
    assert above == 0, "a root above the largest rational root"
    return lam, mult, p


# ------------------------------------------------------------------ general sign of D
def sign_D(lhs, terms, base):
    merged = {}
    for c, x in terms:
        merged[x] = merged.get(x, Q(0)) + c
    terms = [(c, x) for x, c in merged.items() if c != 0 and x != 1]
    N = 1
    for c, _ in terms:
        N = N * c.denominator // math.gcd(N, c.denominator)
    R = Q(1)
    for c, x in terms:
        R *= x ** int(c * N)
    if base == "log2":
        p, q = lhs.numerator, lhs.denominator
        w = Q(2) ** (-N * p) * R ** (4 * q)
        sg = (w > 1) - (w < 1)
        fact = "none (exact: 2^(%d) * (%s)^%d %s 1)" % (-N * p, R, 4 * q, "<" if w < 1 else (">" if w > 1 else "="))
    else:
        sg, fact = compare_ln(R, N * lhs / 4)
    return ("fails" if sg < 0 else ("holds-equal" if sg == 0 else "holds-strict")), N, R, fact


def gain_is(N, R, c, y):
    """N*G = ln R ; is G = c ln y ?  <=>  R^den(c) = y^(N num(c))."""
    c = Q(c)
    return R ** c.denominator == Q(y) ** (N * c.numerator)


def op_decide(ch, rho, rd, base):
    dens, _void, ent = READ[rd]
    n, m = ch.n, ch.m
    s = Q(1) if dens == "Tr" else Q(n)
    th_n = Q(1) if ent == "Tr" else Q(1, n)
    th_m = Q(1) if ent == "Tr" else Q(1, m)
    assert is_diag(rho) and sum(rho[i][i] for i in range(n)) == 1
    phi = [[s * v for v in row] for row in rho]
    M = [[Q(0)] * m for _ in range(m)]
    for i in range(n):
        for k in range(n):
            pr = phi[i][i] * phi[k][k]
            if pr:
                r = qsqrt(pr)
                P = mmul(transpose(ch.img[(i, i)]), ch.img[(k, k)])
                M = [[a + r * b for a, b in zip(ra, rb)] for ra, rb in zip(M, P)]
    hs2 = sum(M[i][i] for i in range(m))
    rk = rank(M)
    assert psd(M)
    op2, mult, _ = largest_eigenvalue(M)
    lhs = 1 - op2
    Tphi = ch.apply(phi)
    terms = entropy_terms(Tphi, th_m) + [(-c, x) for c, x in entropy_terms(phi, th_n)]
    dec, N, R, fact = sign_D(lhs, terms, base)
    return lhs, op2, mult, rk, hs2, N, R, dec, fact


def main():
    banner()
    print()
    good_all = True
    facts = set()

    # ---------------------------------------------------------------- N1
    print("N1 (Remark 3.2, OZ2-13): T : M_3 -> M_2, T(X) = Tr(X) E_00; phi = 3 E_00; reading R6.")
    t1 = Chan("Tr(X) E_00, M_3 -> M_2", 3, 2, lambda i, j: [[d(i, j), Q(0)], [Q(0), Q(0)]])
    cp, trp, tap = psd(t1.choi()), t1.trace_pres(), t1.tau_pres()
    print("  Choi 6x6 PSD (CP)=%s; Tr-preserving=%s; tau-preserving=%s" % (cp, trp, tap))
    good_all &= cp and trp and not tap
    rho1 = [[Q(1), Q(0), Q(0)], [Q(0)] * 3, [Q(0)] * 3]
    for base in ("ln", "log2"):
        lhs, N, R, dec, fact = decide(t1, rho1, "R6", base)
        claim = "fails" if base == "ln" else None
        vals = lhs == -2 and gain_is(N, R, Q(-1, 2), 3)
        ok = vals and (claim is None or dec == claim)
        good_all &= ok
        print("  R6-%-4s LHS=%s N=%d R=%s (N*G = ln R; G = -(1/2) ln 3: %s) -> %s (claimed %s) fact: %s%s"
              % (base, lhs, N, R, gain_is(N, R, Q(-1, 2), 3), dec, claim or "none: supplementary", fact,
                 "" if ok else "  <-- MISMATCH"))
        print("DECISION N1-R6-%s:M3toM2 %s" % (base, dec))
        if not fact.startswith("none"):
            facts.add(fact.split("  [")[0])
    print()

    # ---------------------------------------------------------------- N2 (i)
    print("N2 (Prop. 7.2, OZ2-12), spectral norm. (i) T(X) = Tr(X) P_2/2 on M_3, phi = s I_3/3.")
    t2 = Chan("Tr(X) P_2/2 on M_3", 3, 3,
              lambda i, j: [[d(i, j) * d(a, b) * (Q(1, 2) if a < 2 else Q(0)) for b in range(3)] for a in range(3)])
    cp, trp, tap = psd(t2.choi()), t2.trace_pres(), t2.tau_pres()
    print("  Choi 9x9 PSD (CP)=%s; Tr-preserving=%s; tau-preserving=%s" % (cp, trp, tap))
    good_all &= cp and trp and tap
    rho2 = [[Q(1, 3) * d(i, j) for j in range(3)] for i in range(3)]
    neg = {}
    for rd in READ:
        dens, _, ent = READ[rd]
        for base in ("ln", "log2"):
            lhs, op2, mult, rk, hs2, N, R, dec, fact = op_decide(t2, rho2, rd, base)
            claimed = dens == "tau" and ent == "tau"
            claim = "fails" if claimed else None
            vals = (op2 == Q(9, 4) and lhs == Q(-5, 4) and gain_is(N, R, -1, Q(3, 2))) if claimed else True
            ok = vals and (claim is None or dec == claim)
            good_all &= ok
            print("  %s-%-4s (dens %-3s ent %-3s) M rank %d, lambda_max=%s (mult %d), LHS=%-5s N=%d R=%-6s -> %-12s (claimed %s) fact: %s%s%s"
                  % (rd, base, dens, ent, rk, op2, mult, lhs, N, R, dec, claim or "none: supplementary", fact,
                     "  [exact op2=9/4, LHS=-5/4, G=-ln(3/2): True]" if claimed and vals else "",
                     "" if ok else "  <-- MISMATCH"))
            print("DECISION N2op-%s-%s:replP2_M3 %s" % (rd, base, dec))
            if dec == "fails":
                neg.setdefault((rd, base), []).append("replP2_M3")
            if not fact.startswith("none"):
                facts.add(fact.split("  [")[0])
    print()

    # ---------------------------------------------------------------- N2 (ii)
    print("N2 (ii) repl on M_2 at phi = s I_2/2: rank one, op^2 = 2s, equal to the kappa=1 reading.")
    t3 = Chan("Tr(X)|0><0| on M_2", 2, 2, lambda i, j: [[d(i, j), Q(0)], [Q(0), Q(0)]])
    good_all &= psd(t3.choi()) and t3.trace_pres()
    rho3 = [[Q(1, 2) * d(i, j) for j in range(2)] for i in range(2)]
    kap1 = {("Tr", "Tr"): "R1", ("Tr", "tau"): "R2", ("tau", "Tr"): "R5", ("tau", "tau"): "R6"}
    for rd in READ:
        dens, _, ent = READ[rd]
        s = 1 if dens == "Tr" else 2
        for base in ("ln", "log2"):
            lhs, op2, mult, rk, hs2, N, R, dec, fact = op_decide(t3, rho3, rd, base)
            ref = kap1[(dens, ent)]
            lhs_k, N_k, R_k, dec_k, _ = decide(t3, rho3, ref, base)
            same = lhs == lhs_k and R ** N_k == R_k ** N and dec == dec_k
            claim = "holds-strict" if (dens, ent, base) == ("tau", "tau", "ln") else "fails"
            ok = rk == 1 and op2 == 2 * s and op2 == hs2 and same and dec == claim
            good_all &= ok
            print("  %s-%-4s s=%d rank=%d lambda_max=%s HS^2=%s LHS=%-3s N=%d R=%-4s same as %s-%s: %s -> %-12s (claimed %s) fact: %s%s"
                  % (rd, base, s, rk, op2, hs2, lhs, N, R, ref, base, same, dec, claim, fact,
                     "" if ok else "  <-- MISMATCH"))
            print("DECISION N2op-%s-%s:repl %s" % (rd, base, dec))
            if dec == "fails":
                neg.setdefault((rd, base), []).append("repl")
            if not fact.startswith("none"):
                facts.add(fact.split("  [")[0])
    print()
    print("Answer under each spectral-norm reading (square CPTP witness with D < 0):")
    for rd in READ:
        for base in ("ln", "log2"):
            ws = neg.get((rd, base), [])
            good_all &= bool(ws)
            print("  op-%s-%s: %s" % (rd, base, "NEGATIVE, witnesses " + ", ".join(ws) if ws else "NO WITNESS"))
    print()
    print("Exact base-2 fact for N2 (i), tau/tau: 3^16 > 2^21: %s (%d vs %d)" % (3 ** 16 > 2 ** 21, 3 ** 16, 2 ** 21))
    good_all &= 3 ** 16 > 2 ** 21
    print("Transcendental facts used (natural-log items only):")
    for f in sorted(facts):
        print("  " + f)
    print()
    print("PASS" if good_all else "FAIL")
    return 0 if good_all else 1


if __name__ == "__main__":
    sys.exit(main())
