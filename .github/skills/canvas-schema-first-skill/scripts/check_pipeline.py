from __future__ import annotations

import argparse
import ast
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Check skill Python scripts for syntax errors")
    parser.add_argument("path", nargs="?", default=".")
    args = parser.parse_args()

    root = Path(args.path).resolve() / "scripts"
    if not root.exists():
      print("MISSING scripts/")
      return 1

    for file_path in root.glob("*.py"):
        source = file_path.read_text(encoding="utf-8")
        try:
            ast.parse(source, filename=str(file_path))
        except SyntaxError as exc:
            print(f"SYNTAX_ERROR {file_path.name}:{exc.lineno}:{exc.msg}")
            return 1

    print("PIPELINE_OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
