from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def repo_root_from_script(script_path: Path) -> Path:
    return script_path.resolve().parents[4]


def find_metadata_root(repo_root: Path) -> Path:
    return repo_root / "ioicodeapp" / "canvas-apps" / "metadata"


def build_schema_gap(form_code: str, screen: str, prop: str, reason: str, suggestion: str) -> str:
    return "\n".join(
        [
            "SCHEMA_GAP:",
            f"- FormCode: {form_code}",
            f"- Screen: {screen}",
            f"- Missing field: unknown",
            f"- Formula property: {prop}",
            f"- Why it is needed: {reason}",
            f"- Suggested SharePoint column to verify: {suggestion}",
        ]
    )


def summarize_fields(schema: dict[str, Any], controls: dict[str, Any]) -> str:
    fields = schema.get("fields", [])
    control_rows = controls.get("controls", [])
    lines = [
        "# Schema-First Summary",
        "",
        f"- FormCode: {schema.get('formCode', 'unknown')}",
        f"- Screen: {controls.get('screen', 'unknown')}",
        f"- Primary List: {schema.get('primaryList', {}).get('powerAppsDataSourceName', 'unknown')}",
        f"- Fields Loaded: {len(fields)}",
        f"- Controls Loaded: {len(control_rows)}",
        "",
        "## Field Index",
    ]
    for field in fields:
        lines.append(
            f"- {field.get('powerFxName', field.get('displayName', 'unknown'))}: "
            f"{field.get('sharePointType', 'unknown')} / {field.get('patchPattern', 'unknown')}"
        )
    lines.append("")
    lines.append("## Control Index")
    for control in control_rows:
        lines.append(
            f"- {control.get('controlName', 'unknown')} -> "
            f"{control.get('field', 'unknown')} ({control.get('property', 'unknown')})"
        )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Schema-first Canvas metadata pipeline")
    parser.add_argument("--form-code", required=True)
    parser.add_argument("--screen", required=True)
    parser.add_argument("--property", required=True)
    args = parser.parse_args()

    repo_root = repo_root_from_script(Path(__file__))
    metadata_root = find_metadata_root(repo_root)

    schema_path = metadata_root / "sharepoint" / f"{args.form_code}.schema.json"
    controls_path = metadata_root / "controls" / f"{args.form_code}.controls.json"

    if not schema_path.exists():
        print(
            build_schema_gap(
                args.form_code,
                args.screen,
                args.property,
                "The SharePoint schema file is missing.",
                f"{args.form_code}.schema.json",
            )
        )
        return 2

    if not controls_path.exists():
        print(
            build_schema_gap(
                args.form_code,
                args.screen,
                args.property,
                "The control map file is missing.",
                f"{args.form_code}.controls.json",
            )
        )
        return 3

    schema = load_json(schema_path)
    controls = load_json(controls_path)
    print(summarize_fields(schema, controls))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
