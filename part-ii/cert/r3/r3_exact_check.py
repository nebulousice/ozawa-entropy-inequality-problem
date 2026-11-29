#!/usr/bin/env python3
"""R3 consolidation: exact check of the integer and rational comparisons behind the
statements of PROOF.md added or changed after review round R3 (2026-11-28).

ONE implementation (Python fractions / integers only, no floats).  This is an exact
check of hand-proof steps, NOT a certificate: no second implementation exists, so
nothing here is `certified`.  The statements it supports stay `proposed`.

Sections
  C  Constants: rational bracket of e from the exponential series; ln 2 bracket
  A  Proposition A-prime item 1 under variant B'' (labels R1, R8; equally R2, R7), fixed d
  B  Proposition 7.2-prime (spectral norm, every base b > 1): closed forms and scalar facts
  D  Added after review round R4 (2026-11-29): the fact e < 3 used for a density matrix of
     infinite entropy (PROOF.md section 2.4 item 4(a))
Each check prints one line "CHECK <id> <statement> : True/False".  Exit 0 iff all True.
"""
import sys
from fractions import Fraction as Q
from math import factorial

ok_all = True


def check(cid, stmt, val):
    global ok_all
    ok_all &= bool(val)
    print(f"CHECK {cid} {stmt} : {bool(val)}")


# ---- C: bracket of e:  sum_{k<=N} 1/k! < e < sum_{k<=N} 1/k! + 1/(N! N)   (N >= 1)
N = 12
S = sum(Q(1, factorial(k)) for k in range(N + 1))
E_LO, E_HI = S, S + Q(1, factorial(N) * N)
check("C1", "e > 8/3 (partial sum to k=3 equals 8/3; later terms positive)",
      sum(Q(1, factorial(k)) for k in range(4)) == Q(8, 3) and E_LO > Q(8, 3))
check("C2", "e < 11/4 (series bracket, N=12)", E_HI < Q(11, 4))
check("C3", "e^2 < 8, so ln2 > 2/3: (11/4)^2 = 121/16 < 8", Q(11, 4) ** 2 < 8)
check("C4", "e^3 > 16, so ln2 < 3/4: (8/3)^3 = 512/27 > 16", Q(8, 3) ** 3 > 16)

# ---- A: B'' on square maps, labels R1, R8 (also R2, R7):  1 - x^2 <= (4/(d ln b)) g
print("# A. Under B'' the inequality on M_d (labels R1, R2, R7, R8) is 1 - x^2 <= (4/(d ln b)) g.")
# A1: the pair of Prop. A' item 1 (Tr(X)E00 at P2/2): x^2 = 2, g = -ln 2.  D = 1 - 4 ln2/(d ln b).
for d in range(2, 9):
    print(f"VALUE A1 d={d} base2 D = 1 - 4/d = {1 - Q(4, d)}")
check("A1.b2.d2", "item-1 pair, base 2, d=2: D = -1 < 0", 1 - Q(4, 2) == -1)
check("A1.b2.d3", "item-1 pair, base 2, d=3: D = -1/3 < 0", 1 - Q(4, 3) == Q(-1, 3))
check("A1.b2.d4", "item-1 pair, base 2, d=4: D = 0 (holds with equality; not a witness)", 1 - Q(4, 4) == 0)
check("A1.b2.d5-8", "item-1 pair, base 2, d=5..8: D = 1 - 4/d > 0", all(1 - Q(4, d) > 0 for d in range(5, 9)))
check("A1.ln.d2", "item-1 pair, ln, d=2: D = 1 - 2 ln2 < 0 iff e < 4 (e < 11/4)", E_HI < 4)
check("A1.ln.d>=3", "item-1 pair, ln, d>=3: D = 1 - (4/d) ln2 > 0, as ln2 < 3/4 <= d/4 (C4)", Q(8, 3) ** 3 > 16)
# A2: pair of Theorem C item 3 (Tr(X) P_{d-1}/(d-1) at I_d/d): 1 - x^2 = -1/(d-1), g = -ln(d/(d-1)).
#     D = 1/(d-1) - (4/(d ln b)) ln(d/(d-1)).
check("A2.ln.d3", "Thm C item 3 pair, ln, d=3: D < 0 iff (3/2)^8 > e^3; (3/2)^8 = 6561/256 > 1331/64 = (11/4)^3 > e^3",
      Q(3, 2) ** 8 == Q(6561, 256) and Q(11, 4) ** 3 == Q(1331, 64) and Q(3, 2) ** 8 > Q(11, 4) ** 3)


def thmC_b2(d):
    # base 2: D < 0 iff (4/d) log2(d/(d-1)) > 1/(d-1) iff (d/(d-1))^(4(d-1)) > 2^d
    return Q(d, d - 1) ** (4 * (d - 1)) > Q(2) ** d


for d in range(2, 9):
    print(f"VALUE A2 d={d} base2 (d/(d-1))^(4(d-1)) = {Q(d, d - 1) ** (4 * (d - 1))} vs 2^d = {2 ** d}: witness={thmC_b2(d)}")
