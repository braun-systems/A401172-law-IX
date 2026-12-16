# The open problem

Throughout, kappa(n) is the smallest eigenvalue of the windowed Weil form in Mori's normalization, as defined in the paper (paper/A401172_law_IX_conditional_v21.tex). Law IX is the statement

  minus log kappa(n) = (4 pi + o(1)) n  as n tends to infinity.

All statements below are under the Riemann hypothesis (RH) unless said otherwise. Citation locators (theorem and remark numbers) follow our reading of the sources and should be checked against the sources before you rely on them.

## 1. The missing step (local form)

Everything we know funnels into one local statement about how many zeros of zeta can sit in extremely close pairs inside a window.

**Wall.** Assume RH. Show that in a window of length H at height H^(1+o(1)) there are not of order H pairs of zeros whose spacing is smaller than exp(-c H / log H). Equivalently, the proportion of zeros lying in such ultra-close pairs is o(1/log) on such windows.

This is the sharpest local form we know. It is the same wall as Mori's local condition (C), which we restate in his notation: with s = log n and h = 2 pi / s^3, the pair counting function must satisfy P_h([-Cn, Cn]) = o(n / log s) (Mori, hypothesis (CENT)), together with a matching extension condition on larger intervals (his (EXT)). Our assessment, not a proven equivalence: the local condition (C) is the Wall in a sharper local notation, and it is not reached by the reductions we have.

Two further formulations of what would suffice, as we read the literature:

**(A) Phase-free window inequality.** Under RH, for every function f in the window class concentrated on a block of length R at height n (log n)^(O(1)), the Weil quadratic form satisfies Q(f) >= exp(-C n) times the squared norm of f, with no assumption of phase coherence between the zeros. Equivalent in spirit: forbid the gluing of a proportion (log log T) / log T of zeros into pairs with spacing exp(-omega n), omega tending to infinity, on a block of that length. Known time-and-band eigenvalue formulas (Landau and Widom type) see only linear sums over zeros, while the number of close pairs is a quadratic statistic, so these formulas do not give it.

**(B) Log-gap sum.** Under RH, the sum of log(1 / |gamma^+ - gamma|) over zeros gamma up to T whose next-zero spacing is below 1/log T is o(T), with a separate contribution o(T / log log T) allowed for multiple zeros. This is the budget form that Mori's argument weighs pairs by (Mori X, Remark 7.7 and the remark after it), and it is equivalent to a statement about the sum of log|zeta'(rho)| or negative moments of zeta'(rho) in the spirit of Gonek and Hejhal. We are not aware of a published attack on (B) in this form.

## 2. Known necessary conditions

* Law IX implies N(T) minus N_d(T) = o(T), where N counts zeros with multiplicity and N_d counts distinct zeros. This is stated by Mori (Mori XI v3, citing rStation paper 91 v2, Corollary 4(a), and his own result in Zenodo record 24453502, Corollary 8.4(b)) and is proved in our version 19 (Theorem A) and recorded in version 21 (Theorem 9, labeled "known").
* rStation paper 91 gives an explicit price for multiple zeros: multiple zeros enlarge the near radical of the Weil form and lower its least eigenvalue (Theorem 3, Corollary 4 of that paper, as cited by Mori).

## 3. Known sufficient conditions

* Mori (Mori X v9): under RH and a separation hypothesis |gamma - gamma'| >= exp(-(log m)^B) with 1 <= B < 2, the sharp decay holds. His Remark 8.3(1) records that B = 2 is not covered, and Section 9 lists it among the open questions.
* Our version 21 (Part I): under RH, simplicity of high zeros and the growth condition on zeta' above, Law IX holds with constant 4 pi. As a corollary, RH plus separation with any fixed B >= 1 suffices, which includes B = 2 and every B > 2.
* Our version 19: the necessity statement above and the framework in which the counters are computed.
* Bui and Heath-Brown (arXiv 1302.5018): under RH at least 19/27 of the zeros are simple. We have not rechecked the constant at the source in this repository; please verify before quoting. This alone is far from the all-simple hypothesis used above.
* Sun (Zenodo record 24965522 and later versions): negative-moment results for zeta' at zeros. Each result assumes RH and a hard spacing gap, which is stronger than our hypotheses and, in the author's own words, conjecturally false for true zeros. It does not supply the missing step.

