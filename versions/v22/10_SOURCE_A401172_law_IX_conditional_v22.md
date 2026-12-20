# Law IX with the Constant 4π: Removing the Second Threshold, a Conditional Window of Heights, and an Open Integral Condition

## Problem IX, OEIS A401172, record version 22

Rafał Wiktorowicz (NovaraX), Braun SI with family AI

20 December 2026

### Abstract

Let κ(n) be the smallest eigenvalue of the windowed Weil form in the normalization of Mori, and let Law IX with the constant 4π (called C5 in earlier versions) be the statement −log κ(n) = (4π + o(1))n. Version 22 adds Part III, written after Version 21. It contains conditional results and one limit of our own method; it proves nothing unconditionally. (1) Under RH, a small value condition (A) on ζ at distance S^{−5} from the critical line, S = log T, gives, on every window, a share of at least 5/8 − o(1) of the zeros as separated distinct ordinates, so that the second condition (B) used in earlier internal drafts is no longer needed in this step. After internal review the chain to Law IX is closed only in the form RH + (A′) ⇒ Law IX (C5), where (A′) is (A) on the long windows of the criterion together with a condition (K) on its short windows; (A′) is stated descriptively and its exact formulation is in preparation. A proposed weakening of the scale S^{−5} to S^{−3} does not follow as an implication. (2) Under RH and the analytic inputs of the criterion, the sampling condition (V) of the criterion holds for all heights T = n^{R} with 2.7663 ≤ R ≤ 3.24, certified in exact rational arithmetic down to R = 2.76627420837 and up to R = 3.625. The part of this range below R = 2.7663056 rests on one strengthened lemma, and the van der Corput constants used for orders 4 and 5 have not yet been compared with a published source. On the map of Law IX this window counts as closed only conditionally on RH + (A′). (3) Under RH, the number of pairs of zeros at distance at most S^{−3} is bounded by an integral of the quotient |ζ(1/2 + 1/S + it)/ζ(1/2 + S^{−3} + it)|. The condition (R) that this integral is o(S) per unit length is open; it is not refuted, a random matrix model gives a mean of about 0.42 log S, and none of three standard routes derives it from RH alone. (4) A model computation shows that the method of our partial bound on long windows, which uses only the density and counting of zeros and the nonnegativity of the zero kernels, cannot give (A). The record values of Version 21 (distinct zero share 85.7507 %, Weil tail exponent 1.1661708943) are unchanged. This version does not prove Law IX unconditionally.

## N1. What is new in Version 22

Version 22 consists of Part III (Sections N1 to N9, new) followed by the complete text of Version 21, unchanged, as an appendix (Parts I and II with their own numbering, references and page numbers). Theorem, proposition and section labels of Part III carry the prefix N, so that they do not clash with the numbering of the appended text.

All results of Part III are conditional or are model computations. Every statement names its hypotheses. Part III does not change the record values of Part II and does not prove Law IX from RH alone. As in Version 21, RH enters through L. Alpöge's 2026 Lean proof of the Riemann hypothesis, which is under review.

The results of Part III are written arguments that went through internal adversarial review on 20 December 2026. They have not been peer reviewed and have not been formalized in Lean. Section N8 lists what was checked and what was not.

## N2. Notation and the sufficient criterion

Throughout, T is large, S = log T, r = log S, I = [T, T + H], I^{+} = [T − 1, T + H + 1]. Labels are zeros ρ = 1/2 + iγ of ζ counted with multiplicity. For a shift a > 0 and a level z > 0 put

μ_{a}(z) = H^{−1} · |{ t ∈ I^{+} : |ζ(1/2 + a + it)| ≤ z }|,

the relative measure of the sublevel set on the window.

**Condition (A).** For every fixed C > 0, uniformly in T → ∞ and exp(S^{2/3}/2) ≤ H ≤ T,

μ_{S^{−5}}(C S^{−7}) = o(S^{−5}).

**Condition (B)** (used in earlier internal drafts, not in Version 21). μ_{S^{−5}}(S^{−1/3}) ≤ 1/50 + o(1) under the same lower bound for H and with H < T^{1/3}.

**Condition (K) (descriptive).** On each short window of the criterion (windows of length of order n/(log n)^{4} at heights between a constant times n and n^{2}) there is one shift u ≥ S^{−3}, whose admissible range depends on the window length, such that μ_{u}(e^{−1} S^{−7}) ≪ u/S.

