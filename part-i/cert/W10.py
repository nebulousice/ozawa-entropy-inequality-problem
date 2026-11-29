"""W10.py -- primary certificate (Arb) for the base-10 witnesses W10a, W10b, W10c of
ozawa-entropy-variation, PROOF.md section 8.4 (Proposition 8.2, explicit instances in base 10)
and section 11 ("For the certifier").

Base 10 throughout: delta_10 = delta / ln 10, S = rho + sigma, and
    delta(rho, sigma) = H((rho+sigma)/2) - (H(rho) + H(sigma))/2,  H(tau) = -Tr(tau ln tau)
(natural log; quantum Jensen-Shannon divergence).  Statements (PROOF.md section 11):
  W10a  rho = diag(11/20, 9/20), sigma = diag(9/20, 11/20), A = I:
        Q_a = Tr(|rho-sigma| A)^2 - 8 delta_10 Tr(S A^2) > 0.
  W10b  same rho, sigma, A = diag(1/10, -1/10):
        Q_b = Tr((rho-sigma) A)^2 - 8 delta_10 Tr(S A^2) > 0.
  W10c  rho = diag(11/1000, 989/1000), sigma = diag(9/1000, 991/1000), A = diag(1, 0):
        Q_c  = Tr((rho-sigma) A)^2   - 8 delta_10 Tr(S A^2) > 0  and
        Q_c' = Tr(|rho-sigma| A)^2   - 8 delta_10 Tr(S A^2) > 0.

Method (python-flint, Arb ball arithmetic, 256 bits).  The matrices are entered as fmpq_mat and
treated as general symmetric 2x2 matrices (diagonality is not used):
  * exact fmpq checks: rho, sigma density matrices (symmetric, trace 1, PSD); A symmetric; A PSD
    where the item says A >= 0 (W10a, W10c);
  * spectral layer: exact trace, determinant, discriminant in fmpq; eigenvalues (t +- sqrt(disc))/2
    as Arb balls; spectral projections; |rho - sigma| = |l+| P+ + |l-| P- as arb_mat;
  * H(M) = sum eta(l_i), eta(x) = -x log x (Arb log); every eigenvalue ball is certified strictly
    positive before log is taken (no eigenvalue here is 0);
  * ln 10 = Arb log(10); delta_10 = delta / ln 10;
  * decision: the Arb ball of each Q is certified > 0 (strict; a ball containing 0 is FAIL).
Also certified: delta > 0; the exact rational values of the left terms and of Tr(S A^2) quoted in
PROOF.md section 11; the hand bounds of section 8.4 (ln 10 > 21/10; quotient
LHS^2 / (delta_10 Tr(S A^2)) >= 4 (1 - t^2) ln 10 resp. 4 ln 10 (1 - s^2)/(1 + 2 alpha), and > 8).

Run:  python W10.py     (exit 0 and final line "PASS" iff everything certifies)
"""
import datetime
import hashlib
import os
import platform
import subprocess
import sys

import flint
from flint import arb, arb_mat, ctx, fmpq, fmpq_mat

sys.stdout.reconfigure(newline="\n")
PREC = 256
ctx.prec = PREC
FAILS = []


def check(name, ok):
    print(("  ok    " if ok else "  FAIL  ") + name)
    if not ok:
        FAILS.append(name)


