# Tasks: small entry points into Law IX

Each task below is sized for one evening by someone with the right background. None of them needs anything outside this repository and public mathematical software (Python with mpmath, python-flint or Arb, SageMath, Lean 4 with Mathlib). Pick one, open an issue with the task number in the title (for example "T03: Lemma 4 on the first 2000 zeros") so that two people do not do the same work, and send a pull request when you are done. CONTRIBUTING.md explains the rules; every accepted task is credited by name in CONTRIBUTORS.md and in the next Zenodo version of the paper.

Conventions used below:

* **Level**: good first issue (careful work, no research needed), intermediate (needs background in analytic number theory, numerics or Lean), research (an honest attempt that may end in "this does not work, and here is why", which also counts as a contribution).
* **Node**: the node of BLUEPRINT.md the task touches.
* **Sieve**: the sieve of OPEN_PROBLEM.md section 4.1 that the task concerns (1 continuity, 2 shift, 3 resolution, 4 parity, 5 function field), or "verification" when the task checks a claim of the paper and does not propose a route.
* **Code rules**: every script goes to code/, is deterministic, states its exact command, and has a `--selftest` option that runs a decoy (a deliberately wrong input) which the script must reject. A check without a decoy that fails is not accepted.
* Theorem numbers follow the single counter of the compiled paper, as in BLUEPRINT.md.

## Overview

| # | Title | Level | Node | Sieve |
|---|---|---|---|---|
| T01 | Lemma 5 (Lemma S) on a grid of X and D | good first issue | LS | 4 parity |
| T02 | Lemma 6 (Lemma U) identities in high precision | good first issue | LU | verification |
| T03 | Lemma 4 on the first 2000 zeros | good first issue | LZ | 3 resolution |
| T04 | Fejér values and the threshold r_0 in Lemma 13 | good first issue | WIN | verification |
| T05 | Independent recheck of the 35 Bernstein coefficients | good first issue | CERT | verification |
| T06 | Lean 4: the elementary limits behind Corollary 3 and Step 1 | good first issue | CSEP, TP | verification |
| T07 | Lean 4: statement of Lemma 5 with a proof skeleton | intermediate | LS | verification |
| T08 | Literature: recheck the 19/27 proportion of simple zeros | good first issue | BHB, SIMPLE | 1 continuity |
| T09 | Editorial pass on version 21 | good first issue | all | verification |
| T10 | The continuity sieve on a model pair | intermediate | RCONT | 1 continuity |
| T11 | Pair energy from zeros against the prime side | intermediate | HF | 1 continuity |
| T12 | Formulation (B) against actual zeros and a Poisson decoy | intermediate | FB | 3 resolution |
| T13 | Literature: has formulation (B) appeared in print | research | FB, MORIC | 3 resolution |
| T14 | Mori's clustered model run through Proposition 7(a) | research | HF, CSEP | verification |
| T15 | Where does the exponent 2/3 in (H_A) come from | research | HA, WEAKH | verification |

---

## T01. Lemma 5 (Lemma S) on a grid of X and D

* **Level**: good first issue.
* **What to do**: write code/check_lemma_s.py that computes S(X, D) = sum over 1 <= d <= D and m >= 1, m + d <= X, of Lambda(m) Lambda(m + d), with Lambda the von Mangoldt function, and prints the ratio S(X, D) / (X D) on the grid X in {10^2, 10^3, 10^4, 10^5, 10^6, 2 * 10^6} and D in {1, 2, 4, ..., up to X / 2}. Use an exact sieve for Lambda and floating point only for the final ratio. The paper (section "What is checked and what is not yet verified in Part I") reports a maximum ratio of about 1.01 on its own grid; your grid is independent.
* **Decoy**: replace Lambda(m) by log m for every m (a "fake von Mangoldt function" that ignores primality). The ratio must then grow like (log X)^2, and the script must report that the bound fails.
* **How to check**: `python3 -I code/check_lemma_s.py` prints the table and the maximum ratio, and exits 0 if the maximum stays below a constant you state in advance (for example 2); `python3 -I code/check_lemma_s.py --selftest` exits 0 only if the decoy is rejected.
* **Sieve**: 4 (parity). Lemma 5 is an upper bound, which the parity sieve allows; a note of two sentences on why a matching lower bound would be blocked is welcome.
* **Node**: LS.