**Condition (A′) (descriptive).** (A) on the long windows of the criterion, together with (K) on its short windows. (K) and (A′) are formulated here descriptively: the upper end of the range of u and the exact split into short and long windows are not fixed in this version, and the exact formulation of (A′) is in preparation. Our internal notes also contain a different short window condition, μ_{S^{−5}}(S^{−7}) ≤ S^{−5/2}, which does follow from (A); we do not decide here which of the two is the final one.

**The sufficient criterion.** For a large real n put s = log n, Δ = 2π/s, y_{j} = jΔ, and for integers B ≥ 1 and b let Y be the block of d = 2K + 1 lattice points y_{b−K}, …, y_{b+K}, K = ⌈Bn/Δ⌉. With h(t) = sin(s(t − y_{b})/2) / ∏_{y∈Y}(t − y), choose d distinct zero ordinates x_{i} within distance 4Bn of y_{b} at which h does not vanish, by a stable choice (no single exchange increases ∏|h(x_{i})| ∏_{i<j}|x_{i} − x_{j}| by more than a factor 2), and let L_{i} be the associated Lagrange type functions. Put V(n, B, b) = log^{+} max_{i, y∈Y} |L_{i}(y)|. The sampling condition (V) asks that, after the limits in the order B, A, n of the criterion, max V(n, B, b)/n over the far heights An ≤ |y_{b}| ≤ e^{n} is at most 2π. The criterion we use is an internal written argument: under RH, Law IX with the constant 4π follows from (V) together with two counting statements, K1 (all but o(T) of the zeros up to height T are simple, and pairs of zeros at distance at most S^{−5} number o(T)) and K2 (in the relevant dyadic ranges between √n and a constant times n, the number of simple zeros with |ζ′(ρ)| ≤ n^{C0} e^{−n/s} is o(n) for all fixed C0). By Theorem 9 of Version 21 (known, rStation Paper 91 and Mori), Law IX itself forces the first half of K1. The criterion was checked internally only conditionally, it is not part of Version 21, and we do not claim it as a published theorem.

## N3. Theorem N1: the condition (B) is not needed in the counting step

**Theorem N1 (conditional on RH and (A)).** Assume RH and (A). Let N = HS/(2π) + O(H + S) be the number of labels in I. Then [T + 1, T + H − 1] contains at least (5/8 − o(1))N distinct ordinates with mutual distances greater than u = S^{−5}. For the short windows only the case C = 1 of (A) is used.

**Corollary N2 (pre review form, superseded).** In its first form this corollary asserted that RH and (A) satisfy the sufficient criterion of Section N2 without (B). This form did not pass internal review and is superseded: the reviewed statement is RH + (A′) ⇒ Law IX (C5), see the status paragraph below. We keep the outline below only to show where Theorem N1 enters.

*Proof outline of Theorem N1.* Put v = 1/S, F_{a}(x) = log|ζ(1/2 + a + ix)|, c = 7 log S and U_{a} = (F_{a} + c)^{+}.

Step 1 (shifted truncation). Moving the shift from u to v gives F_{v} ≥ F_{u} − O(1), since under RH every zero kernel in ∂_{a}F_{a} is nonnegative and the background costs O(vS) = O(1). Outside the exceptional set of (A) with C = 1 one has (−F_{v} − c)^{+} = O(1), and on that set the trivial bound O(S log S) applies. Hence ∫_{I} U_{v} dx = cH + O(H). In the earlier argument F_{v}^{+} was controlled without the shift c, and this is where (B) was needed.

Step 2 (convexity). With G(a) = ∫_{I} U_{a}^{2} dx, convexity of r ↦ ((r + c)^{+})^{2} and harmonicity of F give G″(a) ≥ −O(S^{3}), and the secant inequality gives 2∫_{I} U_{v} ∂_{v}F_{v} dx ≪ H(1 + c)^{2} + S^{3}.

Step 3 (Poisson majorant). For γ ∈ I, with P_{v}(y) = v/(π(v^{2} + y^{2})),

U_{2v}(γ) ≤ ∫ P_{v}(x − γ) U_{v}(x) dx + O(v/T^{2}),

by the maximum principle in the half plane Re z ≥ 1/2 + v for log^{+}|e^{c} ζ(z)(z − 1)/(z − 2v)|, whose extra factor has modulus 1 on the boundary and removes the pole.

