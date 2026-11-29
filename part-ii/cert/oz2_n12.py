#!/usr/bin/env python3
"""OZ2 items N1, N2 (PROOF.md section 9 at commit 2ca1294; ledger OZ2-13, OZ2-12): implementation A
(python-flint). Uses the helpers of oz2_p1.py (same implementation A); shares no code with B.

N1 (PROOF.md Remark 3.2, OZ2-13). T : M_3 -> M_2, T(X) = Tr(X) E_00, Kraus operators E_0j (2x3 matrix
   units), phi = 3 E_00 in M_3 (tau_3(phi) = 1), reading R6 (tau-density, Tr-norm, tau-entropy).
   Claimed: Tr-preserving yes, tau-preserving no; LHS = -2, G = -(1/2) ln 3, D = 2 - 2 ln 3 < 0 (natural
   log). The base-2 value under R6 is printed as a supplementary decision (no claim in PROOF.md).

N2 (PROOF.md Proposition 7.2, OZ2-12). ||.||_2 read as the spectral norm ||Y||_op (largest singular
   value): LHS = 1 - ||T(phi^{1/2})||_op^2; density and entropy keep their two normalizations, so the
   norm component of R1..R8 is void and R1=R3, R2=R4, R5=R7, R6=R8 (= N(Tr,Tr), N(Tr,tau), N(tau,Tr),
   N(tau,tau)). Decided for all 16 (R_j, b) at two square witnesses:
   (i)  T(X) = Tr(X) P_2/2 on M_3 (P_2 = diag(1,1,0)), Kraus sqrt(1/2) E_aj (a in {0,1}, j in {0,1,2}),
        phi = s I_3/3 (s = 1 Tr-density, s = 3 tau-density). Claimed (tau-density, tau-entropy, i.e.
        R6/R8): ||T(phi^{1/2})||_op^2 = 9/4, LHS = -5/4, G = -ln(3/2), fails in both bases. Other
        normalizations: supplementary (no claim in PROOF.md).
   (ii) repl T(X) = Tr(X)|0><0| on M_2 at phi = s I_2/2, s = 1, 2: T(phi^{1/2}) has rank one,
        ||T(phi^{1/2})||_op^2 = 2s, and LHS, G equal those of the kappa = 1 reading with the same
        density and entropy (R1, R2, R5, R6). Claimed decisions (Table A): fails except
        N(tau,tau)-ln = R6/R8-ln, holds-strict.

Method A for the spectral norm: phi is checked flat (rho^2 = lam rho), so phi^{1/2} = phi/sqrt(mu) and
Y^T Y = T(phi)^T T(phi)/mu exactly (Y = T(phi^{1/2}) is real); ||Y||_op^2 = largest eigenvalue of Y^T Y,
from the exact factorisation of its characteristic polynomial over Q (all roots must be rational).
Consistency: with Ys computed at definition level (entrywise Arb square roots of the diagonal phi) and
M = Ys^T Ys, the Arb bracket (Tr(M^64)/m)^(1/64) <= lambda_max <= Tr(M^64)^(1/64) must contain the exact
value, and the Arb characteristic polynomial of M must contain 0 there.
Entropy forms and the sign decision as in oz2_p1.py. No floats in any decision.
Exit 0 iff every item is decided and every claimed decision / exact value equals PROOF.md.
"""
import hashlib
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone

import flint
from flint import arb, arb_mat, ctx, fmpq, fmpq_mat

from oz2_p1 import (BASES, READINGS, Channel, add_form, diag, entropy_form, evaluate, form_str,
                    rational_spectrum, replacement, scal, trace, unit)

ctx.prec = 256
ONE = fmpq(1)


