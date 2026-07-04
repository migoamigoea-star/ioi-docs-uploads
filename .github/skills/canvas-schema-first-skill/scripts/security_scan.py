from __future__ import annotations

import argparse
import re
from pathlib import Path


SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z\\-_]{20,}"),
    re.compile(r"-----BEGIN (RSA|DSA|EC|OPENSSH) PRIVATE KEY-----"),
]


def should_scan(path: Path) -> bool:
    return path.suffix in {".md", ".py", ".json", ".sh"}


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan the skill for obvious secrets")
    parser.add_argument("path", nargs="?", default=".")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    findings: list[str] = []

    for file_path in root.rglob("*"):
        if not file_path.is_file() or not should_scan(file_path):
            continue
        text = file_path.read_text(encoding="utf-8")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                findings.append(str(file_path.relative_to(root)))
                break

    if findings:
        for finding in findings:
            print(f"SECRET_PATTERN {finding}")
        return 1

    print("CLEAN")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
