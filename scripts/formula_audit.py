#!/usr/bin/env python3
"""Audit generated SVG pages for formula-like text that was not rendered.

The Academic PPT Master workflow renders selected LaTeX formulas to PNG assets before
Executor writes SVG pages. This script is a final guardrail: it scans visible
SVG text and reports formula-looking strings that should probably be formula
assets instead of plain text.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import dataclass, asdict
from pathlib import Path


SVG_NS = "http://www.w3.org/2000/svg"

FORMULA_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("latex-control", re.compile(r"\\(?:frac|sqrt|sum|int|lim|prod|operatorname|mathrm)\b")),
    ("superscript-or-subscript", re.compile(r"[A-Za-z0-9)\]}]\s*[\^_]\s*[A-Za-z0-9{]")),
    ("radical", re.compile(r"√\s*[A-Za-z0-9_(]")),
    ("attention-formula", re.compile(r"\b(?:Attention|MultiHead)\s*\(|\b(?:softmax|Concat|head_i)\b|QK\^T")),
    ("positional-encoding", re.compile(r"\bPE_\(|\b(?:sin|cos)\s*\(")),
    ("greek-or-math-symbol", re.compile(r"[βϵε∞∑∫≈≤≥≠∈]")),
    ("dimension-symbol", re.compile(r"\bd_(?:k|v|model|ff)\b|\bW\^(?:Q|K|V|O)\b")),
]

BENIGN_PATTERNS: list[re.Pattern[str]] = [
    re.compile(r"^\s*$"),
    re.compile(r"^\d{1,2}\s*/\s*\d{1,2}$"),
    re.compile(r"^[Pp]\d{1,2}(?:\s*[-–]\s*[Pp]\d{1,2})?$"),
    re.compile(r"^arXiv[:\s]"),
    re.compile(r"^DOI[:\s]", re.I),
    re.compile(r"^https?://"),
]


@dataclass
class Finding:
    file: str
    text: str
    reason: str
    line: int | None = None
    element_id: str | None = None


def _local_name(tag: str) -> str:
    if "}" in tag:
        return tag.rsplit("}", 1)[1]
    return tag


def _iter_text_elements(root: ET.Element) -> list[ET.Element]:
    return [elem for elem in root.iter() if _local_name(elem.tag) == "text"]


def _text_content(elem: ET.Element) -> str:
    return "".join(elem.itertext()).strip()


def _line_number(svg_text: str, snippet: str) -> int | None:
    if not snippet:
        return None
    idx = svg_text.find(snippet)
    if idx < 0:
        return None
    return svg_text.count("\n", 0, idx) + 1


def _is_benign(text: str) -> bool:
    compact = " ".join(text.split())
    return any(pattern.search(compact) for pattern in BENIGN_PATTERNS)


def _formula_reason(text: str) -> str | None:
    compact = " ".join(text.split())
    if _is_benign(compact):
        return None
    for label, pattern in FORMULA_PATTERNS:
        if pattern.search(compact):
            return label
    return None


def scan_svg(svg_path: Path, project_path: Path) -> list[Finding]:
    raw = svg_path.read_text(encoding="utf-8", errors="replace")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return [
            Finding(
                file=svg_path.relative_to(project_path).as_posix(),
                text="<parse-error>",
                reason=f"xml-parse-error: {exc}",
            )
        ]

    findings: list[Finding] = []
    for elem in _iter_text_elements(root):
        text = _text_content(elem)
        reason = _formula_reason(text)
        if not reason:
            continue
        findings.append(
            Finding(
                file=svg_path.relative_to(project_path).as_posix(),
                text=text,
                reason=reason,
                line=_line_number(raw, text),
                element_id=elem.get("id"),
            )
        )
    return findings


def scan_project(project_path: Path, dirs: list[str]) -> list[Finding]:
    findings: list[Finding] = []
    for dir_name in dirs:
        svg_dir = project_path / dir_name
        if not svg_dir.exists():
            continue
        for svg_path in sorted(svg_dir.glob("*.svg")):
            findings.extend(scan_svg(svg_path, project_path))
    return findings


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Audit SVG output for formula-like text that should be rendered."
    )
    parser.add_argument("project_path", type=Path, help="Project directory")
    parser.add_argument(
        "--dirs",
        default="svg_output",
        help="Comma-separated SVG directories relative to the project (default: svg_output)",
    )
    parser.add_argument(
        "--json-out",
        type=Path,
        default=None,
        help="Optional path for a JSON findings report",
    )
    parser.add_argument(
        "--warn-only",
        action="store_true",
        help="Print findings but return success",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    project_path = args.project_path.resolve()
    if not project_path.is_dir():
        print(f"Error: project directory not found: {project_path}", file=sys.stderr)
        return 1

    dirs = [part.strip() for part in args.dirs.split(",") if part.strip()]
    findings = scan_project(project_path, dirs)

    if args.json_out:
        out_path = args.json_out
        if not out_path.is_absolute():
            out_path = project_path / out_path
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(
            json.dumps([asdict(item) for item in findings], indent=2, ensure_ascii=False)
            + "\n",
            encoding="utf-8",
        )

    if findings:
        print(
            f"Formula audit found {len(findings)} formula-like text item(s):",
            file=sys.stderr,
        )
        for item in findings:
            location = item.file
            if item.line:
                location += f":{item.line}"
            print(f"- {location} [{item.reason}] {item.text}", file=sys.stderr)
        return 0 if args.warn_only else 2

    print("Formula audit passed: no formula-like text found.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
