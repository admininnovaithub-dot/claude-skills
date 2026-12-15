#!/usr/bin/env python3
"""Scan a folder/repo for likely secrets. Prints location + type + length, never the value.

  scan_secrets.py PATH [--no-git]
Exit 1 if findings, 0 if clean.
"""
import os, re, subprocess, sys, pathlib

PATTERNS = [
    ("github-token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b|github_pat_[A-Za-z0-9_]{30,}")),
    ("api-key-sk", re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b")),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("telegram-bot-token", re.compile(r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b")),
    ("slack-token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}\b")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("url-credentials", re.compile(r"https?://[^/\s:@]+:[^/\s@]{3,}@")),
    ("password-assign", re.compile(r"(?i)\b(?:password|passwd|secret|api[_-]?key|token)\b\s*[:=]\s*['\"][^'\"\s$<{]{8,}['\"]")),
]
SKIP_DIRS = {".git", "node_modules", "vendor", "dist", "build", ".next", "__pycache__", ".venv", "venv", "storage", ".gradle", ".idea"}
SKIP_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".pdf", ".zip", ".gz", ".mp4", ".mp3", ".wav", ".woff", ".woff2", ".ttf", ".apk", ".aab", ".jar", ".class", ".so", ".dll", ".exe", ".lock", ".map"}
PLACEHOLDER = re.compile(r"(?i)(your[_-]|example|changeme|placeholder|xxxx|\*{3,}|<.*>|dummy|sample)")


def scan_file(path, rel, out):
    try:
        if path.stat().st_size > 1_000_000: return
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return
    for i, line in enumerate(text.splitlines(), 1):
        if len(line) > 2000: continue
        for kind, rx in PATTERNS:
            m = rx.search(line)
            if m and not PLACEHOLDER.search(m.group(0)):
                out.append((f"{rel}:{i}", kind, len(m.group(0))))


def scan_git(root, out):
    git = root / ".git"
    if not git.exists(): return
    try:
        remotes = subprocess.run(["git", "-C", str(root), "remote", "-v"], capture_output=True, text=True, timeout=20).stdout
        seen = set()
        for line in remotes.splitlines():
            if re.search(r"https?://[^/\s]+:[^/\s@]+@|x-access-token", line) and line.split()[0] not in seen:
                seen.add(line.split()[0])
                out.append((".git/config (remote " + line.split()[0] + ")", "remote-url-credentials", 0))
        tracked = subprocess.run(["git", "-C", str(root), "ls-files"], capture_output=True, text=True, timeout=30).stdout.splitlines()
        for f in tracked:
            b = os.path.basename(f)
            if (b == ".env" or (b.startswith(".env.") and not b.endswith((".example", ".sample", ".dist")))):
                out.append((f, "tracked-env-file", 0))
    except (OSError, subprocess.SubprocessError):
        pass


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    if not args: print(__doc__); return 2
    root = pathlib.Path(args[0]).resolve()
    out = []
    if root.is_file():
        scan_file(root, root.name, out)
    else:
        if "--no-git" not in argv: scan_git(root, out)
        for dp, dns, fns in os.walk(root):
            dns[:] = [d for d in dns if d not in SKIP_DIRS]
            for fn in fns:
                p = pathlib.Path(dp) / fn
                if p.suffix.lower() in SKIP_EXT: continue
                scan_file(p, str(p.relative_to(root)), out)
    print(f"secret scan: {len(out)} finding(s) in {root}")
    for loc, kind, n in out:
        print(f"  {loc}  {kind}" + (f"  len={n}" if n else ""))
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
