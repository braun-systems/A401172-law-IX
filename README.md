# A401172-law-IX: an open problem on the smallest eigenvalue of windowed Weil forms

This repository is a public workbench for one precisely stated open problem, Law IX, attached to the OEIS sequence A401172 (https://oeis.org/A401172). Comments, proposals, counterexamples, pull requests and code are welcome.

## Start here

* BLUEPRINT.md : a dependency map of version 21. Every theorem, lemma and hypothesis is a node colored proved, conditional, open or ruled out, with the missing step marked in red.
* TASKS.md : 15 small tasks, each sized for one evening, from numerical checks with a decoy and Lean 4 sketches to literature questions and counter-model attempts. Claim one by opening an issue with its number.

## Latest version: 22

Version 22 (20 December 2026) adds Part III: a conditional reduction of Law IX to a small value condition on zeta near the critical line, a certified window of heights T = n^R with 2.7663 <= R <= 3.24 for the sampling condition, and an inequality for close pairs of zeros together with one stated limit of our own method. It proves nothing unconditionally. The files are in versions/v22/ : the paper (PDF and Markdown source), supplementary data, and a SHA-256 list. DOI: [10.5281/zenodo.25457800](https://doi.org/10.5281/zenodo.25457800).

## What is A401172

A401172 (https://oeis.org/A401172) is the OEIS entry behind this project. Our work on it studies the smallest eigenvalue kappa(n) of the windowed Weil quadratic form in R. Mori's normalization, and how fast it decays as the window grows.

## Law IX in one paragraph

Law IX states that minus log kappa(n) = (4 pi + o(1)) n as n tends to infinity, that is, the smallest eigenvalue decays like exp(-4 pi n) with the sharp constant 4 pi on the full window. The decay rate is controlled by how closely pairs of zeta zeros can cluster. A necessary condition is that the number of zeros that are not simple is o(T) up to height T. The open question is how to close the gap between this necessary condition and the hypotheses we can currently use.

## What is proved (version 21, with hypotheses; version 22 adds conditional results in Part III)

Version 21 proves Law IX with the constant 4 pi under three assumptions: the Riemann hypothesis, simplicity of all zeros above some height, and a weak growth condition on zeta'(rho) at the zeros, namely log+(1/|zeta'(rho)|) <= exp(A (log|gamma|)^(2/3)) for some fixed A > 0. As a corollary, RH together with the separation inequality |gamma - gamma'| >= exp(-(log m)^B) gives the same conclusion for every fixed B >= 1, including B = 2 and every fixed B > 2, which Mori's theorem does not cover. Version 21 does not prove Law IX unconditionally. The proof of one auxiliary statement is given as an outline in the paper; see the paper for exact status labels.

Best known result without extra hypotheses (Part II of version 20 and 21): for all sufficiently large x, minus log kappa(x) <= x^1.1661708943. It is obtained by transporting the verified distinct zero share of 85.7507 percent (the value used in version 21; other groups report higher certified shares since then), to short windows. The share 85.7507 percent is the counter we try to move toward 100 percent.

## Where things are

* versions/v22/ : version 22, PDF, Markdown source, supplementary data (zip) and SHA-256 list. Check with: cd versions/v22 && sha256sum -c 90_SHA256_v22.txt
* paper/A401172_law_IX_conditional_v21.tex : LaTeX source of version 21.
* PDF of version 21 and the record page: https://zenodo.org/records/25255811 , DOI 10.5281/zenodo.25255811 .
* data/certificates_v21.zip : numerical certificates (data only, no program code), with its own SHA-256 list inside.
* SHA256SUMS : checksums of the files in this repository.
* OPEN_PROBLEM.md : the exact missing step, what is known, and what has already been ruled out. Read this first.
* ROADMAP.md : next open steps and what each would change.
* code/ : community verification scripts. A small example checks the certificate checksums.
* CONTRIBUTING.md, CONTRIBUTORS.md, CODE_OF_CONDUCT.md, LICENSE.

## Cite and archive

The archived, citable version of this work lives on Zenodo: https://zenodo.org/records/25255811 (DOI 10.5281/zenodo.25255811). This repository is the open workbench around it. Citation metadata is in CITATION.cff.

## How to contribute

1. Read OPEN_PROBLEM.md, in particular the section "Already ruled out", so that you do not repeat a dead route.
2. Open an issue with one of the templates: proposal (a new route), proof step, counterexample, or question. Use Discussions for open conversation. Checking proofs, counterexamples, formalisation in Lean 4 and corrections to version 22 are all welcome through Issues and Pull Requests.
3. Send a pull request with a proof, a refutation, or a verification script. Rules are in CONTRIBUTING.md. Every accepted contribution is recorded with date and commit hash in CONTRIBUTORS.md as a record of priority.

Rafał Wiktorowicz (NovaraX), Braun SI with family AI