## T02. Lemma 6 (Lemma U) identities in high precision

* **Level**: good first issue.
* **What to do**: with mpmath at 60 digits, check numerically for X in {1, 3, 10} and at least 20 points x: (i) the integral definition of U_X(x + iy) at y = 0 agrees with the closed form u_X(x) of Lemma 6(ii); (ii) the one-sided derivative 2 d/dy U_X(x, 0+), computed by a finite difference or by the integral in the proof outline, plus log X agrees with the signed density 2 pi rho_X(x) of Lemma 6(iii); (iii) 0 <= U_X <= 2 pi X on a grid in the upper half plane.
* **Decoy**: change the density to log(abs(x)/(2 pi)) + arcosh(max(1, abs(x)/R_X)) (wrong sign) and change u_X(0) to 4 pi X. Both must fail by a factor of order one.
* **How to check**: `python3 -I code/check_lemma_u.py` prints the largest absolute error of each identity (the paper reports about 6e-25 for the closed form and 7e-9 for the density at X = 3, with its own method); `--selftest` exits 0 only if both decoys fail.
* **Sieve**: verification.
* **Node**: LU.

## T03. Lemma 4 on the first 2000 zeros

* **Level**: good first issue.
* **What to do**: for the first 2000 zeros rho_i = 1/2 + i gamma_i (mpmath.zetazero), compute the spacing cost p_i (sum of log(1/abs(gamma_i - gamma_l)) over the other zeros within distance 1) and log(1/abs(zeta'(rho_i))). Report the largest value of (p_i - log(1/abs(zeta'(rho_i)))) / log gamma_i. Lemma 4 says this quantity is bounded by an absolute constant; the proof gives a constant of size about 3 plus a constant from the maximum principle.
* **Decoy**: insert one fake label at distance 10^(-30) from one zero while keeping zeta' unchanged. The spacing cost jumps by about 69 and the ratio must exceed the stated bound at that zero.
* **How to check**: `python3 -I code/check_lemma_z.py` prints the maximum ratio and the zero where it is attained; `--selftest` exits 0 only if the decoy is flagged.
* **Sieve**: 3 (resolution). p_i is discontinuous under merging, which is why Lemma 4 is a genuine bridge between a spacing statistic and zeta'. Add one sentence on what the numbers say about the smallest gaps in your range.
* **Node**: LZ.

## T04. Fejér values and the threshold r_0 in Lemma 13

* **Level**: good first issue.
* **What to do**: in exact rational arithmetic (Python fractions), check the numbers in the proof outline of Lemma 13: (3r - r^2 - 1/3)/2 at r = 1.051 equals 5145197/6000000 and exceeds 0.857508; at r = 1.05 it equals 0.85708333...; r^2/(r^2 + 1/3) at r = 3/2 equals 27/31; and r_0(alpha) = (3 - sqrt(23/3 - 8 alpha))/2 is the smallest root of (3r - r^2 - 1/3)/2 = alpha, with r_0(alpha_0) = 1.05094303... for alpha_0 = 857507252917251/10^15. Also check that the first branch is increasing on [1, 3/2] and the second increasing on [3/2, infinity).
* **Decoy**: r_0 with 23/3 replaced by 25/3 must fail the root check.
* **How to check**: `python3 -I code/check_fejer.py` prints each value with PASS; `--selftest` exits 0 only if the decoy fails.
* **Sieve**: verification.
* **Node**: WIN.

## T05. Independent recheck of the 35 Bernstein coefficients

* **Level**: good first issue.
* **What to do**: data/certificates_v21.zip contains certificates_v21/bernstein_coefficients.json with the exact polynomial coefficients p_k (degree 34) and the exact Bernstein coefficients b_i on [0, 51/2000]. Without using the stored b_i, recompute b_i = sum over k <= i of p_k a^k binom(i, k) / binom(n, k) with a = 51/2000, n = 34, and check b_0 = 0, min over i >= 1 of b_i > 2.13 * 10^(-6), and the inverse transform back to p_k. As an independent second check, evaluate P(z) exactly at 1000 rational points of [0, 51/2000] and confirm it is nonnegative.
* **Decoy**: flip the sign of one coefficient p_k; the script must report a negative Bernstein coefficient or a negative value.
* **How to check**: `python3 -I code/check_bernstein.py data/certificates_v21.zip` prints min b_i as an exact fraction and as a decimal (the paper states 0.0000021356576...); `--selftest` exits 0 only if the decoy fails.
* **Sieve**: verification.
* **Node**: CERT.

