#!/usr/bin/env python3
"""Read-only audit for AI-training reservation files in a local repository."""

from pathlib import Path
import re
import sys

TOKENS = [
    "ClaudeBot",
    "anthropic-ai",
    "Claude-Web",
    "GPTBot",
    "Google-Extended",
    "Applebot-Extended",
    "CCBot",
    "Bytespider",
    "Meta-ExternalAgent",
]


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def blocked_tokens(text: str) -> set[str]:
    blocked: set[str] = set()
    current: list[str] = []
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            current = []
            continue
        if ":" not in line:
            continue
        key, value = [part.strip() for part in line.split(":", 1)]
        if key.lower() == "user-agent":
            current.append(value)
        elif key.lower() == "disallow" and value == "/":
            blocked.update(current)
    return blocked


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").expanduser().resolve()
    if not root.is_dir():
        print(f"FAIL repository directory missing: {root}")
        return 2

    notice = read(root / "NOTICE.md")
    robots_candidates = [root / "robots.txt", root / "templates" / "robots.txt"]
    ai_candidates = [root / "ai.txt", root / "templates" / "ai.txt"]
    robots = next((read(p) for p in robots_candidates if p.exists()), "")
    ai = next((read(p) for p in ai_candidates if p.exists()), "")
    blocked = blocked_tokens(robots)

    checks = {
        "NOTICE.md present": bool(notice),
        "AI training reservation present": bool(
            re.search(r"AI training|artificial intelligence", notice, re.I)
        ),
        "text and data mining reservation present": bool(
            re.search(r"text and data mining", notice, re.I)
        ),
        "robots.txt present": bool(robots),
        "ai.txt present": bool(ai),
    }
    for token in TOKENS:
        checks[f"robots blocks {token}"] = token in blocked

    failures = 0
    for name, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'} {name}")
        failures += 0 if passed else 1
    print(f"RESULT {len(checks) - failures}/{len(checks)} checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
