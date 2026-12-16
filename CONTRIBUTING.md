# Contributing

You are welcome to propose routes, send proofs or refutations, report errors in version 21, and add verification code. Please read OPEN_PROBLEM.md first, in particular "Already ruled out".

## What a pull request must contain

1. A proof or a refutation with a clear statement of its hypotheses and exact scope: say what is assumed (RH, simplicity above a height, separation with a given B, and so on) and what is concluded.
2. A way to check it that someone else can run: a script using interval arithmetic (for example Arb or mpmath with interval or certified bounds), or a Lean 4 file that compiles against a stated version of the library. Say which command reproduces the check.
3. A short note stating which of the five sieves in OPEN_PROBLEM.md section 4.1 the argument passes and why, or why it avoids them.
4. For a refutation or a counterexample: the smallest input on which the claim fails, with a command that exhibits it.

## Code rules

Code goes in code/. It must be deterministic (fixed seeds, no clock dependence), come with the exact command to run it, and come with a decoy: an input that is deliberately wrong and that the script must reject. A checker without a decoy that fails is not accepted, because it has not been shown to be able to say no. See code/README.md.

## Records and review

* Every accepted contribution gets an entry in CONTRIBUTORS.md with the date and the hash of the merge commit, as a record of priority.
* Contributions go through independent review: at least one reviewer who did not write the contribution tries to break it before it is merged.
* The repository owner merges. A merge means the argument passed review, not that the problem is solved; claims of a full solution are announced separately after verification.

## Credit

Every contribution that is used gets credit by name:
* an entry in CONTRIBUTORS.md with date, commit hash and one line on what it added;
* a named acknowledgement in the next Zenodo version of the paper;
* co-authorship of that Zenodo version for a contribution that closes a step of ROADMAP.md or refutes a claim of the paper.
Proposals and counterexamples that save us from a dead route count as contributions too.

## Comments and proposals

Use the issue templates for proposals, proof steps, counterexamples and questions, and Discussions for open conversation. A proposal should name the sieve it passes and the cheapest test that could refute it.

## License of contributions

By contributing you agree that text and data are released under CC BY 4.0 and code under the MIT License, as in LICENSE. The license of the text follows the Zenodo record of version 21 (https://zenodo.org/records/25255811).

By taking part you also agree to CODE_OF_CONDUCT.md.
