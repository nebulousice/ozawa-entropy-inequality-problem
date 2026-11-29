#!/usr/bin/env python3
"""OZ2-P1 primary certificate (implementation A): python-flint.

Target: Ozawa's question (ii), Oberwolfach Report 22/2018, Problem (5), taken exactly as printed:
    Let T be a CPTP map. Is it true that
        1 - ||T(phi^{1/2})||_2^2 <= 4 (H(T(phi)) - H(phi))
    for every density matrix phi?

For every reading R1..R8 (BRIEF.md 1.2-1.3) and every log base b in {e, 2} this script decides,
rigorously, the sign of  D = RHS - LHS  at each witness, and the unital depolarizing family under R2
(ledger OZ2-6).

Method A (no floats anywhere in the decision path):
  * channels in weighted Kraus form T(X) = sum_k w_k A_k X A_k^T with w_k >= 0 rational and A_k
    rational (complete positivity is then evident); trace preservation sum w_k A_k^T A_k = I checked
    exactly in fmpq_mat; unitality checked exactly where claimed;
  * the input rho is checked to be flat (rho^2 = lambda rho, exact), so phi = s rho = mu P and
    phi^{1/2} = phi / sqrt(mu); hence ||T(phi^{1/2})||_2^2 = Tr(T(phi)^T T(phi)) / mu exactly;
  * spectra by exact factorisation of the characteristic polynomial over Q (fmpq_poly.factor);
    every root must be rational, else the item is reported not certifiable;
  * entropies as exact Q-linear forms in ln p (p prime), from the prime factorisation of each
    eigenvalue (fmpz.factor); 0 ln 0 = 0 exactly;
  * D = -LHS + (4 / ln b) * F with F = sum c_p ln p. If F = 0, or b = 2 and F = c_2 ln 2, D is an
    exact rational. Otherwise D is enclosed in an Arb ball (256-bit) and its sign is decided only
    if the ball excludes 0.
  * a definition-level Arb enclosure of ||T(phi^{1/2})||_2^2 (entrywise Arb square roots of the
    diagonal phi, Kraus action in arb_mat) must contain the exact rational value (consistency only).
Exit status 0 iff every item is decided and every decision equals the claim of BRIEF.md 1.3 / OZ2-6.
"""
import hashlib
import os
import platform
import subprocess
import sys
from datetime import datetime, timezone

import flint
from flint import arb, arb_mat, ctx, fmpq, fmpq_mat, fmpz

ctx.prec = 256
ONE = fmpq(1)