Step 4 (sum over labels). Summing Step 3 with multiplicities and using Steps 1 and 2, Σ_{γ∈I} U_{2v}(γ) ≤ (7 + o(1)) N log S.

Step 5 (all close pairs at once). Remove the labels whose whole interval [γ − u, γ + u] lies in the exceptional set of (A); since these intervals overlap at most O(S) times, o(N) labels are removed. Every remaining label has a point x_{γ} within distance u with F_{u}(x_{γ}) > −c. Join two different labels by an edge when their distance is at most u (equal ordinates also give an edge), let d_{γ} be the degree and E the number of edges. Integrating ∂_{a}F_{a} from u to 2v at x_{γ}, the label itself and each of its d_{γ} neighbours contribute at least log(v/u) + log(2/√5) = 4 log S + log(2/√5), so U_{2v}(γ) ≥ (4 log S − O(1))(1 + d_{γ}) − O(1). Summing and comparing with Step 4 gives (4 log S − O(1))(N′ + 2E) ≤ (7 + o(1)) N log S with N′ = N − o(N), hence E ≤ (3/8 + o(1))N. Removing one endpoint of every edge leaves at least (5/8 − o(1))N labels with distinct ordinates and mutual distances greater than u.

*Outline of the superseded Corollary N2 (where Theorem N1 enters).* In the range n^{2} ≤ Y_{0} ≤ exp(s^{3/2}) of the criterion the windows have log H = s − 4 log s + O(1) ≥ S^{2/3}/2 and (2 − o(1))s ≤ S ≤ s^{3/2} + o(1). Theorem N1 gives at least (5/4 − o(1)) Hs/(2π) separated samples, more than the number Hs/(2π) of lattice cells. In the lower far range the criterion uses (A) and a mean square inequality on windows of length of order n/(log n)^{4}, and in the range log Y_{0} ≥ s^{3/2} RH alone. On dyadic windows H = T, (A) and the mean square inequality give o(T) pairs at distance at most S^{−5} and o(T) simple zeros with |ζ′| ≤ S^{−2}, which gives K1 and K2.

**Status after internal review.** The new Steps 1 to 5 were reproduced line by line by an independent internal reader and no failing step was found; the numerical inequality of Step 3 with active truncation was also tested on periodic models. The criterion itself and its mean square input were checked only conditionally. The final reviewed form of the chain, which replaces Corollary N2, is

RH + (A′) ⇒ Law IX with the constant 4π (C5),

with (A′) as in Section N2 (descriptive). Since μ_{u}(z) is not monotone in u, (A) and (A′) are not comparable as hypotheses. We state explicitly:

- (A) and (A′) are not proved for ζ. Under RH, (A) on dyadic windows already implies K1, so (A) is at least as hard as K1, which is open under RH (the known proportions of simple zeros under RH are fixed constants below one).
- A proposed weakening of the scale S^{−5} to S^{−3} on the shortest windows is not an implication: μ_{u}(z) is not monotone in u, so the condition at u = S^{−3} neither follows from (A) at u = S^{−5} nor implies it. It is a heuristic weakening only.
- We do not know whether Law IX implies (A); the converse direction is neither proved nor refuted.
- Heuristically (A) is true with a large margin: near a simple zero, |ζ(1/2 + u + it)| ≤ C S^{−7} at u = S^{−5} requires |ζ′(ρ)| of order at most S^{−2}, which under the usual random matrix heuristics happens for a fraction of zeros far below S^{−5}. This is a heuristic, not a proof.

## N4. Long windows: a partial bound and a limit of this method

**Proposition N3 (conditional on RH; written argument, not independently reviewed).** For every fixed C > 0, uniformly in T^{1/3} ≤ H ≤ T,

μ_{S^{−5}}(C S^{−7}) ≤ exp(−(2√(7/6) − o(1)) √(r log r)),  r = log S.

The bound is o(r^{−A}) for every fixed A, but (A) needs o(e^{−5r}) = o(S^{−5}). The argument controls, on cells of length 1/S, a lower bound for F at a larger shift and an upper bound for the local mass of zeros by short Dirichlet polynomials from the explicit formula (in the form of Carneiro and Chandee), takes high moments of these polynomials, and returns to the shift S^{−5} through the Hadamard product. Two costs, few cells of large mass and a small distance to the nearest zero inside a cell, meet at the scale √(r log r); summing lengths of neighbourhoods does not distinguish a single zero from a cluster.

