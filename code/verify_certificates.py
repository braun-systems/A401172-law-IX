"""Check SHA-256 of every member of the certificates archive against the
SHA256SUMS.txt inside it. Deterministic, standard library only.

Usage:
  python3 -I code/verify_certificates.py data/certificates_v21.zip
  python3 -I code/verify_certificates.py --selftest data/certificates_v21.zip
"""
import hashlib
import sys
import zipfile


def read_sums(z):
    name = [n for n in z.namelist() if n.endswith("SHA256SUMS.txt")][0]
    sums = {}
    for line in z.read(name).decode().splitlines():
        if line.strip():
            h, f = line.split(None, 1)
            sums[f.strip().lstrip("*")] = h
    return name, sums


def check(z, tamper=None):
    """Return list of (file, ok). tamper=(file) flips one byte of that file."""
    name, sums = read_sums(z)
    base = name.rsplit("/", 1)[0] + "/" if "/" in name else ""
    out = []
    for f, h in sorted(sums.items()):
        data = z.read(base + f)
        if tamper == f:
            data = bytes([data[0] ^ 1]) + data[1:]
        out.append((f, hashlib.sha256(data).hexdigest() == h))
    return out


def main(argv):
    selftest = "--selftest" in argv
    paths = [a for a in argv if not a.startswith("--")]
    if len(paths) < 1 or len(paths) > 1:
        print(__doc__)
        return 2
    with zipfile.ZipFile(paths[0]) as z:
        if selftest:
            _, sums = read_sums(z)
            res = check(z, tamper=sorted(sums)[0])
            rejected = any(not ok for _, ok in res)
            print("decoy rejected" if rejected else "DECOY ACCEPTED, checker is broken")
            return 0 if rejected else 1
        res = check(z)
        for f, ok in res:
            print(("OK   " if ok else "FAIL ") + f)
        return 0 if res and all(ok for _, ok in res) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
