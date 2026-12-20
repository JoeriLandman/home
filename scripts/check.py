#!/usr/bin/env python3
"""Repo checks for home. CI runs the same script.

usage: python3 scripts/check.py [check ...]

Checks (all when none is named):
  emdash   no em dash in any tracked text file
  links    every relative Markdown link, inline or reference style, resolves to a file or folder
           in the repo
  privacy  no e-mail address, token-like secret or home folder path

Only files that git tracks or would track (untracked but not ignored) are checked, so local/ is
never read. Exit status 1 when any check finds a problem.
"""
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
IN_CI = os.environ.get("GITHUB_ACTIONS") == "true"

EM_DASH = chr(0x2014)
EM_DASH_ENTITY = "&" + "mdash;"

EMAIL = re.compile(r"\b([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+\.[A-Za-z]{2,})\b(:?)")
EMAIL_ALLOWED_DOMAINS = ("example.com", "example.org", "example.net", "users.noreply.github.com")
SECRETS = [
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{40,})\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("API key", re.compile(r"\bsk-[A-Za-z0-9_-]{32,}\b")),
    ("private key", re.compile(r"-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----")),
]
HOME_PATH = re.compile(r"(?<![\w.~])/(?:Users|home)/(?!runner\b)[A-Za-z0-9._-]+")

MD_LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
MD_REF_DEF = re.compile(r"^\s{0,3}\[(?!\^)[^\]]+\]:\s*<?([^\s>]+)>?")
URL_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
CODE_SPAN = re.compile(r"(`+)(?:(?!\1).)+?\1")
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")


class Report:
    def __init__(self):
        self.errors = 0

    def error(self, check, path, line, message):
        self.errors += 1
        if IN_CI:
            print(f"::error file={path},line={line},title={check}::{message}")
        else:
            print(f"{path}:{line}: [{check}] {message}")


def repo_files():
    out = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        check=True,
        capture_output=True,
    ).stdout
    paths = sorted({p for p in out.decode().split("\0") if p})
    return [p for p in paths if (ROOT / p).is_file()]


def text_files(files):
    for path in files:
        try:
            yield path, (ROOT / path).read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue


def lines_of(text):
    return text.replace("\r\n", "\n").split("\n")


def markdown_lines(text):
    """Yield (line number, line) for Markdown prose, leaving out fenced blocks and code spans."""
    fence = None
    for number, line in enumerate(lines_of(text), 1):
        match = FENCE.match(line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
                continue
            if marker[0] == fence[0] and len(marker) >= len(fence) and not line.strip()[len(marker):].strip():
                fence = None
                continue
        if fence is None:
            yield number, CODE_SPAN.sub("", line)


def check_emdash(files, report):
    for path, text in text_files(files):
        for number, line in enumerate(lines_of(text), 1):
            if EM_DASH in line or EM_DASH_ENTITY in line:
                report.error("emdash", path, number, "em dash: use a comma, colon, parentheses or a period")


def check_link_target(path, number, base, target, report):
    if URL_SCHEME.match(target) or target.startswith("#"):
        return
    clean = unquote(target.split("#", 1)[0].split("?", 1)[0])
    if not clean:
        return
    resolved = ((ROOT / clean.lstrip("/")) if clean.startswith("/") else (base / clean)).resolve()
    if ROOT not in resolved.parents and resolved != ROOT:
        report.error("links", path, number, f"link leaves the repo: {target}")
    elif not resolved.exists():
        report.error("links", path, number, f"link does not resolve: {target}")


def check_links(files, report):
    for path, text in text_files(files):
        if not path.endswith(".md"):
            continue
        base = (ROOT / path).parent
        for number, line in markdown_lines(text):
            for match in MD_LINK.finditer(line):
                check_link_target(path, number, base, match.group(1), report)
            definition = MD_REF_DEF.match(line)
            if definition:
                check_link_target(path, number, base, definition.group(1), report)


def email_allowed(local_part, domain, colon):
    if colon and local_part == "git":
        return True
    domain = domain.lower()
    return any(domain == d or domain.endswith("." + d) for d in EMAIL_ALLOWED_DOMAINS)


def check_privacy(files, report):
    for path, text in text_files(files):
        for number, line in enumerate(lines_of(text), 1):
            for match in EMAIL.finditer(line):
                if not email_allowed(match.group(1), match.group(2), match.group(3)):
                    report.error("privacy", path, number, "e-mail address")
            for label, pattern in SECRETS:
                if pattern.search(line):
                    report.error("privacy", path, number, f"looks like a {label}")
            if HOME_PATH.search(line):
                report.error("privacy", path, number, "home folder path: write ~ instead")


CHECKS = {"emdash": check_emdash, "links": check_links, "privacy": check_privacy}


def main(argv):
    names = argv or list(CHECKS)
    unknown = [n for n in names if n not in CHECKS]
    if unknown:
        sys.exit(f"unknown check: {', '.join(unknown)} (known: {', '.join(CHECKS)})")
    files = repo_files()
    report = Report()
    for name in names:
        before = report.errors
        CHECKS[name](files, report)
        found = report.errors - before
        print(f"{name}: {'ok' if not found else f'{found} problem(s)'}")
    return 1 if report.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