check("A2.b2.d3", "Thm C item 3 pair, base 2, d=3: (3/2)^8 > 2^3", thmC_b2(3))
check("A2.b2.d4", "Thm C item 3 pair, base 2, d=4: (4/3)^12 > 2^4, i.e. (4/3)^3 = 64/27 > 2", thmC_b2(4) and Q(4, 3) ** 3 > 2)
check("A2.b2.d5", "Thm C item 3 pair, base 2, d=5: (5/4)^16 > 2^5, i.e. 5^16 = 152587890625 > 2^37 = 137438953472",
      5 ** 16 == 152587890625 and 2 ** 37 == 137438953472 and 5 ** 16 > 2 ** 37 and thmC_b2(5))
check("A2.b2.d6", "Thm C item 3 pair, base 2, d=6: (6/5)^20 < 2^6, so this pair is not a witness at d=6", not thmC_b2(6))
check("A3.ln.d4", "ln, d=4: coefficient 4/(d ln e) = 4/4 = 1 (the inequality is Theorem B)", Q(4, 4) == 1)
check("A4.ln", "Prop 4.1, ln: (5/4)^4 = 625/256 < 8/3 < e < 11/4 < 256/81 = (4/3)^4",
      Q(5, 4) ** 4 < Q(8, 3) and Q(11, 4) < Q(4, 3) ** 4)
check("A4.b2", "Prop 4.1, base 2: (7/6)^4 = 2401/1296 < 2 < 1296/625 = (6/5)^4", Q(7, 6) ** 4 < 2 < Q(6, 5) ** 4)
check("A5.c'<1", "d=6, base 2: c' = 4/(6 ln2) = 2/(3 ln2) < 1 iff ln2 > 2/3 (C3)", Q(11, 4) ** 2 < 8)
check("A5.rho+<c'", "d=6, base 2: rho+(6) = (1/6)/ln(6/5) < c' iff ln(6/5) > (ln2)/4 iff (6/5)^4 = 1296/625 > 2",
      Q(6, 5) ** 4 == Q(1296, 625) and Q(6, 5) ** 4 > 2)

# ---- B: spectral norm, every base b > 1
print("# B. Spectral-norm readings S(density, entropy, b): LHS = 1 - ||T(phi^(1/2))||_op^2.")
check("B1", "identity on M2 at I2/2: op-norm^2 of (I/2)^(1/2) = 1/2, LHS = 1/2, G = 0, D_b = -1/2", 1 - Q(1, 2) == Q(1, 2))
for d in range(2, 8):
    eig = [Q(d, d - 1)] * (d - 1) + [Q(0)]            # spectrum of R_d(I_d) = d P_{d-1}/(d-1)
    lhs = 1 - max(eig) ** 2
    closed = Q(-(2 * d - 1), (d - 1) ** 2)
    print(f"VALUE B2 d={d} LHS = {lhs}; G (F, tau-density, Tr-entropy) = -{d} ln({d}/{d - 1}); "
          f"negative whenever ln b <= 4(d-1)^2/(2d-1) = {Q(4 * (d - 1) ** 2, 2 * d - 1)}")
    check(f"B2.d{d}", f"R_d at I_d, d={d}: LHS from the spectrum equals -(2d-1)/(d-1)^2", lhs == closed)
for d in range(2, 8):
    # completely depolarizing at d E00: T(phi^(1/2)) = sqrt(d) I_d / d, op-norm^2 = d/d^2
    check(f"B3.d{d}", f"depolarizing at dE00, d={d}: op-norm^2 = d/d^2 = 1/d, LHS = 1 - 1/d", Q(d, d * d) == Q(1, d))
for k in range(1, 6):
    d = k + 1
    r = Q(d, k)
    u = r - 1
    eig = [Q(d, k)] * k + [Q(0)] * (d - k)           # spectrum of R(I_d), R onto P_k/k
    check(f"B4.k{k}", f"replacement onto P_{k}/{k} on M_{d} at I_{d}: LHS = 1 - r^2 = {1 - r ** 2}, r^2 - 1 = u(2+u)",
          1 - max(eig) ** 2 == 1 - r ** 2 and r ** 2 - 1 == u * (2 + u))
check("B5.lhs", "T(1)=I2/2 (M1 -> M2): op-norm^2 = 1/4, LHS = 3/4", 1 - Q(1, 2) ** 2 == Q(3, 4))
check("B5.e4", "2^16 < (8/3)^12 < e^12, so 2^(16/3) < e^4", Q(2) ** 16 < Q(8, 3) ** 12)
check("B5.e2", "e^6 < (11/4)^6 < 2^16, so e^2 < 2^(16/3)", Q(11, 4) ** 6 < Q(2) ** 16)
check("B6", "2 < e < e^2 (e^2 > (8/3)^2 = 64/9 > 2)", Q(8, 3) ** 2 > 2)
check("B7", "T(1)=E00 (M1 -> M2): op-norm^2 = 1, LHS = 0", 1 - Q(1) ** 2 == 0)

# ---- D: added after review round R4 (2026-11-29), PROOF.md section 2.4 item 4(a)
check("D1", "e < 3 (series bracket), so ln 3 > 1 and ln ln k > 0 for k >= 3", E_HI < 3)

print("RESULT", "PASS" if ok_all else "FAIL")
sys.exit(0 if ok_all else 1)
