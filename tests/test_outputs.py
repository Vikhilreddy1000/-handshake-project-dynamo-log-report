from pathlib import Path
import json

def test_report_exists():
    """The agent produced a report file."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_report_nonempty():
    """The report file is not empty."""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"
    
    
def test_total_requests():
    """The report contains the correct total number of requests."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report.get("total_requests") == 6, f"Expected 6 requests, got {report.get('total_requests')}"

def test_unique_ips():
    """The report contains the correct number of unique client IPs."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report.get("unique_ips") == 3, f"Expected 3 unique IPs, got {report.get('unique_ips')}"


def test_top_path():
    """The report contains the correct most popular path."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report.get("top_path") == "/index.html", f"Expected top path to be '/index.html', got '{report.get('top_path')}'"
