from __future__ import annotations

import argparse
from pathlib import Path


REQUIRED_FILES = [
    "SKILL.md",
    "AGENTS.md",
    "README.md",
    "install.sh",
    "references/workflow.md",
    "references/file-contracts.md",
    "assets/sharepoint-schema.template.json",
    "assets/control-map.template.json",
    "assets/formula-validation-report.template.md",
    "evals/canvas-schema-first-skill.eval.md",
    "scripts/run_pipeline.py",
    "scripts/check_pipeline.py",
    "scripts/security_scan.py",
    "scripts/run_evals.py",
]


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate skill package structure")
    parser.add_argument("path", nargs="?", default=".")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    missing = [entry for entry in REQUIRED_FILES if not (root / entry).exists()]

    if missing:
        for item in missing:
            print(f"MISSING {item}")
        return 1

    skill_text = (root / "SKILL.md").read_text(encoding="utf-8")
    if "# /canvas-schema-first-skill" not in skill_text:
        print("INVALID SKILL.md heading")
        return 1

    print("VALID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
