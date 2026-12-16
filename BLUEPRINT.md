# Blueprint: dependency map of Law IX

This page shows how the statements of version 21 (paper/A401172_law_IX_conditional_v21.tex) depend on each other, where the missing step sits, and which routes are already closed. It is meant as a map for choosing a small task (see TASKS.md). Theorem numbers below follow the single counter of the compiled paper (theorems, lemmas, propositions, corollaries and remarks share one counter).

## How to read the colors

* **proved** (green): proved in the paper from the standing inputs. A dashed border means the paper gives a proof outline only, not a full proof.
* **conditional** (yellow): proved from the standing inputs plus an extra hypothesis that is not known to hold.
* **open** (red): not proved. This includes the extra hypotheses themselves, the goal, and the missing step.
* **ruled out** (grey): a route that is closed by one of the five sieves of OPEN_PROBLEM.md section 4.1 or by a counter-model.
* **input** (blue): statements taken from outside. RH enters through L. Alpöge's 2026 Lean proof, which is under review; Part II also uses the zero-free input for Dirichlet L-functions from the MIT verification page (without it, Part II is conditional on GRH for Dirichlet L-functions).

Solid arrows mean "is used to prove". Dotted arrows mean "would imply" (a reduction that is not yet a theorem) or "is killed by".

```mermaid
flowchart TD
  %% ---------- inputs ----------
  RH["RH (input, Lean<br/>proof under<br/>review)"]:::input
  DIR["Dirichlet zero-<br/>free range (input,<br/>Part II)"]:::input
  RVM["Riemann and von<br/>Mangoldt formula<br/>(classical)"]:::proved

  %% ---------- hypotheses of Part I ----------
  SINF["Hyp. S_inf: all<br/>high zeros simple"]:::open
  HA["Hyp. H_A: bound on<br/>log+<br/>1/abs(zeta'(rho))"]:::open
  PA["Hyp. P_A: bound on<br/>spacing cost p_i"]:::open
  SEPB["Hyp. Sep(B), fixed<br/>B >= 1"]:::open

  %% ---------- Part I tools ----------
  LS["Lemma 5 (Lemma S):<br/>prime pair upper<br/>sieve"]:::proved
  LU["Lemma 6 (Lemma U):<br/>comparison<br/>potential"]:::provedOutline
  HF["Prop. 7: tail<br/>inequality (HF),<br/>pair energy"]:::provedOutline
  TG["Thm 8 (Theorem G):<br/>pointwise bound,<br/>full cells"]:::provedOutline
  LZ["Lemma 4: zeta'<br/>controls spacing<br/>cost"]:::proved

  %% ---------- Part I results ----------
  TP["Thm 1: Law IX<br/>under RH + P_A"]:::conditional
  TH["Thm 2: Law IX<br/>under RH + S_inf +<br/>H_A"]:::conditional
  CSEP["Cor 3: Law IX<br/>under RH + Sep(B),<br/>all B >= 1"]:::conditional
  MORIX["Mori X, Thm 1: Law<br/>IX under Sep(B), 1<br/><= B < 2"]:::conditional

  %% ---------- goal and necessity ----------
  LAW["GOAL: Law IX under<br/>RH alone"]:::open
  TN["Thm 9 (known): Law<br/>IX implies N(T) -<br/>N_d(T) = o(T)"]:::proved
  SIMPLE["Almost all zeros<br/>simple: N(T) -<br/>N_d(T) = o(T)"]:::open
  BHB["Bui, Heath-Brown:<br/>at least 19/27<br/>simple (to<br/>recheck)"]:::proved

  %% ---------- the missing step ----------
  WALL["MISSING STEP<br/>(Wall): few ultra-<br/>close pairs in<br/>windows"]:::open
  FA["Formulation A:<br/>phase-free window<br/>inequality"]:::open
  FB["Formulation B:<br/>log-gap sum o(T)"]:::open
  MORIC["Mori local<br/>condition (C):<br/>CENT + EXT"]:::open
  DOOR["One door:<br/>cancellation<br/>between shifts,<br/>F(alpha) for alpha<br/>large"]:::open
  WEAKH["Roadmap 4: weaken<br/>H_A beyond exp(A<br/>(log gamma)^(2/3))"]:::open

  %% ---------- Part II ----------
  ALPHA0["Distinct zero<br/>record alpha_0 =<br/>85.7507 %"]:::proved
  M1["Prop 15: local<br/>mass and word<br/>means"]:::provedOutline
  TRP["Prop 16: transport<br/>of detector<br/>moments"]:::provedOutline
  DET["Lemma 17: detector"]:::proved
  ATOM["Lemma 18: atoms"]:::provedOutline
  LOC["Lemma 19: cost of<br/>change of scale"]:::provedOutline
  CERT["Certificate: exact<br/>finite<br/>inequalities,<br/>Bernstein<br/>positivity"]:::proved
  DENS["Thm 11: short<br/>window density at<br/>least A"]:::provedOutline
  WIN["Lemma 13: windows<br/>lemma"]:::provedOutline
  MAIN["Thm 12: -log<br/>kappa(x) <=<br/>x^1.1661708943"]:::provedOutline

  %% ---------- ruled out ----------
  RCONT["Ruled out by<br/>continuity sieve:<br/>zeros of Xi' in<br/>pairs, de Branges<br/>E = Xi - i Xi',<br/>contour of zeta<br/>M^2/zeta', Hilbert<br/>transform,<br/>Motohashi moment,<br/>mollified discrete<br/>average"]:::ruled
  RRES["Ruled out by<br/>resolution sieve:<br/>negative moments<br/>in (1/2,1), Banach<br/>indicator, Palm<br/>anti-<br/>concentration,<br/>small ball of<br/>a-points"]:::ruled
  RPAR["Ruled out by<br/>parity sieve:<br/>Selberg type<br/>majorants fitted<br/>to the kernel"]:::ruled
  RPHASE["Ruled out by<br/>counter-model:<br/>phase route with<br/>scattered phases"]:::ruled
  RMRT["Ruled out<br/>numerically:<br/>cancelling sums of<br/>abs(E(k))<br/>separately"]:::ruled
  RPC["Not the shortest<br/>route: pair<br/>correlation with<br/>error o(1/L) above<br/>alpha = 1"]:::ruled

  %% ---------- edges: Part I ----------
  RH --> LZ
  RH --> HF
  RH --> TG
  LS --> HF
  LU --> TG
  HF --> TP
  TG --> TP
  PA --> TP
  RVM --> TP
  TP --> TH
  LZ --> TH
  SINF --> TH
  HA --> TH
  TP --> CSEP
  SEPB --> CSEP
  RVM --> CSEP
  SEPB --> MORIX
  CSEP -. "contains qualitative part of" .-> MORIX
  WEAKH -. "would enlarge" .-> TH

  %% ---------- edges: goal ----------
  RH --> TN
  TN -. "forces" .-> SIMPLE
  LAW -. "implies, via Thm 9" .-> SIMPLE
  BHB -. "far from" .-> SIMPLE
  WALL -. "would imply" .-> LAW
  FA -. "would imply" .-> LAW
  FB -. "would imply, via Mori's budget" .-> MORIC
  MORIC -. "would imply" .-> LAW
  MORIC -. "same wall, our assessment" .-> WALL
  DOOR -. "every surviving route passes here" .-> WALL

  %% ---------- edges: ruled out ----------
  RCONT -. "x" .-> WALL
  RRES -. "x, reduces to the door" .-> DOOR
  RPAR -. "x" .-> WALL
  RPHASE -. "x, shows A is needed" .-> FA
  RMRT -. "x, shows cancellation between shifts is needed" .-> DOOR
  RPC -. "needs more than the Wall" .-> WALL

  %% ---------- edges: Part II ----------
  RH --> M1
  RH --> TRP
  DIR --> TRP
  M1 --> LOC
  TRP --> DET
  ALPHA0 --> CERT
  DET --> DENS
  ATOM --> DENS
  LOC --> DENS
  CERT --> DENS
  M1 --> DENS
  DENS --> WIN
  WIN --> MAIN
  DENS --> MAIN

  classDef proved fill:#c8e6c9,stroke:#2e7d32,color:#1b1b1b
  classDef provedOutline fill:#c8e6c9,stroke:#2e7d32,stroke-dasharray:5 4,color:#1b1b1b
  classDef conditional fill:#fff3b0,stroke:#b38f00,color:#1b1b1b
  classDef open fill:#ffcdd2,stroke:#c62828,color:#1b1b1b
  classDef ruled fill:#e0e0e0,stroke:#757575,color:#424242
  classDef input fill:#cfe3ff,stroke:#1f5fbf,color:#1b1b1b
```