# ------------------------------------------------------------------ header
def header():
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        commit = subprocess.run(["git", "-C", here, "rev-parse", "HEAD"], capture_output=True,
                                text=True, check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", here, "status", "--porcelain", "--", "."],
                               capture_output=True, text=True, check=True).stdout.strip()
        commit += " (cert/ has uncommitted files)" if dirty else " (cert/ clean)"
    except Exception as exc:  # no git: still run
        commit = "unknown (%s)" % exc
    with open(os.path.abspath(__file__), "rb") as fh:
        sha = hashlib.sha256(fh.read()).hexdigest()
    print("command : python " + " ".join([os.path.basename(__file__)] + sys.argv[1:]))
    print("date    : " + datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
    print("commit  : " + commit)
    print("script  : %s sha256 %s" % (os.path.basename(__file__), sha))
    print("python  : " + sys.version.replace("\n", " "))
    print("flint   : python-flint %s, Arb precision %d bits" % (flint.__version__, ctx.prec))
    print("platform: " + platform.platform())


# ------------------------------------------------------------------ exact matrix helpers
def eye(n):
    m = fmpq_mat(n, n)
    for i in range(n):
        m[i, i] = 1
    return m


def unit(m, n, i, j):
    e = fmpq_mat(m, n)
    e[i, j] = 1
    return e


def diag(entries):
    n = len(entries)
    m = fmpq_mat(n, n)
    for i, x in enumerate(entries):
        m[i, i] = fmpq(x)
    return m


def trace(X):
    return sum((X[i, i] for i in range(X.nrows())), fmpq(0))


def scal(c, X):
    Y = fmpq_mat(X.nrows(), X.ncols())
    for i in range(X.nrows()):
        for j in range(X.ncols()):
            Y[i, j] = c * X[i, j]
    return Y


class Channel:
    """T(X) = sum_k w_k A_k X A_k^T, w_k >= 0 rational, A_k rational m x n (so T is CP)."""

    def __init__(self, name, n, m, terms):
        self.name, self.n, self.m, self.terms = name, n, m, terms
        for w, A in terms:
            assert w >= 0 and A.nrows() == m and A.ncols() == n

    def __call__(self, X):
        out = fmpq_mat(self.m, self.m)
        for w, A in self.terms:
            out = out + scal(w, A * X * A.transpose())
        return out

    def tr_preserving(self):  # sum w A^T A == I_n
        s = fmpq_mat(self.n, self.n)
        for w, A in self.terms:
            s = s + scal(w, A.transpose() * A)
        return s == eye(self.n)

    def tau_preserving(self):  # tau_m(T X) = tau_n(X)  <=>  sum w A^T A == (m/n) I_n
        s = fmpq_mat(self.n, self.n)
        for w, A in self.terms:
            s = s + scal(w, A.transpose() * A)
        return s == scal(fmpq(self.m, self.n), eye(self.n))

    def unital(self):
        return self(eye(self.n)) == eye(self.m)

    def arb_apply(self, Xa):
        out = arb_mat(self.m, self.m)
        for w, A in self.terms:
            Aa = arb_mat(A)
            out = out + arb(w) * (Aa * Xa * Aa.transpose())
        return out


def id_channel(n):
    return Channel("id_M%d" % n, n, n, [(ONE, eye(n))])


def replacement():  # T(X) = Tr(X)|0><0| on M_2, Kraus |0><0|, |0><1|
    return Channel("repl", 2, 2, [(ONE, unit(2, 2, 0, 0)), (ONE, unit(2, 2, 0, 1))])


def trace_functional():  # Tr : M_2 -> C
    return Channel("Tr", 2, 1, [(ONE, unit(1, 2, 0, 0)), (ONE, unit(1, 2, 0, 1))])


def tau2_functional():  # X -> Tr(X)/2 : M_2 -> C
    h = fmpq(1, 2)
    return Channel("tau2", 2, 1, [(h, unit(1, 2, 0, 0)), (h, unit(1, 2, 0, 1))])


def depolarizing(d):  # T(X) = Tr(X) I/d = (1/d) sum_ij E_ij X E_ji
    return Channel("depol_d%d" % d, d, d,
                   [(fmpq(1, d), unit(d, d, i, j)) for i in range(d) for j in range(d)])


# ------------------------------------------------------------------ spectra and entropy forms
def rational_spectrum(X):
    """Exact spectrum of a rational symmetric matrix with rational eigenvalues, as {lambda: mult}."""
    assert X == X.transpose(), "not symmetric"
    content, factors = X.charpoly().factor()
    spec = {}
    for f, e in factors:
        if f.degree() != 1:
            raise ValueError("irrational eigenvalue (factor %s): not certifiable by A" % f)
        root = -fmpq(f[0]) / fmpq(f[1])
        spec[root] = spec.get(root, 0) + e
    assert sum(spec.values()) == X.nrows()
    return spec


def ln_form(q):
    """ln q for rational q > 0 as {prime: integer exponent}."""
    assert q > 0
    form = {}
    for p, e in fmpz(q.p).factor():
        form[int(p)] = form.get(int(p), 0) + int(e)
    for p, e in fmpz(q.q).factor():
        form[int(p)] = form.get(int(p), 0) - int(e)
    return form


def add_form(acc, form, c):
    for p, e in form.items():
        acc[p] = acc.get(p, fmpq(0)) + c * e
    return acc


def entropy_form(X, theta):
    """H_theta(X) = -theta * sum lambda ln lambda, as {prime: rational coefficient}."""
    spec = rational_spectrum(X)
    acc = {}
    for lam, mult in spec.items():
        if lam < 0:
            raise ValueError("negative eigenvalue")
        if lam == 0:
            continue  # 0 ln 0 = 0
        add_form(acc, ln_form(lam), -theta * lam * mult)
    return {p: c for p, c in acc.items() if c != 0}


def form_str(F):
    if not F:
        return "0"
    return " + ".join("(%s) ln %d" % (c, p) for p, c in sorted(F.items()))


# ------------------------------------------------------------------ readings
READINGS = {  # name: (density, norm, entropy) each 'Tr' or 'tau'
    "R1": ("Tr", "Tr", "Tr"), "R2": ("Tr", "Tr", "tau"), "R3": ("Tr", "tau", "Tr"),
    "R4": ("Tr", "tau", "tau"), "R5": ("tau", "Tr", "Tr"), "R6": ("tau", "Tr", "tau"),
    "R7": ("tau", "tau", "Tr"), "R8": ("tau", "tau", "tau"),
}
BASES = ("ln", "log2")


def evaluate(T, rho, reading, base):
    """Return (lhs, F_gain, D_exact_or_None, D_arb, decision, detail)."""
    dens, norm, ent = READINGS[reading]
    n, m = T.n, T.m
    assert rho.nrows() == n and trace(rho) == 1
    s = ONE if dens == "Tr" else fmpq(n)
    kappa = ONE if norm == "Tr" else fmpq(1, m)
    th_in = ONE if ent == "Tr" else fmpq(1, n)
    th_out = ONE if ent == "Tr" else fmpq(1, m)
    phi = scal(s, rho)
    # flatness: rho^2 = lam rho  =>  phi = mu P, phi^{1/2} = phi / sqrt(mu)
    lam = trace(rho * rho)
    assert rho * rho == scal(lam, rho), "input not flat: method A does not apply"
    mu = s * lam
    Tphi = T(phi)
    x2 = trace(Tphi.transpose() * Tphi) / mu  # ||T(phi^{1/2})||_{2,Tr}^2, exact
    # definition-level Arb consistency check (phi diagonal: entrywise square roots)
    assert all(phi[i, j] == 0 for i in range(n) for j in range(n) if i != j)
    sq = arb_mat(n, n)
    for i in range(n):
        sq[i, i] = arb(phi[i, i]).sqrt()
    Ys = T.arb_apply(sq)
    x2_arb = sum((Ys[i, j] * Ys[i, j] for i in range(m) for j in range(m)), arb(0))
    assert x2_arb.contains(arb(x2)), "Arb definition-level norm does not contain exact value"
    lhs = 1 - kappa * x2
    F = {}
    add_form(F, entropy_form(Tphi, th_out), ONE)
    add_form(F, entropy_form(phi, th_in), -ONE)
    F = {p: c for p, c in F.items() if c != 0}
    # D = -lhs + 4 F / ln b
    if not F:
        D_exact = -lhs
    elif base == "log2" and set(F) == {2}:
        D_exact = -lhs + 4 * F[2]
    else:
        D_exact = None
    lnb = arb(1) if base == "ln" else arb(2).log()
    D_arb = arb(-lhs) + 4 * sum((arb(c) * arb(p).log() for p, c in F.items()), arb(0)) / lnb
    if D_exact is not None:
        assert D_arb.contains(arb(D_exact))
        dec = "fails" if D_exact < 0 else ("holds-equal" if D_exact == 0 else "holds-strict")
        how = "exact rational D = %s" % D_exact
    else:
        if D_arb < 0:
            dec = "fails"
        elif D_arb > 0:
            dec = "holds-strict"
        else:
            dec = "UNDECIDED"
        how = "Arb ball D in %s" % D_arb.str(12, radius=True)
    return lhs, F, D_exact, D_arb, dec, how


# ------------------------------------------------------------------ claims (BRIEF.md 1.3, OZ2-6)
def expected(reading, base, wit):
    holds_id = reading not in ("R3", "R4")
    if wit == "id_M2":
        if not holds_id:
            return "fails"
        return "holds-equal" if reading in ("R1", "R2", "R7", "R8") else "holds-strict"
    if wit == "repl":
        return "holds-strict" if (reading, base) == ("R6", "ln") else "fails"
    if wit == "Tr":
        return "fails"
    if wit == "tau2":  # supplementary column (rows.log): fails R1-R4, holds (with equality) R5-R8
        return "fails" if reading in ("R1", "R2", "R3", "R4") else "holds-equal"
    if wit == "id_M1":
        return "holds-equal"
    raise KeyError(wit)


def main():
    header()
    print()
    ok = True
    # channel checks
    chans = {"id_M2": id_channel(2), "repl": replacement(), "Tr": trace_functional(),
             "tau2": tau2_functional(), "id_M1": id_channel(1)}
    print("Channel checks (exact, fmpq_mat). CP: weighted Kraus form with w_k >= 0 (by construction).")
    for key, T in chans.items():
        trp, taup = T.tr_preserving(), T.tau_preserving()
        print("  %-6s M_%d -> M_%d  Tr-preserving=%s  tau-preserving=%s  unital=%s"
              % (key, T.n, T.m, trp, taup, T.unital() if T.n == T.m else "n/a"))
    want = {"id_M2": (True, True), "repl": (True, True), "Tr": (True, False),
            "tau2": (False, True), "id_M1": (True, True)}
    for key, T in chans.items():
        if (T.tr_preserving(), T.tau_preserving()) != want[key]:
            print("  CHECK FAILED: preservation properties of", key)
            ok = False
    print()
    rho = {k: (diag([fmpq(1, 2), fmpq(1, 2)]) if chans[k].n == 2 else diag([1])) for k in chans}
    print("Part 1. All 16 readings x witnesses, d = 2 (phi = s * I/2, s = 1 (Tr-density) or 2 (tau-density));")
    print("        edge case n = m = 1 with phi = 1. D = RHS - LHS; 'fails' means D < 0.")
    print("%-9s %-6s | %-6s | %-34s | %-13s | %-13s | %s" %
          ("reading", "base", "wit", "gain form (natural log)", "decision", "claimed", "how"))
    verdict = {}
    for r in READINGS:
        for b in BASES:
            for key in ("id_M2", "repl", "Tr", "tau2", "id_M1"):
                lhs, F, De, Da, dec, how = evaluate(chans[key], rho[key], r, b)
                exp = expected(r, b, key)
                good = dec == exp
                ok = ok and good
                print("%-9s %-6s | %-6s | LHS=%-5s gain=%-22s | %-13s | %-13s | %s%s" %
                      (r, b, key, lhs, form_str(F), dec, exp, how, "" if good else "   <-- MISMATCH"))
                print("DECISION %s-%s:%s %s" % (r, b, key, dec))
                if key in ("repl", "Tr") and dec == "fails":
                    verdict.setdefault((r, b), []).append(key)
    print()
    print("Verdict on the printed question per reading (a CPTP witness with D < 0 among repl, Tr):")
    for r in READINGS:
        for b in BASES:
            w = verdict.get((r, b), [])
            note = ""
            if w == ["Tr"]:
                note = ("  [only Tr: M_2 -> C, which is Tr-preserving but not tau-preserving: this verdict needs"
                        " the Tr-preserving meaning of 'TP' for n != m; square maps give no witness here]")
            print("  %s-%s: %s%s" % (r, b, ("NEGATIVE (witness: %s)" % ", ".join(w)) if w else "no witness here", note))
            ok = ok and bool(w)
    print()
    print("Part 2. OZ2-6: reading R2 (Tr-density, Tr-norm, tau-entropy), completely depolarizing channel")
    print("        T(X) = Tr(X) I/d (unital), phi = P_(d-1)/(d-1), P_(d-1) = diag(1,...,1,0).")
    for d in range(2, 13):
        T = depolarizing(d)
        assert T.tr_preserving() and T.unital()
        rho_d = diag([fmpq(1, d - 1)] * (d - 1) + [0])
        for b in BASES:
            lhs, F, De, Da, dec, how = evaluate(T, rho_d, "R2", b)
            thr = 5 if b == "ln" else 7
            exp = "fails" if d >= thr else "holds-strict"
            good = (dec == exp) and lhs == fmpq(1, d)
            ok = ok and good
            print("  d=%-2d %-5s LHS=%-5s gain=%-40s %-13s claimed %-13s %s%s" %
                  (d, b, lhs, form_str(F), dec, exp, how, "" if good else "   <-- MISMATCH"))
            print("DECISION R2-%s:depol-d%d %s" % (b, d, dec))
    print("  (For every d >= 5 (ln) resp. d >= 7 (log2) failure follows from the decided cases: see CERT.md;")
    print("   the condition is 4 ln(d/(d-1)) < ln b and d/(d-1) decreases in d.)")
    print()
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
