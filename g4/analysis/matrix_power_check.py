"""Claude's independent check of Qualam's matrix-reduction arithmetic (11 Dec 2026). Offline, no model calls.
Run: python3 matrix_power_check.py"""
import numpy as np
from scipy.stats import binom, norm

# 1. Block counts of Qualam's concrete 80-world balanced design
blocks = [(6, {"I": "ABCDE", "Df": "A"}), (2, {"Df": "FG"}), (4, {"Df": "FG", "I": "F"}),
          (3, {"I": "HI"}), (3, {"Df": "HI"}), (8, {"N": "AB"})]
tot = {"I": 0, "Df": 0, "N": 0}
edges = {"BA": 0, "BC": 0, "DB": 0, "DE": 0, "FG": 0, "HI": 0}
h1 = 0
for k, b in blocks:
    for s, cfg in b.items():
        tot[s] += k * len(cfg)
    for s, cfg in b.items():
        if s == "N":
            continue                         # no-task A/B blocks exploratory in the proposal
        for e in edges:
            if e[0] in cfg and e[1] in cfg:
                edges[e] += k
    if "I" in b and "Df" in b and set(b["I"]) & set(b["Df"]):
        h1 += k
print("1. worlds per stratum", tot, "total", sum(tot.values()), "| contrast pairs", edges, "| H1 nominal pairs", h1)


# 2. Exact one-sided sign-test power, Qualam's method
def power(n, p_win=.85, tie=.10, alpha=.0125):
    tot_ = 0.0
    for m in range(n + 1):
        pm = binom.pmf(m, n, 1 - tie)
        if m == 0:
            continue
        ks = [k for k in range(m + 1) if binom.sf(k - 1, m, .5) <= alpha]
        if ks:
            tot_ += pm * binom.sf(min(ks) - 1, m, p_win)
    return tot_


print("2. reproduce Qualam (p_win .85, tie .10, alpha .0125):",
      {n: round(power(n), 4) for n in (8, 10, 12, 14, 16, 20, 24)})
print("   zero ties:", {n: round(power(n, tie=0), 5) for n in (8, 11, 14)})
nmin = next(n for n in range(1, 30) if .5 ** n <= .0125)
print(f"   smallest n with ANY possible rejection at alpha .0125: {nmin}; "
      f"at n=6 best possible p = {.5**6:.4f} -> power 0 at Holm step 1")
print("   n=6 power at alpha .0125 / .025 / .05:", [round(power(6, alpha=a), 3) for a in (.0125, .025, .05)])


# 3. Joint power for H-EXP (Decision 13: BOTH S-vs-silent and S-vs-inert must pass; Holm over 4 tests incl.
#    the two opposite-direction tests of Decision 7). Arms share B within a block -> correlated contrasts.
def sign_p(wins, n):
    return binom.sf(wins - 1, n, .5) if n else 1.0


def joint(n, p_win=.85, sims=20000, rng=np.random.default_rng(0)):
    d = norm.ppf(p_win) * np.sqrt(2)                  # effect in sd units giving P(B>A) = p_win
    both = 0
    for _ in range(sims):
        a, c = rng.normal(0, 1, n), rng.normal(0, 1, n)
        b = rng.normal(d, 1, n)
        p = [sign_p(int((b > a).sum()), n), sign_p(int((b > c).sum()), n),
             sign_p(int((a > b).sum()), n), sign_p(int((c > b).sum()), n)]
        order = np.argsort(p)
        rej = set()
        for i, j in enumerate(order):                 # Holm
            if p[j] <= .05 / (4 - i):
                rej.add(j)
            else:
                break
        both += (0 in rej and 1 in rej)
    return both / sims


for pw in (.85, .75):
    print(f"3. H-EXP joint power (both contrasts, Holm over 4), p_win {pw}:",
          {n: round(joint(n, pw), 3) for n in (6, 8, 11, 12, 15, 20)})