## T06. Lean 4: the elementary limits behind Corollary 3 and Step 1

* **Level**: good first issue (Lean 4 with Mathlib).
* **What to do**: state and prove in Lean 4 the two real-analysis facts used in Part I: (a) for fixed B >= 1, (B + 1) log log T - (log T)^(2/3) tends to minus infinity as T tends to infinity (proof of Corollary 3); (b) for fixed A > 0 and 0 < c with A c^(2/3) < 1, exp(A (c s^(3/2) + log 3)^(2/3)) = o(e^s) as s tends to infinity (Step 1 in the proof of Theorem 1). Put the file in code/lean/ElementaryLimits.lean.
* **How to check**: the file compiles with `lake build` against the Mathlib version you state in the header, with no `sorry`. State the exact Lean and Mathlib versions in the pull request. A reviewer checks that the Lean statements match the paper.
* **Sieve**: verification.
* **Node**: CSEP and TP.

## T07. Lean 4: statement of Lemma 5 with a proof skeleton

* **Level**: intermediate (Lean 4 with Mathlib, Selberg sieve).
* **What to do**: write code/lean/LemmaS.lean with the statement of Lemma 5 in Mathlib terms (ArithmeticFunction.vonMangoldt, Finset sums over 1 <= d <= D and m + d <= X, an existential absolute constant), and a proof skeleton that splits the proof of the paper into named lemmas with `sorry`: removal of prime powers and small primes, the Selberg upper bound for one even shift, the lower bound for G(z), and the sum over d of sum over k dividing d of mu^2(k)/phi(k). Fill in any of the small lemmas you can. Check first whether Mathlib already contains a Selberg sieve upper bound that can be reused, and say so in the pull request.
* **How to check**: the file compiles with `lake build` against a stated Mathlib version; each `sorry` is attached to a lemma whose statement is a line of the paper's proof; a reviewer checks that the main statement matches Lemma 5 exactly (in particular that the constant does not depend on X or D).
* **Sieve**: verification.
* **Node**: LS.

## T08. Literature: recheck the 19/27 proportion of simple zeros

* **Level**: good first issue (reading).
* **What to do**: open Bui and Heath-Brown, On simple zeros of the Riemann zeta-function (arXiv 1302.5018), and record the exact statement that gives the proportion 19/27 under RH: theorem number, hypotheses, whether the proportion refers to simple zeros or to distinct zeros, and whether it is a liminf of a ratio of counting functions. OPEN_PROBLEM.md section 3 asks for this check. Then write two sentences on why a fixed proportion below one is far from N(T) - N_d(T) = o(T) (Remark 10 of the paper).
* **How to check**: a pull request that updates the Bui and Heath-Brown line of OPEN_PROBLEM.md section 3 with the exact locator and a quotation of the statement, and removes the "please verify" note if the constant is confirmed.
* **Sieve**: 1 (continuity). Mollified moment methods are averages that change little when a close pair merges, which is one way to understand why they stop at a constant.
* **Node**: BHB and SIMPLE.

## T09. Editorial pass on version 21

* **Level**: good first issue.
* **What to do**: read the paper and open one pull request against paper/A401172_law_IX_conditional_v21.tex (or one issue listing the changes) that fixes points of this kind. Some candidates we know of:
  1. The theorem called "Theorem A" is attributed to Version 19 in the section on the converse direction and to Version 18 in "Relation to earlier versions" in Part II. Decide which is right from the cited records and make it consistent, here and in OPEN_PROBLEM.md section 2.
  2. Remark 8.3(1), Theorem 8.2 and Section 9 item (8) are cited to the reference Mori (the 6/5 paper) in the paper, while OPEN_PROBLEM.md section 3 cites Remark 8.3(1) and Section 9 to Mori X version 9. Check which preprint contains each locator and correct whichever is wrong.
  3. The section "What is not yet verified in Part II" refers to "(M6) of the moment transport", but no equation (M6) appears in the text.
  4. Part II uses labels that are not defined in the text: W16 window family, titan20, loc2 majorant, W3 block, record matrix Z0, the 249 coordinates of the record tables. Add a short glossary or a sentence of definition for each, pointing to the data where they live.
  5. Named results ("Theorem G", "Lemma S", "Lemma U") and numbered results are used side by side; make sure every cross reference names one consistently.
