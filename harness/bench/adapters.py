"""Adapters: tool output -> one diagnostic shape.

Every adapter returns:

    {"diagnostics": [ {code, message, file, line, severity} ], "tool_error": str|None}

Normalisations that are not obvious are documented here with the evidence that
forced them, because a silent normalisation is how a benchmark starts lying.

* mago JSON changed line numbering in 1.61.0 (#2768, #2769). Mago <= 1.60.2
  emits 0-based ``start.line`` without ``start.column`` (``start.line: 14`` for
  line 15 of ``cases/narrowing/is-int-on-string/src/repro.php``), while Mago
  >= 1.61.0 emits 1-based ``start.line`` alongside ``start.column``
  (``start.line: 15, start.column: 9``). The adapter therefore adds 1 only when
  ``start`` omits ``column`` so both historical and current Mago releases report
  1-based lines matching PHPStan and Psalm.
"""

from __future__ import annotations

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONTAINER_MOUNT = "/bench"


def _relative(path: str) -> str:
    """Reduce any absolute path to a repository-relative one."""
    for prefix in (CONTAINER_MOUNT + "/", ROOT + "/"):
        if path.startswith(prefix):
            return path[len(prefix):]
    return path.lstrip("/")


def _first_json_document(text: str):
    """Extract the first JSON document from a stream that may carry log noise."""
    decoder = json.JSONDecoder()
    for match in re.finditer(r"[\[{]", text):
        try:
            value, _ = decoder.raw_decode(text[match.start():])
            return value
        except ValueError:
            continue
    return None


def parse_phpstan(stdout: str, stderr: str) -> dict:
    payload = _first_json_document(stdout)
    if payload is None:
        return {"diagnostics": [], "tool_error": (stderr or stdout or "no output").strip()[:400]}
    diagnostics = []
    for path, entry in (payload.get("files") or {}).items():
        for message in entry.get("messages", []):
            diagnostics.append({
                "code": message.get("identifier") or "",
                "message": (message.get("message") or "").strip(),
                "file": _relative(path),
                "line": message.get("line"),
                "severity": "error" if not message.get("ignorable") else "warning",
            })
    errors = payload.get("errors") or []
    tool_error = None
    if errors:
        tool_error = "; ".join(str(item) for item in errors)[:400]
    return {"diagnostics": diagnostics, "tool_error": tool_error}


def parse_psalm(stdout: str, stderr: str) -> dict:
    payload = _first_json_document(stdout)
    if payload is None or isinstance(payload, dict):
        return {"diagnostics": [], "tool_error": (stderr or stdout or "no output").strip()[:400]}
    diagnostics = []
    for item in payload:
        diagnostics.append({
            "code": item.get("type") or "",
            "message": (item.get("message") or "").strip(),
            "file": _relative(item.get("file_path") or item.get("file_name") or ""),
            "line": item.get("line_from"),
            "severity": item.get("severity") or "error",
        })
    return {"diagnostics": diagnostics, "tool_error": None}


def parse_mago(stdout: str, stderr: str) -> dict:
    payload = _first_json_document(stdout)
    if payload is None or not isinstance(payload, dict) or "issues" not in payload:
        return {"diagnostics": [], "tool_error": (stderr or stdout or "no output").strip()[:400]}
    diagnostics = []
    for issue in payload.get("issues") or []:
        annotations = issue.get("annotations") or []
        primary = next(
            (ann for ann in annotations if isinstance(ann, dict) and ann.get("kind") == "Primary"),
            annotations[0] if annotations and isinstance(annotations[0], dict) else None,
        )
        span = (primary.get("span") if primary else None) or {}
        file_id = span.get("file_id") or {}
        start = span.get("start") or {}
        line = start.get("line")
        normalized_line = None
        if line is not None:
            normalized_line = int(line) if "column" in start else int(line) + 1
        diagnostics.append({
            "code": issue.get("code") or "",
            "message": (issue.get("message") or "").strip(),
            "file": _relative(file_id.get("path") or file_id.get("name") or ""),
            "line": normalized_line,
            "severity": (issue.get("level") or "error").lower(),
        })
    return {"diagnostics": diagnostics, "tool_error": None}


def parse_pzoom(stdout: str, stderr: str) -> dict:
    """Pinned Pzoom's --format flag is inert; require its complete console summary.

    Do not confuse an empty/truncated stream with a clean analysis. Header counts
    must agree with both error and info totals before accepting any diagnostics.
    """
    headers = re.findall(
        r'^(ERROR|INFO): (\w+) - (.+):(\d+):(\d+) - (.*)$', stdout, re.M)
    errors = re.findall(r'^(\d+) errors found$', stdout, re.M)
    infos = re.findall(r'^(\d+) other issues found\.$', stdout, re.M)
    expected_errors = int(errors[-1]) if errors else (0 if 'No errors found!' in stdout else None)
    expected_infos = int(infos[-1]) if infos else 0
    complete = re.search(r'^Checks took .+ seconds and used .+MB of memory$', stdout, re.M)
    if ('Scan error' in stderr or not complete or expected_errors is None
            or sum(row[0] == 'ERROR' for row in headers) != expected_errors
            or sum(row[0] == 'INFO' for row in headers) != expected_infos):
        return {"diagnostics": [], "tool_error":
                "incomplete or inconsistent Pzoom console report: " + (stderr or stdout)[:300]}
    return {"diagnostics": [
        {"code": code, "message": message, "file": _relative(path),
         "line": int(line), "severity": severity.lower()}
        for severity, code, path, line, column, message in headers], "tool_error": None}


ADAPTERS = {"phpstan": parse_phpstan, "psalm": parse_psalm, "mago": parse_mago,
            "pzoom": parse_pzoom}
