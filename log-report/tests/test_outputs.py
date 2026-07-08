import json
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")


@pytest.fixture(scope="module")
def report():
    """Load and parse /app/report.json once for the value checks."""
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_is_valid_json():
    """Criterion 1: /app/report.json exists and contains valid JSON."""
    assert REPORT_PATH.exists(), "no report.json found at /app/report.json"
    with REPORT_PATH.open() as f:
        json.load(f)  # raises json.JSONDecodeError if the content is not valid JSON


def test_report_has_exact_keys(report):
    """Criterion 2: the report is a JSON object whose keys are exactly
    total_requests, unique_ips, and top_path."""
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_total_requests(report):
    """Criterion 3: total_requests equals the number of request lines in the log."""
    assert report["total_requests"] == 6


def test_unique_ips(report):
    """Criterion 4: unique_ips equals the number of distinct client IP addresses."""
    assert report["unique_ips"] == 3


def test_top_path(report):
    """Criterion 5: top_path equals the most frequently requested path."""
    assert report["top_path"] == "/index.html"