* **How to check**: the file still compiles with `pdflatex` twice without undefined references; every change is listed in the pull request with the line it touches; no mathematical content changes without a separate issue.
* **Sieve**: verification.
* **Node**: all nodes.

## T10. The continuity sieve on a model pair

* **Level**: intermediate.
* **What to do**: make sieve 1 concrete on a model. Take Z_eps(t) = (t - eps/(2L)) (t + eps/(2L)) g(t) with a fixed smooth g without zeros near 0 and L = log T for a fixed T, so that eps = 0 is a double zero. For eps from 10^(-1) down to 10^(-6) and eps = 0, compute: (a) the integral over a window around 0 of the bounded quotient Z^2 / (Z^2 + (Z'/L)^2); (b) a positive moment of abs(Z_eps) over the window; (c) two discontinuous statistics: the number of distinct zeros of Z_eps in the window, and the spacing cost log(1/spacing) of the pair. Show that the changes of (a) and (b) tend to 0 with eps and fit their rate (OPEN_PROBLEM.md expects O(eps^2) for positive moments), while (c) jumps or diverges. OPEN_PROBLEM.md reports a change of 5.5e-8 for a de Branges quotient between eps = 0.003 and eps = 0; reproduce the order of magnitude in your model and document the setup.
* **Decoy**: the script classifies each statistic as continuous or not under merging by fitting its change against eps. Feed it the number of distinct zeros labeled as continuous; the classification must reject the label.
* **How to check**: `python3 -I code/continuity_model.py` prints the statistics against eps and the fitted rate of the change for (a) and (b); `--selftest` exits 0 only if the decoy label is rejected.
* **Sieve**: 1 (continuity).
* **Node**: RCONT.

## T11. Pair energy from zeros against the prime side

* **Level**: intermediate.
* **What to do**: reproduce the sanity check of Proposition 7(a). Take the zeros with ordinates in [47000, 53000) (8577 zeros; any public table of zeta zeros or mpmath.zetazero), and for K = 4, ..., 8 compute the left side, the sum over zeros of p(K(v - gamma)) with psi(u) = sqrt((1 - abs(u))_+) and p its Fourier transform as in the paper, and the right side D - sum over 2 <= q <= X of a_q (q^(iv) + q^(-iv)) with a_q = Lambda(q) psi(log q / K) / (K sqrt q), X = e^K and D = V/K. Compare the energies integrated over v in a window. The paper reports a relative difference of at most 2.2e-4. Note in your report that at this height D^2 < s, so the test checks the mechanism and the normalization, not the range of the proposition.
* **Decoy**: replace the zeros by the same number of independent uniform points in the same interval; the relative difference must be of order one.
* **How to check**: `python3 -I code/pair_energy_check.py <zeros file>` prints the relative difference for each K; `--selftest` runs the decoy and exits 0 only if it fails. Include the SHA-256 of your zeros file.
* **Sieve**: 1 (continuity). The sinc^2 kernel has a Fourier transform of bounded support, so this energy alone cannot separate a close pair from a double zero; it enters Part I only as an upper bound for the tail. Say this in one sentence in your report.
* **Node**: HF.

## T12. Formulation (B) against actual zeros and a Poisson decoy

* **Level**: intermediate.
* **What to do**: formulation (B) in OPEN_PROBLEM.md asks that S(T) = sum of log(1/(gamma^+ - gamma)) over zeros gamma up to T whose next spacing is below 1/log T be o(T). Compute S(T)/T for T up to the largest height you can reach (at least the first 10^5 zeros) and plot it against T. Then compare with a back-of-the-envelope prediction from the GUE spacing density p(s) ~ (pi^2/3) s^2 for small normalized spacing s (the threshold 1/log T is the normalized spacing 1/(2 pi)). Report whether S(T)/T decreases, stays bounded, or grows, and whether the statement as written has the normalization its source intends. If it does not, propose the corrected statement (for example a smaller threshold or a normalized logarithm) with one line of justification. This is a consistency check of how the problem is stated, and a correction is a real contribution.
* **Decoy**: a Poisson point process with the same density (mean spacing 2 pi / log T); the script must report that (B) fails for it, since a fixed fraction of its spacings lies below 1/log T.
* **How to check**: `python3 -I code/log_gap_sum.py <zeros file>` prints S(T)/T at 10 heights and the GUE prediction; `--selftest` runs the Poisson decoy.
* **Sieve**: 3 (resolution). The threshold 1/log T is a resolution parameter; the report should say whether the statistic survives the resolution sieve as stated.
* **Node**: FB.

## T13. Literature: has formulation (B) appeared in print

* **Level**: research (reading).
* **What to do**: OPEN_PROBLEM.md says we are not aware of a published attack on (B). Search for statements that imply or contradict (B): sums of log abs(zeta'(rho)) over zeros, negative moments of zeta'(rho) in the spirit of Gonek and Hejhal, and Mori's budget (Mori X, Remark 7.7 and the remark after it). For every relevant source give the exact locator, the hypotheses (RH, simplicity, spacing gaps) and whether the result is a theorem or a conjecture. Note that the negative-moment results of Sun listed in OPEN_PROBLEM.md assume a hard spacing gap, which is stronger than what is needed.
* **How to check**: a pull request adding a short table to OPEN_PROBLEM.md section 1 or a new file notes/literature_B.md, with each entry checked at the source (not from a search engine summary) and quoted in one sentence.
* **Sieve**: 3 (resolution). Say for each source whether its statistic has a resolution parameter that goes to 0 uniformly in T.
* **Node**: FB and MORIC.

## T14. Mori's clustered model run through Proposition 7(a)

* **Level**: research.
* **What to do**: Mori constructs, for every B > 2, a symmetric set Gamma_c of simple points with the counting of zeta that satisfies the inequality of Sep(B) and has a small least eigenvalue (Theorem 8.2 of the reference Mori, as cited in the paper). The paper claims, as a consistency check, that the analogue of the pair energy bound of Proposition 7(a) holds for clusters of m points with spacing exp(-V^B) at heights e^V only when log V >= K/2, and fails in the band exp(c s^(3/2)) <= t < exp(sqrt n). Redo this computation independently: write the energy E(J) for such a cluster model, find the exact condition under which E(J) <= (HK/2pi) D^2 (1 + O(1/s)) holds, and compare with the claim. Either confirm the band or find where the claim is wrong.
* **How to check**: a note (LaTeX or Markdown, at most three pages) with the computation and a script `python3 -I code/cluster_model.py` that evaluates both sides for a grid of (s, V, B, m) and marks where the inequality fails; `--selftest` must reject a model with no clusters labeled as failing.
* **Sieve**: verification. This tests the claim that the gain in Part I comes from the prime side and not from counting alone.
* **Node**: HF and CSEP.

## T15. Where does the exponent 2/3 in (H_A) come from

* **Level**: research.
* **What to do**: follow the exponent 2/3 through the proof of Theorem 1. In Step 1, (P_A) is used for heights up to 3 T_c with T_c = exp(c s^(3/2)), so exp(A (log gamma)^beta) = o(n) forces 3 beta / 2 <= 1. The threshold T_c in turn comes from Proposition 7(a), where the relative error O(1/s) needs D^2 >> s with D = V/K. Write down exactly which inequality would have to improve to lower the threshold to exp(c s^theta) with theta < 3/2, and what exponent beta = 1/theta that would allow in (H_A). Then say whether the needed improvement is a statement about primes (a sharper version of Lemma 5 or of the short-interval mean of abs(A(v))^2) or about the interpolation step.
* **How to check**: a note of one to two pages with the chain of inequalities and the line of the paper each one comes from; it is accepted if a reviewer can follow every step and either the improvement is reduced to a clearly stated input or a reason is given why the exponent 2/3 is the limit of this method. This is ROADMAP.md step 4.
* **Sieve**: verification. This task works inside the conditional theorem and does not propose a route to the unconditional goal.
* **Node**: HA and WEAKH.

---

Have a task that should be here? Open an issue with the question template and suggest it, naming the node of BLUEPRINT.md it touches and the cheapest check that would show it is done.