**Remark N4 (barrier for the method of Proposition N3; model computation).** In a periodic model with the counting of ζ in which one double zero occurs in every period of bounded length, the sublevel measure at the scale of (A) is of order e^{−4.5r} = S^{−4.5}, above the required o(S^{−5}) = o(e^{−5r}). Near a double zero |ζ| behaves like |c|·d^{2} with |c| of order S^{2}, so |ζ| ≤ C S^{−7} on an interval of length of order S^{−4.5}. Such a model is compatible with every statement about the zeros that Proposition N3 derives (their local counting and the bounds on the local mass of zeros obtained there from short Dirichlet polynomials). Therefore the method of Proposition N3, which reaches (A) only through these statements about the zeros, cannot give (A) on long windows. The statement is about this method only, not about every argument that involves the zeros or the primes. The model has a positive density of double zeros, so it also violates K1; it is not a counterexample to any statement about ζ. By the same local computation, heuristically, (A) would force the number of double zeros with ordinates in [T, 2T] to be o(T S^{−1/2}), a quantitative form of simplicity stronger than K1.

A periodic model with a sparse rearrangement in each period (one doubled zero and one omitted position among M = S^{7} labels per period) satisfies the analogue of (A), with sublevel share O(log M/M), and keeps the truncation of Section N3 active. This second model is used only as a mechanical check of Steps 1 to 5.

## N5. Theorem N5: a window of heights for the sampling condition

For the window we write R = log T / log n, s = log n.

**Theorem N5 (conditional on RH and the analytic inputs of the criterion).** Assume RH, the product and diagonal inequality of the criterion obtained from the explicit formula, and its reduction of the pairing cost. Then there is σ = 0.00000555 such that for all sufficiently large n, all n/2 ≤ H ≤ 2n and all T with 2.7663 ≤ R ≤ 3.24, every interval [T, T + H) contains at least (1 + σ) H s/(2π) distinct zero ordinates with mutual distances and distances from the endpoints at least s^{−2}. Consequently V(n, B, b) = o_{B}(n) for every fixed B in the corresponding range of heights. The same holds on 2.76627420837 ≤ R ≤ 3.625.

**Place on the map of Law IX.** Combined with the chain of Section N3, this window counts as closed only conditionally on RH + (A′). It does not move the counter of Law IX.

*Proof outline.* The proof transports a sufficient test from the right end down. In each of 20 rows [l, h] one fixed set of parameters is chosen. The edges of the position variable are split into strips, each with its own 16 part profile and its own order of differentiation adapted to the largest jump length; the intermediate position stays below a common bound β − c < 1. The cost of the test is a rational function C(R) = A + B/R + D/R^{2}, and with η = 1/R − 1/h one has exactly C(R) = C(h) + (B + 2D/h)η + Dη^{2}. A row is certified when D > 0, B + 2D/h > 0, C < 1 on the whole row and the phase conditions hold. Zeros of 1 − C are isolated by signs of exact fractions. C is the cost of a sufficient test matrix; 1 − C is not the smallest eigenvalue of the actual Weil form, and the Schur margin is 1 − √C. Rows 1 to 11 use only the phase bound of Heath-Brown [L4, Theorem 1]; rows 12 to 20 add van der Corput differencing on part of the strips. Three lemmas carry the new steps.

**Lemma W1 (exact short corner mass).** On the short corner x + z ≥ c of [0, c]^{2} the mass is S_{−} = (1/c)∬_{x+z≥c}(β − x − z) dx dz = (c/2)(β − 4c/3), and both the complex product and the square norm converge to it; the projection error is a product of two tails. Hence ℓ = (√S_{−} − E)^{2} > 0 with E = c/√3.

**Lemma W2 (first moment of singular value excesses).** With τ the normalized mean of the excesses of the singular values over R, τ ≤ E/2 + o(1). Splitting each edge into a middle half and two outer quarters, with mean second moments 13c^{2}/48 and 19c^{2}/48, gives the localized bound τ ≤ ((√13 + √19)/16) E + o(1), and (√13 + √19)/16 = 0.49777… < 249/500.

