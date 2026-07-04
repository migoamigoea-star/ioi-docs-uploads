from __future__ import annotations

import argparse
from pathlib import Path


def validate_eval_file(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    return "## Binary Checks" in text and "## Golden Cases" in text


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate bundled evals")
    parser.add_argument("--validate", action="store_true")
    args = parser.parse_args()

    if not args.validate:
        print("Use --validate")
        return 1

    root = Path(__file__).resolve().parents[1]
    eval_file = root / "evals" / "canvas-schema-first-skill.eval.md"

    if not eval_file.exists():
        print("MISSING eval spec")
        return 1

    if not validate_eval_file(eval_file):
        print("INVALID eval spec")
        return 1

    print("VALID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
