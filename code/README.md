# code/

Place for verification scripts from the community: interval arithmetic (Python with mpmath or python-flint/Arb), and Lean 4 files.

Rules (see CONTRIBUTING.md):

* Deterministic: fixed seeds, no dependence on the clock or the network.
* Each script states the exact command to run it and the expected output.
* Each script includes a decoy: a deliberately wrong input that it must reject. Run it with the self-test option.
* Scripts are licensed under MIT.

## Example: verify_certificates.py

Checks the SHA-256 of every file inside data/certificates_v21.zip against the list SHA256SUMS.txt stored in the archive, and checks the repository SHA256SUMS.

```
python3 -I code/verify_certificates.py data/certificates_v21.zip
python3 -I code/verify_certificates.py --selftest data/certificates_v21.zip
```

The first command prints OK for each file and exits 0. The self-test flips one byte of one file in memory and requires the check to fail; it exits 0 only if the decoy is rejected.
