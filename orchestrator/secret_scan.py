#!/usr/bin/env python3
"""Fail-closed secret scan of staged files. Stdlib only.

Usage: secret_scan.py [--staged] [files...]
With no files (or --staged) scans `git diff --cached --name-only`.
Exit 1 if anything suspicious is found; prints file + reason (never values).
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BAD_NAMES = re.compile(r"(^|/)(\.env(\..*)?|.*\.(pem|key|p12|pfx)|id_rsa.*|credentials.*|.*secret.*)$", re.I)
ALLOW_NAMES = re.compile(r"\.env\.example$|secret_scan\.py$|git-workflow/SKILL\.md$", re.I)
PATTERNS = [
    ("private key block", re.compile(r"-----BEGIN (RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----")),
    ("github token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b|\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("openai-style key", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("aws access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("bearer token", re.compile(r"Authorization:\s*Bearer\s+[A-Za-z0-9._-]{16,}", re.I)),
    ("assigned secret", re.compile(r"(?i)\b(api[_-]?key|secret|password|passwd|access[_-]?token)\s*[:=]\s*['\"][^'\"\s]{8,}['\"]")),
]
PLACEHOLDER = re.compile(r"(?i)example|placeholder|your[_-]|xxxx|changeme|test|dummy|sample")

def scan_file(path):
    rel = str(path.relative_to(ROOT)) if path.is_absolute() else str(path)
    if ALLOW_NAMES.search(rel):
        return []
    hits = []
    if BAD_NAMES.search(rel):
        hits.append(f"{rel}: suspicious filename")
    try:
        text = (ROOT / rel).read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return hits
    for label, pat in PATTERNS:
        for m in pat.finditer(text):
            if PLACEHOLDER.search(m.group(0)):
                continue
            hits.append(f"{rel}: {label}")
            break
    return hits

def staged_files():
    out = subprocess.run(["git", "diff", "--cached", "--name-only"],
                         cwd=ROOT, capture_output=True, text=True)
    return [ROOT / line for line in out.stdout.splitlines() if line.strip()]

def main(argv):
    args = [a for a in argv if a != "--staged"]
    files = [Path(a) if Path(a).is_absolute() else ROOT / a for a in args] or staged_files()
    hits = [h for f in files if f.is_file() for h in scan_file(f)]
    if hits:
        print("SECRET SCAN FAILED — commit blocked:")
        for h in hits:
            print(" -", h)
        return 1
    print(f"secret scan clean ({len(files)} file(s))")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
