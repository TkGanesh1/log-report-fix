import json
from pathlib import Path

def test_report_exists():
    """Verifies success criterion 6: report is written to /app/report.json."""
    assert Path("/app/report.json").exists()

def test_valid_json_structure():
    """Verifies success criterion 5: report is valid JSON and contains required fields."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert "total_requests" in report
    assert "unique_ips" in report
    assert "top_path" in report

def test_total_requests():
    """Verifies success criterion 2: total number of requests."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["total_requests"] == 6

def test_unique_ips():
    """Verifies success criterion 3: unique client IP addresses."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["unique_ips"] == 3

def test_top_path():
    """Verifies success criterion 4: most frequently requested URL path."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["top_path"] == "/index.html"