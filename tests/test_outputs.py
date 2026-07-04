import json
import re
from collections import Counter
from pathlib import Path

LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
REQUIRED_KEYS = {"total_requests", "unique_ips", "top_path"}
REQUEST_RE = re.compile(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH|OPTIONS)\s+(\S+)\s+HTTP/[^"\s]+"')


def _non_empty_log_lines():
    return [line.strip() for line in LOG_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]


def _expected_total_requests():
    return len(_non_empty_log_lines())


def _expected_unique_ips():
    return len({line.split()[0] for line in _non_empty_log_lines()})


def _expected_top_path():
    paths = Counter()
    for line in _non_empty_log_lines():
        match = REQUEST_RE.search(line)
        if match:
            paths[match.group(1)] += 1
    return paths.most_common(1)[0][0]


def _load_report():
    return json.loads(REPORT_PATH.read_text(encoding="utf-8"))


def test_criterion_1_report_exists_and_is_json_object():
    """Verifies instruction.md success criterion 1: /app/report.json exists and parses as a JSON object."""
    assert REPORT_PATH.exists(), "/app/report.json was not created"
    report = _load_report()
    assert isinstance(report, dict), "/app/report.json top-level JSON value must be an object"


def test_criterion_2_report_has_exact_required_keys():
    """Verifies instruction.md success criterion 2: the JSON object has exactly total_requests, unique_ips, and top_path."""
    report = _load_report()
    assert set(report.keys()) == REQUIRED_KEYS


def test_criterion_3_total_requests_matches_non_empty_log_lines():
    """Verifies instruction.md success criterion 3: total_requests is an integer count of non-empty log lines."""
    report = _load_report()
    assert isinstance(report.get("total_requests"), int) and not isinstance(report.get("total_requests"), bool)
    assert report["total_requests"] == _expected_total_requests()


def test_criterion_4_unique_ips_matches_distinct_first_tokens():
    """Verifies instruction.md success criterion 4: unique_ips is an integer count of distinct client IP first tokens."""
    report = _load_report()
    assert isinstance(report.get("unique_ips"), int) and not isinstance(report.get("unique_ips"), bool)
    assert report["unique_ips"] == _expected_unique_ips()


def test_criterion_5_top_path_matches_most_frequent_request_path():
    """Verifies instruction.md success criterion 5: top_path is the string most frequent HTTP request path."""
    report = _load_report()
    assert isinstance(report.get("top_path"), str)
    assert report["top_path"] == _expected_top_path()