## Table of nodes

Status words: proved, proved (outline), conditional, open, ruled out, input. "Depends on" lists the direct parents in the diagram.

| id | Statement in one sentence | Status | Where in the paper | Depends on |
|---|---|---|---|---|
| RH | All nontrivial zeros of zeta lie on the critical line. | input | section "What is checked and what is not yet verified in Part I"; start of Part II | none |
| DIR | No zeros of Dirichlet L-functions right of the critical line in the verified range. | input | start of Part II | none |
| RVM | The number of zeros up to height T is (T/2pi) log(T/2pi e) + O(log T). | proved (classical) | proof of Theorem 1, Step 2; proof of Corollary 3 | none |
| SINF | Every zero above some height is simple. | open | section "Setting and statements", hypothesis (S_inf) | none |
| HA | log+(1/abs(zeta'(rho))) <= exp(A (log abs(gamma))^(2/3)) above some height. | open | section "Setting and statements", hypothesis (H_A) | none |
| PA | The spacing cost p_i is at most exp(A (log abs(gamma_i))^(2/3)) above some height. | open | section "Setting and statements", hypothesis (P_A) | none |
| SEPB | Distinct zeros above some height are at distance at least exp(-(log m)^B). | open | section "Setting and statements", hypothesis Sep(B) | none |
| LZ | Under RH, p_i <= log(1/abs(zeta'(rho_i))) + C log T for a simple zero. | proved | Lemma 4 | RH |
| LS | The prime pair sum over shifts d <= D is O(XD). | proved | Lemma 5 (Lemma S), section "Three tools" | none (unconditional) |
| LU | Properties of the comparison potential U_X and its signed density rho_X. | proved (outline) | Lemma 6 (Lemma U), section "Three tools" | none (unconditional) |
| HF | The mass of abs(F)^2 above height T_c is controlled by the norm times a small factor plus exp(C'n/s^3) Q(f). | proved (outline) | Proposition 7, section "Three tools" | RH, LS |
| TG | Pointwise bound on abs(F(t))^2 on the central range through full cells of labels. | proved (outline) | Theorem 8 (Theorem G), section "A pointwise bound on the central range" | RH, LU |
| TP | RH and (P_A) give Law IX with the constant 4 pi. | conditional | Theorem 1, section "Proof of Theorem 1" | HF, TG, PA, RVM |
| TH | RH, (S_inf) and (H_A) give Law IX with the constant 4 pi. | conditional | Theorem 2, proof after Lemma 4 | TP, LZ, SINF, HA |
| CSEP | RH and Sep(B) for any fixed B >= 1 give Law IX, including B = 2 and B > 2. | conditional | Corollary 3, proof after Lemma 4 | TP, SEPB, RVM |
| MORIX | Mori: RH and Sep(B) for 1 <= B < 2 give Law IX with a rate. | conditional (literature) | section "Relation to the literature", cited as Mori X Theorem 1 | SEPB |
| WEAKH | Replace exp(A (log abs(gamma))^(2/3)) in (H_A) by a larger bound. | open | ROADMAP.md step 4 | TH |
| LAW | Law IX under RH alone: -log kappa(n) = (4 pi + o(1)) n. | open | goal; Remark 10 | WALL, FA, MORIC |
| TN | Under RH, Law IX forces N(T) - N_d(T) = o(T). | proved (known) | Theorem 9, section "The converse direction" | RH |
| SIMPLE | All but o(T) zeros up to T are simple. | open | Remark 10 | TN, LAW |
| BHB | Under RH at least 19/27 of the zeros are simple. | proved (literature, constant to recheck) | Remark 10; OPEN_PROBLEM.md section 3 | RH |
| WALL | In a window of length H at height H^(1+o(1)) there are not of order H pairs with spacing below exp(-cH/log H). | open | OPEN_PROBLEM.md section 1 | DOOR |
| FA | Phase-free window inequality Q(f) >= exp(-Cn) times the squared norm for f concentrated on a block. | open | OPEN_PROBLEM.md section 1 (A); ROADMAP.md step 2 | none |
| FB | Log-gap budget: sum of log(1/spacing) over very close pairs is o(T), threshold normalisation under review (T12). | open | OPEN_PROBLEM.md section 1 (B); ROADMAP.md step 3 | none |
| MORIC | Mori's local condition (C): (CENT) P_h([-Cn, Cn]) = o(n / log s) with h = 2 pi / s^3, plus (EXT). | open | OPEN_PROBLEM.md section 1 | FB |
| DOOR | A one-sided sharp bound on F(alpha) for alpha large, proved with cancellation between shifts. | open | OPEN_PROBLEM.md section 4.2; ROADMAP.md step 1 | none |
| ALPHA0 | The verified distinct zero share 0.857507252917251. | proved (Lean kernel verified record) | section "Result and status" (Part II) | none |
| M1 | Local mean value formula (M3) for word means on short windows. | proved (outline) | Proposition 15, section "Moments in short windows" | RH |
| TRP | Short window versions of the detector moments. | proved (outline) | Proposition 16, section "Moments in short windows" | RH, DIR |
| DET | Detector inequalities (5a) over all groups of near labels. | proved | Lemma 17, section "Near labels instead of multiplicities" | TRP |
| ATOM | Matrix inequality (A1) for labels with at most two close neighbours. | proved (outline) | Lemma 18, section "Near labels instead of multiplicities" | RH |
| LOC | The local cost of shortening letters is at most (1/psi - 1) 0.626 + o(1). | proved (outline) | Lemma 19, section "Near labels instead of multiplicities" | M1 |
| CERT | Exact rational checks: value A, Fejér values, 35 Bernstein coefficients, exponent p_0. | proved (certificate) | sections "Lower bound from the certificate", "One polynomial for all positions", "What is checked"; data/certificates_v21.zip | ALPHA0 |
| DENS | Short window density of h-separated zeros is at least A. | proved (outline) | Theorem 11, proved in section "One polynomial for all positions" | DET, ATOM, LOC, CERT, M1 |
| WIN | A density alpha on short windows gives -log kappa(x) << x^p log x (1 + log log x) for p > 1/alpha. | proved (outline) | Lemma 13, section "From short window density to the exponent" | DENS |
| MAIN | For large x, -log kappa(x) <= x^1.1661708943. | proved (outline) | Theorem 12 | DENS, WIN |
| RCONT | Routes whose statistic does not change when a close pair merges into a double zero. | ruled out | OPEN_PROBLEM.md 4.1 sieve 1, 4.3 | none |
| RRES | Discontinuous functionals that look like a double zero above the barrier. | ruled out | OPEN_PROBLEM.md 4.1 sieve 3, 4.3 | none |
| RPAR | Sieve majorants of Selberg type. | ruled out | OPEN_PROBLEM.md 4.1 sieve 4, 4.3 | none |
| RPHASE | Windows with scattered phases; a dimension count gives a counter-model. | ruled out | OPEN_PROBLEM.md 4.3 | none |
| RMRT | Bounding sums of abs(E(k)) separately, without cancellation between shifts. | ruled out | OPEN_PROBLEM.md 4.3 | none |
| RPC | Explicit exponential sums with error o(1/L) above alpha = 1. | ruled out (not the shortest route) | OPEN_PROBLEM.md 4.3 | none |

## Where to push

* The only red nodes that would move the counter are WALL, FA, FB, MORIC and DOOR. Every grey node is a lesson about what does not work; read OPEN_PROBLEM.md section 4 before starting on a red node.
* The dashed green nodes (LU, HF, TG and the Part II transport) are proved in outline only. Writing any of them out in full, or formalizing a statement in Lean 4, raises confidence without moving the counter (ROADMAP.md step 5).
* WEAKH is the place to enlarge the conditional result (ROADMAP.md step 4).

Small, self-contained entry points for each part of this map are listed in TASKS.md.