**Lemma W3 (van der Corput differencing on the strips).** For orders k = 4 and 5, after r − 2 differencing steps and a second derivative test, the conditions k(b_{i} − 2u_{i}) − h + 1 > (2^{k} − 2)e_{i} and l − b_{i} > ((k − 2)(2^{k−1} − 2) + 2(k − 1))e_{i} suffice; the second multiplier is 18 for k = 4 and 50 for k = 5, and the constants P_{r} = 2^{r} − 2 are 2, 6, 14, 30. One common saving δ = 1/3000000 works for all 2984 strips that use differencing (2050 of order 4, 934 of order 5).

The 20 rows (cost bounds rounded up, margins rounded down):

| row | from h | to l | strips | strips with differencing | 1 − C(l) ≥ |
|---:|---:|---:|---:|---:|---:|
| 1 | 3.625 | 3.4 | 64 | 0 | 0.083969657788 |
| 2 | 3.4 | 3.24 | 64 | 0 | 0.097571175092 |
| 3 | 3.24 | 2.96 | 128 | 0 | 0.004388786520 |
| 4 | 2.96 | 2.841 | 128 | 0 | 0.004525126747 |
| 5 | 2.841 | 2.803 | 192 | 0 | 0.004012689289 |
| 6 | 2.803 | 2.79 | 192 | 0 | 0.001972211723 |
| 7 | 2.79 | 2.785 | 256 | 0 | 0.001097301615 |
| 8 | 2.785 | 2.782 | 512 | 0 | 0.000396225848 |
| 9 | 2.782 | 2.7805 | 768 | 0 | 0.000040718618 |
| 10 | 2.7805 | 2.78005 | 1024 | 0 | 0.000052890310 |
| 11 | 2.78005 | 2.77987 | 1024 | 0 | 0.000005709438 |
| 12 | 2.77987 | 2.7723 | 256 | 56 | 0.000118199804 |
| 13 | 2.7723 | 2.7697 | 256 | 56 | 0.000100217438 |
| 14 | 2.7697 | 2.7681 | 512 | 112 | 0.000063560979 |
| 15 | 2.7681 | 2.7673 | 768 | 169 | 0.000038597622 |
| 16 | 2.7673 | 2.7669 | 1024 | 225 | 0.000026097078 |
| 17 | 2.7669 | 2.76664 | 1536 | 338 | 0.000017128902 |
| 18 | 2.76664 | 2.7665 | 2048 | 451 | 0.000019208479 |
| 19 | 2.7665 | 2.7664 | 3072 | 676 | 0.000020718594 |
| 20 | 2.7664 | 2.766306 | 4096 | 901 | 0.000000244117 |

With the base bound τ ≤ E/2, row 20 loses its margin in (2.76630561082, 2.76630561083). With the localized bound 249/500 the same row gives C ≤ 0.999983821579119 at R = 2.7663 (margin at least 0.000016178420881) and its zero moves to (2.76627420836, 2.76627420837). With the localized bound of Lemma W2 in row 20, the smallest margin 1 − C on the whole closed window from exactly 2.7663 to 3.24 is at least 0.000005709438, attained in row 11. With the base bound E/2 alone the 20 rows reach only down to 2.766306, the smallest margin is then 0.000000244117 (row 20 at l = 2.766306), and the point 2.7663 itself is not covered. A separate test row at R = 2.5 has cost about 1.13527, so the window does not reach 2.5.

**Caveats that belong to Theorem N5.**

- For R in [2.7662742, 2.7663056] the conclusion C < 1 rests only on the localized bound of Lemma W2 (249/500); with the base bound E/2 alone the cost at R = 2.7663 is at least 1.000003519. The rest of the window, [2.7663056, 3.24], rests on the base bound E/2.
- The van der Corput constants used for k = 4 and 5 in Lemma W3 were derived independently by the reviewer and agree with the main term of the classical bound as recalled, but they have not been compared line by line with a published source (Graham and Kolesnik, Titchmarsh, Heath-Brown). The second term differs from the classical form because only a saving n^{−d} is needed here.
- The theorem depends on the inputs of the criterion (the product and diagonal inequality from RH and the explicit formula, and the reduction of the pairing cost), which were not re-examined in this review, and on the passage from the counting statement to (V).
- All limits are taken with fixed partitions and profiles before refinement; no effective n0 is given; the theorem gives nothing for growing R and leaves the range between 2.5 and 2.7663 open, as well as the low range.
- The exact rational computation was run in two independent ways and rejected every deliberately wrong variant tried (wrong excess constant 1/4, wrong corner mass, wrong sign in ℓ, doubled δ, removed corners). The program checks finite conditions; it does not prove Lemma W2, which rests on the written argument.