def header():
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        commit = subprocess.run(["git", "-C", here, "rev-parse", "HEAD"], capture_output=True,
                                text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", here, "status", "--porcelain", "--", "."],
                               capture_output=True, text=True, check=True).stdout.strip()
        commit += " (cert/ has uncommitted files)" if dirty else " (cert/ clean)"
    except Exception as exc:
        commit = "unknown (%s)" % exc
    shas = []
    for f in ("oz2_n12.py", "oz2_p1.py"):
        with open(os.path.join(here, f), "rb") as fh:
            shas.append("%s sha256 %s" % (f, hashlib.sha256(fh.read()).hexdigest()))
    print("command : python " + " ".join([os.path.basename(__file__)] + sys.argv[1:]))
    print("date    : " + datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    print("commit  : " + commit)
    print("script  : " + "; ".join(shas))
    print("python  : " + sys.version.replace("\n", " "))
    print("flint   : python-flint %s, Arb precision %d bits" % (flint.__version__, ctx.prec))
    print("platform: " + platform.platform())


def decide(lhs, F, base):
    """D = -lhs + 4 F / ln b; exact when F = 0 or (b = 2 and F = c ln 2), else Arb ball."""
    if not F:
        De = -lhs
    elif base == "log2" and set(F) == {2}:
        De = -lhs + 4 * F[2]
    else:
        De = None
    lnb = arb(1) if base == "ln" else arb(2).log()
    Da = arb(-lhs) + 4 * sum((arb(c) * arb(p).log() for p, c in F.items()), arb(0)) / lnb
    if De is not None:
        assert Da.contains(arb(De))
        return ("fails" if De < 0 else ("holds-equal" if De == 0 else "holds-strict")), "exact D = %s" % De
    dec = "fails" if Da < 0 else ("holds-strict" if Da > 0 else "UNDECIDED")
    return dec, "Arb ball D in %s" % Da.str(12, radius=True)


def D_str(lhs, F, base):
    lnb = "" if base == "ln" else " / ln 2"
    return "%s + 4*(%s)%s" % (-lhs, form_str(F), lnb)


def op_evaluate(T, rho, reading, base):
    """Spectral-norm reading: returns lhs, op2, rank(Y), x2_Tr, F, decision, how."""
    dens, _norm_void, ent = READINGS[reading]
    n, m = T.n, T.m
    assert trace(rho) == 1
    s = ONE if dens == "Tr" else fmpq(n)
    th_in = ONE if ent == "Tr" else fmpq(1, n)
    th_out = ONE if ent == "Tr" else fmpq(1, m)
    phi = scal(s, rho)
    lam = trace(rho * rho)
    assert rho * rho == scal(lam, rho), "input not flat"
    mu = s * lam
    Tphi = T(phi)
    YtY = scal(1 / mu, Tphi.transpose() * Tphi)
    spec = rational_spectrum(YtY)
    op2 = max(spec)
    rankY = Tphi.rank()  # Y = T(phi)/sqrt(mu)
    x2 = trace(YtY)  # Hilbert-Schmidt (Tr) norm squared
    # definition-level Arb consistency
    assert all(phi[i, j] == 0 for i in range(n) for j in range(n) if i != j)
    sq = arb_mat(n, n)
    for i in range(n):
        sq[i, i] = arb(phi[i, i]).sqrt()
    Ys = T.arb_apply(sq)
    # For PSD M = Ys^T Ys of size m: lambda_max^k <= Tr(M^k) <= m lambda_max^k, so
    # (Tr(M^k)/m)^(1/k) <= lambda_max <= Tr(M^k)^(1/k). Both Arb bounds must bracket op2 (k = 64);
    # and the Arb characteristic polynomial of M must contain 0 at op2.
    Ma = Ys.transpose() * Ys
    Mk = Ma
    for _ in range(6):
        Mk = Mk * Mk
    trk = sum((Mk[i, i] for i in range(m)), arb(0))
    up = trk ** (arb(1) / 64)
    lo = (trk / m) ** (arb(1) / 64)
    assert not (lo > arb(op2)) and not (up < arb(op2)), "Arb power-trace bracket misses op2"
    assert Ma.charpoly()(arb(op2)).contains(0), "Arb charpoly does not vanish at op2"
    lhs = 1 - op2
    F = {}
    add_form(F, entropy_form(Tphi, th_out), ONE)
    add_form(F, entropy_form(phi, th_in), -ONE)
    F = {p: c for p, c in F.items() if c != 0}
    dec, how = decide(lhs, F, base)
    return lhs, op2, rankY, x2, F, dec, how


def main():
    header()
    print()
    ok = True

    # ---------------------------------------------------------------- N1
    print("N1 (Remark 3.2, OZ2-13): T : M_3 -> M_2, T(X) = Tr(X) E_00; phi = 3 E_00; reading R6.")
    T1 = Channel("N1", 3, 2, [(ONE, unit(2, 3, 0, j)) for j in range(3)])
    defn = all(T1(unit(3, 3, i, j)) == (unit(2, 2, 0, 0) if i == j else fmpq_mat(2, 2))
               for i in range(3) for j in range(3))
    trp, taup = T1.tr_preserving(), T1.tau_preserving()
    print("  T(E_ij) = delta_ij E_00 for all 9 units: %s; CP: Kraus form (by construction); "
          "Tr-preserving=%s; tau-preserving=%s" % (defn, trp, taup))
    ok &= defn and trp and not taup
    rho1 = diag([1, 0, 0])
    phi1 = scal(fmpq(3), rho1)
    print("  phi = 3 E_00: tau_3(phi) = %s, Tr(phi) = %s" % (trace(phi1) / 3, trace(phi1)))
    ok &= trace(phi1) == 3
    for b in BASES:
        lhs, F, De, Da, dec, how = evaluate(T1, rho1, "R6", b)
        claim = "fails" if b == "ln" else None
        vals = (lhs == -2 and F == {3: fmpq(-1, 2)})
        good = vals and dec != "UNDECIDED" and (claim is None or dec == claim)
        ok &= good
        print("  R6-%-4s LHS=%s  G=%s  D=%s  -> %s (claimed %s) [%s]  exact LHS=-2, G=-(1/2)ln3: %s%s"
              % (b, lhs, form_str(F), D_str(lhs, F, b), dec, claim or "none: supplementary", how, vals,
                 "" if good else "   <-- MISMATCH"))
        print("DECISION N1-R6-%s:M3toM2 %s" % (b, dec))
    print()

    # ---------------------------------------------------------------- N2 (i)
    print("N2 (Prop. 7.2, OZ2-12), spectral norm. (i) T(X) = Tr(X) P_2/2 on M_3, phi = s I_3/3.")
    half = fmpq(1, 2)
    T2 = Channel("replP2", 3, 3, [(half, unit(3, 3, a, j)) for a in (0, 1) for j in range(3)])
    omega = diag([half, half, 0])
    defn = all(T2(unit(3, 3, i, j)) == (omega if i == j else fmpq_mat(3, 3))
               for i in range(3) for j in range(3))
    trp = T2.tr_preserving()
    print("  T(E_ij) = delta_ij P_2/2 for all 9 units: %s; CP: Kraus form; Tr-preserving=%s" % (defn, trp))
    ok &= defn and trp
    rho2 = diag([fmpq(1, 3)] * 3)
    neg = {}
    for r in READINGS:
        dens, _, ent = READINGS[r]
        for b in BASES:
            lhs, op2, rk, x2, F, dec, how = op_evaluate(T2, rho2, r, b)
            claimed = dens == "tau" and ent == "tau"
            claim = "fails" if claimed else None
            if claimed:
                vals = (op2 == fmpq(9, 4) and lhs == fmpq(-5, 4) and F == {2: ONE, 3: -ONE})
            else:
                vals = True
            good = vals and dec != "UNDECIDED" and (claim is None or dec == claim)
            ok &= good
            print("  %s-%-4s (dens %-3s ent %-3s) ||Y||_op^2=%-4s LHS=%-5s G=%-22s -> %-12s (claimed %s) [%s]%s%s"
                  % (r, b, dens, ent, op2, lhs, form_str(F), dec, claim or "none: supplementary", how,
                     "  exact op2=9/4, LHS=-5/4, G=ln2-ln3: True" if claimed and vals else "",
                     "" if good else "   <-- MISMATCH"))
            print("DECISION N2op-%s-%s:replP2_M3 %s" % (r, b, dec))
            if dec == "fails":
                neg.setdefault((r, b), []).append("replP2_M3")
    print()

    # ---------------------------------------------------------------- N2 (ii)
    print("N2 (ii) repl on M_2 at phi = s I_2/2: rank one, op^2 = 2s, equal to the kappa=1 reading.")
    T3 = replacement()
    rho3 = diag([half, half])
    kappa1 = {("Tr", "Tr"): "R1", ("Tr", "tau"): "R2", ("tau", "Tr"): "R5", ("tau", "tau"): "R6"}
    for r in READINGS:
        dens, _, ent = READINGS[r]
        s = 1 if dens == "Tr" else 2
        for b in BASES:
            lhs, op2, rk, x2, F, dec, how = op_evaluate(T3, rho3, r, b)
            ref = kappa1[(dens, ent)]
            lhs_k, F_k, _, _, dec_k, _ = evaluate(T3, rho3, ref, b)
            claim = "holds-strict" if (dens, ent, b) == ("tau", "tau", "ln") else "fails"
            vals = rk == 1 and op2 == 2 * s and op2 == x2 and lhs == lhs_k and F == F_k and dec == dec_k
            good = vals and dec == claim
            ok &= good
            print("  %s-%-4s s=%d rank(Y)=%d ||Y||_op^2=%s ||Y||_HS^2=%s LHS=%-3s G=%-14s = %s-%s? %s -> %-12s (claimed %s) [%s]%s"
                  % (r, b, s, rk, op2, x2, lhs, form_str(F), ref, b, lhs == lhs_k and F == F_k, dec, claim, how,
                     "" if good else "   <-- MISMATCH"))
            print("DECISION N2op-%s-%s:repl %s" % (r, b, dec))
            if dec == "fails":
                neg.setdefault((r, b), []).append("repl")
    print()
    print("Verdict per spectral-norm reading (a square CPTP witness with D < 0):")
    for r in READINGS:
        for b in BASES:
            w = neg.get((r, b), [])
            ok &= bool(w)
            print("  op-%s-%s: %s" % (r, b, ("NEGATIVE (witness: %s)" % ", ".join(w)) if w else "NO WITNESS"))
    print()
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