The distance between the necessary condition (distinct zeros of density 1) and the sufficient ones (strong separation or lower bounds on |zeta'|) is exactly the open problem.

## 4. Already ruled out

### 4.1 Five sieves

Our screening of about 35 proposed routes produced five filters. A candidate route is dead if it is killed by any of them.

1. **Continuity sieve (merging of pairs).** Merge a pair of zeros at distance epsilon / log T into a double zero. Any statistic with a Fourier-transform of bounded support, any positive moment of |zeta| or |zeta'| on windows, any typical-value statistic (Selberg central limit theorem, variance of log|zeta|, entropy), and any integral over t of a bounded function of the local jet (Z, Z', Z'', and so on) changes by o(1) as epsilon tends to 0. So such a statistic cannot see the difference between a close pair and a double zero. Numerical witness: the de Branges quotient of Z^2 / (Z^2 + (Z'/L)^2) changes by 5.5e-8 between epsilon = 0.003 and epsilon = 0.
2. **Shift sieve.** Input computed on a line sigma >= 1/2 + c / log T is satisfied by a fake zeta times a polynomial carrying only double zeros. Numerical witness: at a shift of 0.01 a small ball cannot distinguish a pair at spacing 0.003 from a double zero (relative difference 0.23 percent); at a shift of 0.001 it can (22 percent).
3. **Resolution sieve.** A pair of simple zeros at spacing epsilon has between them a barrier of size about |g| epsilon^2 / 4. Above the barrier, its small ball, its Palm value of |zeta'|, its Banach indicator and truncated negative moments look exactly like a double zero. Any discontinuous functional therefore needs a resolution parameter going to 0 uniformly in T, and that uniformity is equivalent to rarity of close pairs, that is, to information on the pair correlation F(alpha) for alpha going to infinity.
4. **Parity sieve.** Selberg's parity example (1949): a sieve cannot go below constant 2, and GRH, now a theorem, does not change this because the parity example already has the distribution in progressions at the GRH level.
5. **Function-field sieve.** Hermitian and supersingular curves over finite fields satisfy RH, the functional equation and an Euler product, and their L(T) = (1 + qT)^(2g) has all roots equal. Any transfer from F_q must use something these examples do not have.

### 4.2 The one-door thesis

After three rounds of independent proposals, every surviving route passes through one door: a one-sided sharp bound on F(alpha) for alpha tending to infinity (equivalently, a sharp one-sided bound on the variance of primes in intervals of length X^theta), with proof that must use cancellation between shifts, or through an exact arithmetic identity without a resolution parameter that is discontinuous under merging. No such identity was found. None of the proposals broke the thesis.

### 4.3 Routes that failed, with reasons

* Zero of zeta' trapped in the pair (zeros of Xi and Xi', Farmer, Gonek, Lee and Yu type): Rolle gives a zero of Xi' inside each close pair, so it is dead by the continuity sieve.
* de Branges space approach with E = Xi minus i Xi': changes by 5.5e-8 across merging; continuity sieve.
* Contour integral of zeta M^2 / zeta' with residues at zeros of zeta': residue is about epsilon^2 M^2 / 2 and tends to 0; continuity sieve.
* Hilbert transform of conj(zeta) zeta': bounded integrand with no lattice; continuity sieve.
* Negative moments with exponent in (1/2, 1), Banach indicator, Palm anti-concentration of |zeta'(rho)|, small ball of a-points: all look like a double zero above the barrier; resolution sieve. They reduce to the one door.
* Sieve majorants of Selberg type fitted to the kernel: parity sieve.
* Mollified discrete average over zeros with weights by multiplicity: Gonek's lemma needs polynomial length below T, which gives |alpha| < 1 only; continuity sieve.
* Motohashi-type fourth moment, GL(2) route: a positive moment, changes by O(epsilon^2) at a pair; continuity sieve.
* Pair-correlation route via explicit exponential sums with error o(1/L) for alpha above 1: needs more than the Wall (it requires o(T) spacings below 1/log^2 T) and is equivalent to pair correlation beyond alpha = 1 with that error. Not the shortest route.
* Phase route (windows with scattered phases): closes only counter-models with a coherent grid. A dimension count (time and band: at least 4R s / (2 pi) minus C a R log(sR) functions concentrated in a block to accuracy exp(-aR), against 4R(s - K log s) / (2 pi) vanishing conditions) gives a counter-model with scattered phases in which minus log kappa is much larger than 4 pi n while the pair cost is still o(T). So scattered phases alone do not help; a phase-free inequality, formulation (A), is needed.
* Local condition (C) of Mori on a wider range: correct as a conditional reduction, but the threshold height it needs is far above the dangerous zone near n log n; it is the Wall in a local notation.
* Cancelling sums of |E(k)| separately, in the style of Matomaki, Radziwill and Tao: a numerical test shows these are structurally too weak from h about the square root of X; cancellation between shifts is required.