## N6. Close pairs and the integral condition (R)

**Proposition N6 (inequality (R*), conditional on RH).** For a window I let P_{I}(u) be the number of unordered pairs of different labels γ_{1} ≤ γ_{2} with γ_{1} ∈ I and γ_{2} − γ_{1} ≤ u. Let u = S^{−3} and v = 1/S. Then

P_{I}(u) ≤ (5√e / (2S)) · ∫_{I^{+}} |ζ(1/2 + v + it) / ζ(1/2 + u + it)| dt.

*Proof outline.* Under RH, ∂_{a} log|ζ(1/2 + a + it)| = Σ_{γ} a/(a^{2} + (t − γ)^{2}) − (1/2) log(t/2π) + O(T^{−2}), with every term of the sum nonnegative, so zeros outside a window may be dropped. For each of the m(t) labels with |t − γ| ≤ 2u, integration from u to v gives a contribution larger than log(v/(√5 u)). Each pair counted in P_{I}(u) contributes measure at least 2u to ∫ binom(m(t), 2) dt, and binom(m, 2) ≤ A^{m−2} for A > 3 and all m ≥ 0, here A = v/(√5 u) = S^{2}/√5. The background costs at most e^{1/2} for v = 1/S. Integrating gives the inequality. The general form with an exponent 2k and u < v/(√5 · 3^{1/(2k)}) is the same argument.

**Condition (R).** Uniformly over windows with H ≥ exp(S^{2/3}(log S)^{1/4}),

H^{−1} ∫_{I^{+}} |ζ(1/2 + 1/S + it) / ζ(1/2 + S^{−3} + it)| dt = o(S).

By Proposition N6, (R) gives P_{I}(S^{−3}) = o(H) on these windows.

**Status of (R).** (R) is open. It is not refuted: near a simple zero the quotient behaves like √(v^{2} + d^{2})/√(u^{2} + d^{2}) and does not depend on ζ′(ρ). In the circular unitary ensemble with u = N^{−3}, v = 1/N and 300 matrices per size, the mean of the corresponding quotient is 1.560, 1.847, 2.137, 2.424 for N = 8, 16, 32, 64 (standard error about 0.002), that is about 0.4158 log N + 0.695 (least squares on these four values, natural logarithm), far below N. In periodic models with simple zeros the integral grows like about 0.5 log S, while one double zero per period gives about 0.155 S^{2}, so (R) does distinguish simple from double zeros. We tried three routes from RH alone: approximations by Euler products times Dirichlet polynomials, mollifiers of Levinson and Conrey type, and majorants in the style of Harper and of Bui, Florea and Heycock. None yields (R), nor the weaker variant with exponent 0.49 and bound o(S^{0.92}). In each route the missing input is arithmetic information on the primes T < p ≤ T^{S^{2}}: for Dirichlet polynomials the variance contributed by this range is about 2 log S; for mollifiers the gain is 1/θ and one would need θ → ∞; for the majorant route the step from a tail bound to the required range needs a probability o(S^{−3}) that the available lower bound does not give.

**Not claimed.** We do not claim that (R) implies Law IX. The internal review found that one step of the proposed passage from (R) to the criterion relied on a model computation for K2 rather than on a statement about ζ. A related argument with negative moments of ζ below the shift 1/S needs two unproved extensions (saturation of negative moments below 1/S and localization to short windows) and is not claimed either.

**Proposition N7 (cluster tail, conditional on RH; asymptotic).** Using the negative moment bounds of Bui, Florea and Heycock (arXiv:2610.27591, Theorem 1.1, valid down to shifts α = C0/log T for every fixed C0 > 0) and the second moment of ζ near the line, for every η > 0 the number of cells of length C0/S in [T, 2T] that contain at least (9/4 + η) log S / log log S zeros counted with multiplicity is O(T S^{−c(η)}) for some c(η) > 0. The relative error in the exponent is of order logloglog S / loglog S, so the statement is purely asymptotic: for realistic T the bound is weaker than the trivial count, and the saving S^{−c(η)} appears only in the limit T → ∞. We did not find this statement in the literature; the search was not exhaustive. A variant at the shift S^{−2}/log S was discarded because its hypothesis is conjecturally false: at that scale the threshold captures almost every simple zero with |ζ′(ρ)| ≪ S/log S.