def header():
    path = os.path.abspath(__file__)
    here = os.path.dirname(path)
    try:
        commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=here, capture_output=True,
                                text=True).stdout.strip()
        dirty = subprocess.run(["git", "status", "--porcelain", "--", os.path.basename(path)],
                               cwd=here, capture_output=True, text=True).stdout.strip()
    except Exception as e:  # pragma: no cover
        commit, dirty = "unavailable (%s)" % e, ""
    raw = open(path, "rb").read()
    lf = raw.replace(b"\r\n", b"\n")
    blob = hashlib.sha1(b"blob %d\0" % len(lf) + lf).hexdigest()
    print("command : python %s" % " ".join([os.path.basename(path)] + sys.argv[1:]))
    print("cwd     : %s" % os.getcwd())
    print("date    : %s" % datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"))
    print("commit  : %s%s" % (commit, ("  (script status: %s)" % dirty) if dirty else ""))
    print("script  : sha256 %s ; sha256 of LF form %s ; git blob of LF form %s"
          % (hashlib.sha256(raw).hexdigest(), hashlib.sha256(lf).hexdigest(), blob))
    print("python  : %s (%s)" % (sys.version.split()[0], platform.platform()))
    print("flint   : python-flint %s, Arb precision %d bits" % (flint.__version__, PREC))
    print()


# ---------------------------------------------------------------- exact layer
def q(a, b=1):
    return fmpq(a, b)


def diag(a, b):
    return fmpq_mat([[a, 0], [0, b]])


def tr_q(M):
    return M[0, 0] + M[1, 1]


def is_sym(M):
    return M[0, 1] == M[1, 0]


def is_psd(M):
    return is_sym(M) and M[0, 0] >= 0 and M[1, 1] >= 0 and M.det() >= 0


def is_density(M):
    return is_psd(M) and tr_q(M) == 1


# ---------------------------------------------------------------- spectral layer (Arb)
ID = arb_mat([[1, 0], [0, 1]])


def spectrum(M):
    """eigenvalue balls and spectral projections of a symmetric 2x2 fmpq matrix."""
    assert is_sym(M)
    t, d = tr_q(M), M.det()
    disc = t * t - 4 * d
    assert disc >= 0
    if disc == 0:
        lam = arb(t) / 2
        return [(lam, ID)]
    r = arb(disc).sqrt()
    lp, lm = (arb(t) + r) / 2, (arb(t) - r) / 2
    gap = lp - lm
    assert gap > 0
    Ma = arb_mat(M)
    Pp = (Ma - ID * lm) * (1 / gap)
    Pm = (Ma - ID * lp) * (-1 / gap)
    return [(lp, Pp), (lm, Pm)]


def mat_fn(M, f):
    out = arb_mat([[0, 0], [0, 0]])
    for lam, P in spectrum(M):
        out = out + P * f(lam)
    return out


def entropy(M):
    """H(M) = sum over eigenvalues (with multiplicity) of -l log l; each l certified > 0."""
    tot = arb(0)
    for lam, P in spectrum(M):
        mult = (P[0, 0] + P[1, 1])  # trace of a projection = multiplicity (ball around an integer)
        assert lam > 0, "eigenvalue not certified positive"
        tot += -mult * lam * lam.log()
    return tot


def tr_a(M):
    return M[0, 0] + M[1, 1]


def item(name, rho, sigma, A, need_psd, lhs_kinds, exact_vals, hand):
    print("%s: rho = diag(%s, %s), sigma = diag(%s, %s), A = [[%s, %s], [%s, %s]]"
          % (name, rho[0, 0], rho[1, 1], sigma[0, 0], sigma[1, 1], A[0, 0], A[0, 1], A[1, 0], A[1, 1]))
    check("%s: rho, sigma density matrices (symmetric, trace 1, PSD; exact)" % name,
          is_density(rho) and is_density(sigma))
    check("%s: A symmetric (exact)" % name, is_sym(A))
    if need_psd:
        check("%s: A >= 0 (exact)" % name, is_psd(A))
    D = rho - sigma
    S = rho + sigma
    omega = S * q(1, 2)
    TSA2 = tr_q(S * A * A)
    check("%s: Tr(S A^2) = %s (exact; PROOF.md value %s)" % (name, TSA2, exact_vals["TSA2"]),
          TSA2 == exact_vals["TSA2"] and TSA2 > 0)
    absD = mat_fn(D, lambda l: abs(l))
    Aa = arb_mat(A)
    lhs = {"Tr((rho-sigma)A)": arb(tr_q(D * A)), "Tr(|rho-sigma|A)": tr_a(absD * Aa)}
    Hw, Hr, Hs = entropy(omega), entropy(rho), entropy(sigma)
    delta = Hw - (Hr + Hs) / 2
    ln10 = arb(10).log()
    d10 = delta / ln10
    print("  H(omega) = %s" % Hw.str(30, radius=True))
    print("  H(rho)   = %s" % Hr.str(30, radius=True))
    print("  H(sigma) = %s" % Hs.str(30, radius=True))
    print("  delta    = %s" % delta.str(30, radius=True))
    print("  delta_10 = %s" % d10.str(30, radius=True))
    check("%s: delta > 0 (Arb, strict)" % name, delta > 0)
    for kind in lhs_kinds:
        L = lhs[kind]
        L2 = L * L
        ex = exact_vals["L2"]
        check("%s: %s^2 = %s: Arb ball contains the exact value and has radius < 2^-200"
              % (name, kind, ex), L2.contains(arb(ex)) and L2.rad() < arb(2) ** -200)
        Qv = L2 - 8 * d10 * arb(TSA2)
        quo = L2 / (d10 * arb(TSA2))
        print("  %s^2 - 8 delta_10 Tr(S A^2) = %s" % (kind, Qv.str(30, radius=True)))
        print("  quotient %s^2 / (delta_10 Tr(S A^2)) = %s" % (kind, quo.str(30, radius=True)))
        check("%s: %s^2 - 8 delta_10 Tr(S A^2) > 0 (Arb ball strictly positive)" % (name, kind), Qv > 0)
        check("%s: quotient > 8 (Arb, strict)" % name, quo > 8)
        check("%s: quotient >= hand bound %s (Arb, strict)" % (name, hand[0]), quo - hand[1] * ln10 > 0)
        check("%s: quotient > rational hand bound %s = %s > 8 (Arb, strict; the rational comparison is exact)"
              % (name, hand[3], hand[2]), quo > arb(hand[2]) and hand[2] > 8)
    # the reformulation printed in PROOF.md section 11:  L2 > (8 Tr(S A^2) / ln 10) delta
    k = 8 * TSA2
    check("%s: section 11 reformulation: %s > (k / ln 10) delta, k = 8 Tr(S A^2) = %s (Arb, strict)"
          % (name, exact_vals["L2"], k),
          arb(exact_vals["L2"]) - arb(k) / ln10 * delta > 0)
    print()


def main():
    header()
    ln10 = arb(10).log()
    print("ln 10 = %s" % ln10.str(30, radius=True))
    check("ln 10 > 21/10 (Arb, strict; hand bound of PROOF.md section 8.4)", ln10 > arb(q(21, 10)))
    print()
    rho1, sig1 = diag(q(11, 20), q(9, 20)), diag(q(9, 20), q(11, 20))
    hand_t = ("4 (1 - t^2) ln 10 = (396/100) ln 10, t = 1/10", arb(q(396, 100)), q(8316, 1000), "8316/1000")
    item("W10a", rho1, sig1, diag(1, 1), True, ["Tr(|rho-sigma|A)"],
         {"TSA2": q(2), "L2": q(1, 25)}, hand_t)
    item("W10b", rho1, sig1, diag(q(1, 10), q(-1, 10)), False, ["Tr((rho-sigma)A)"],
         {"TSA2": q(1, 50), "L2": q(1, 2500)}, hand_t)
    rho3, sig3 = diag(q(11, 1000), q(989, 1000)), diag(q(9, 1000), q(991, 1000))
    hand_s = ("4 ln 10 (1 - s^2)/(1 + 2 alpha) = (396/102) ln 10, s = 1/10, alpha = 1/100",
              arb(q(396, 102)), q(8316, 1020), "8316/1020")
    item("W10c", rho3, sig3, diag(1, 0), True, ["Tr((rho-sigma)A)", "Tr(|rho-sigma|A)"],
         {"TSA2": q(1, 50), "L2": q(1, 250000)}, hand_s)
    # parameters of Proposition 8.2: rho, sigma of W10c are the second witness with s = 1/10, alpha = 1/100
    s, al = q(1, 10), q(1, 100)
    be = 1 - al
    u = al * s / be
    check("W10c: rho = diag(alpha(1+s), beta(1-u)), sigma = diag(alpha(1-s), beta(1+u)), s = 1/10, alpha = 1/100 (exact)",
          rho3 == diag(al * (1 + s), be * (1 - u)) and sig3 == diag(al * (1 - s), be * (1 + u)))
    t = q(1, 10)
    check("W10a/b: rho = diag((1+t)/2, (1-t)/2), sigma = diag((1-t)/2, (1+t)/2), t = 1/10 (exact)",
          rho1 == diag((1 + t) / 2, (1 - t) / 2) and sig1 == diag((1 - t) / 2, (1 + t) / 2))
    print()
    if FAILS:
        print("FAIL: %d check(s) failed: %s" % (len(FAILS), "; ".join(FAILS)))
        sys.exit(1)
    print("PASS: W10 primary certificate (Arb). In base 10, W10a, W10b, W10c (both left terms) are")
    print("      certified strictly positive: (L) and the corrected form with the constant 8 fail.")


if __name__ == "__main__":
    main()
