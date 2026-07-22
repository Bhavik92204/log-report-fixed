"""Verifier for dynamo/log-report.

Each test maps 1:1 to a numbered success criterion in instruction.md.
Expected values are derived from the fixed environment/access.log:
6 requests, 3 distinct IPs (192.168.0.1, 192.168.0.2, 10.0.0.5),
and /index.html requested 3 times (most frequent path).
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_valid_json_with_exact_keys():
    """Criterion 1: /app/report.json exists and is valid JSON containing
    exactly the keys total_requests, unique_ips, and top_path."""
    assert REPORT.exists(), "no /app/report.json found"
    data = _load()
    assert isinstance(data, dict), "report must be a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"unexpected keys: {sorted(data.keys())}"
    )


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty lines
    in /app/access.log (6)."""
    assert _load()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP
    addresses in the log (3)."""
    assert _load()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path equals the most frequently requested path
    in the log (/index.html, requested 3 times)."""
    assert _load()["top_path"] == "/index.html"