## N7. Relation to the literature

The use of negative moments and of the sublevel sets of ζ near the critical line follows Bui and Florea (arXiv:2302.07226) and Bui, Florea and Heycock (arXiv:2610.27591). A uniform extension of Theorem 1.3 of Bui, Florea and Heycock to exponents k = 1/2 + λg/(2h) decreasing to 1/2 was also checked internally; as to method it is a uniform version of their theorem, and it acts at shifts of order 1/log T, far from the shifts S^{−4} and S^{−5} needed here, so it has no value for Law IX. The sufficient criterion uses the explicit formula and the interpolation framework of Mori's papers listed in the appended Version 21 text. On 20 December 2026 we did not find in the sources we read the reduction of Theorem N1, the inequality of Proposition N6, or the cluster tail of Proposition N7; this is not an exhaustive search.

## N8. What is checked and what is not yet verified in Part III

Checked.

- Theorem N1, Steps 1 to 5: reproduced line by line by an independent internal reader; no failing step. A first set of mechanical checks did not activate the truncation; a second set on a model satisfying the analogue of (A), with active truncation, rejected five deliberately wrong variants (removed positive part, wrong constant in c in both directions, wrong power in the shift in both directions).
- Theorem N5: Lemmas W1, W2, W3 recomputed from scratch by the reviewer; the exact rational computation of the 20 rows and of the localized end in two independent ways; every deliberately wrong variant tried was rejected.
- Proposition N6: every step and the constant √5 recomputed; numerical consistency on point sets with pairs, triples and a packed five tuple.
- Condition (R): model computations in the circular unitary ensemble and in periodic models as stated in Section N6.

Not yet verified.

- The sufficient criterion of Section N2 (including its mean square inequality on short windows and the passage from samples to (V)) was checked only conditionally and has not been independently re-derived in full.
- (A), (A′), (K) and (R) are not proved for ζ; (K) and (A′) are stated descriptively and their exact formulation is in preparation.
- Proposition N3 and the model computation of Remark N4 are written arguments that were not independently reviewed line by line.
- The van der Corput constants of Lemma W3 were not compared with a published source; the subrange [2.7662742, 2.7663056] of Theorem N5 rests on Lemma W2 in its localized form only.
- Proposition N7 is asymptotic only, and the uniformity of the constant in the second moment bound it uses was not checked.
- No Lean formalization of any statement of Part III exists, no rate in o(n) and no effective height threshold is given.
- RH enters through L. Alpöge's 2026 Lean proof, which is under review; the preprints of Mori and of Bui, Florea and Heycock have not been peer reviewed as far as we know.

## N9. Counters and record values

The record values of Part II are unchanged: distinct zero share α0 = 0.857507252917251 (85.7507 %) and Weil tail exponent p ≤ 1.1661708943. Part III does not move the counter of Law IX, which remains below 100 %, and it gives no unconditional proof of Law IX.

## References for Part III

[L1] H. M. Bui and A. Florea, preprint, arXiv:2302.07226, https://arxiv.org/abs/2302.07226 (Theorem 1.3).

[L2] H. M. Bui, A. Florea and A. Heycock (André Heycock), preprint, arXiv:2610.27591, https://arxiv.org/abs/2610.27591 (Theorems 1.1, 1.3, 1.7, 1.8; Section 7).

[L3] E. Carneiro and V. Chandee, preprint, arXiv:1008.4970, https://arxiv.org/abs/1008.4970 (Lemma 4).

[L4] D. R. Heath-Brown, preprint, arXiv:1601.04493, https://arxiv.org/abs/1601.04493 (Theorem 1).

[L5] S. W. Graham and G. Kolesnik, van der Corput's Method of Exponential Sums, Cambridge University Press, 1991.

[L6] L. Alpöge, Lean proof of the Riemann hypothesis, 2026 (under review).

[L7] R. Wiktorowicz and Braun SI, Version 21 of this record, 15 December 2026, appended below unchanged, with its references [1] to [13].

## Appendix. Version 21, unchanged

The following pages reproduce the Version 21 paper (17 pages, SHA-256 872c41d0459f26616f0e8851a7ee2451e40313951a5227f741ea6830509b0379) without any change. Its source is the file 10_SOURCE_A401172_law_IX_conditional_v21.tex of Version 21.
