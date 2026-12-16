"""Unit tests for CodeQL alert comparison used by Slack notifications."""

from __future__ import annotations

import argparse
import importlib.util
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import ModuleType
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / ".github" / "scripts" / "codeql-slack-notify.py"


def _load_module() -> ModuleType:
    spec = importlib.util.spec_from_file_location("codeql_slack_notify", SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load module from {SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    sys.modules["codeql_slack_notify"] = module
    spec.loader.exec_module(module)
    return module


def _alert(
    number: int,
    state: str,
    *,
    rule_id: str = "py/example",
    description: str | None = "Example",
    security_severity: str | None = "high",
    path: str | None = "src/example.py",
    start_line: int | None = 10,
    html_url: str | None = None,
    fixed_at: str | None = None,
    dismissed_at: str | None = None,
    commit_sha: str | None = None,
    category: str | None = None,
) -> dict[str, Any]:
    instance: dict[str, Any] = {
        "ref": "refs/heads/master",
        "location": {
            "path": path,
            "start_line": start_line,
        },
    }
    if commit_sha is not None:
        instance["commit_sha"] = commit_sha
    if category is not None:
        instance["category"] = category
    return {
        "number": number,
        "state": state,
        "rule": {
            "id": rule_id,
            "description": description,
            "security_severity_level": security_severity,
            "severity": "error",
        },
        "most_recent_instance": instance,
        "html_url": html_url
        or f"https://github.com/example/repo/security/code-scanning/{number}",
        "created_at": "2026-01-01T00:00:00Z",
        "updated_at": "2026-01-02T00:00:00Z",
        "fixed_at": fixed_at,
        "dismissed_at": dismissed_at,
    }


def _analysis(commit_sha: str = "abc123", *, results: int | None = 7, category: str = "python") -> dict[str, Any]:
    payload: dict[str, Any] = {"commit_sha": commit_sha, "category": category}
    if results is not None:
        payload["results_count"] = results
    return payload


class CompareAlertsTests(unittest.TestCase):
    mod: ModuleType

    @classmethod
    def setUpClass(cls) -> None:
        cls.mod = _load_module()

    def test_no_change_open_remains_open(self) -> None:
        before = [_alert(1, "open")]
        after = [_alert(1, "open")]
        changes = self.mod.compare_alerts(before, after)
        self.assertEqual(changes["new"], [])
        self.assertEqual(changes["fixed"], [])
        self.assertEqual(changes["reappeared"], [])

    def test_new_alert(self) -> None:
        before: list[dict[str, Any]] = []
        after = [_alert(1, "open")]
        changes = self.mod.compare_alerts(before, after)
        self.assertEqual([a["number"] for a in changes["new"]], [1])
        self.assertEqual(changes["fixed"], [])
        self.assertEqual(changes["reappeared"], [])

    def test_fixed_alert(self) -> None:
        before = [_alert(1, "open")]
        after = [_alert(1, "fixed", fixed_at="2026-01-03T00:00:00Z")]
        changes = self.mod.compare_alerts(before, after)
        self.assertEqual([a["number"] for a in changes["fixed"]], [1])
        self.assertEqual(changes["new"], [])
        self.assertEqual(changes["reappeared"], [])

    def test_dismissed_alert_not_reported_as_fixed(self) -> None:
        before = [_alert(1, "open")]
        after = [_alert(1, "dismissed", dismissed_at="2026-01-03T00:00:00Z")]
        changes = self.mod.compare_alerts(before, after)
        self.assertEqual(changes["fixed"], [])
        self.assertEqual(changes["new"], [])
        self.assertEqual(changes["reappeared"], [])

    def test_multiple_changes_including_reappeared(self) -> None:
        before = [
            _alert(1, "open"),
            _alert(2, "open"),
            _alert(3, "fixed", fixed_at="2026-01-01T00:00:00Z"),
        ]
        after = [
            _alert(1, "fixed", fixed_at="2026-01-03T00:00:00Z"),
            _alert(2, "open"),
            _alert(3, "open"),
            _alert(4, "open"),
        ]
        changes = self.mod.compare_alerts(before, after)
        self.assertEqual([a["number"] for a in changes["fixed"]], [1])
        self.assertEqual([a["number"] for a in changes["reappeared"]], [3])
        self.assertEqual([a["number"] for a in changes["new"]], [4])

    def test_missing_optional_fields_do_not_raise(self) -> None:
        sparse: dict[str, Any] = {
            "number": 9,
            "state": "open",
            "rule": {},
            "most_recent_instance": {},
            "html_url": "https://github.com/example/repo/security/code-scanning/9",
        }
        before: list[dict[str, Any]] = []
        after = [sparse]
        changes = self.mod.compare_alerts(before, after)
        self.assertEqual([a["number"] for a in changes["new"]], [9])
        severity = self.mod.format_severity(sparse)
        self.assertEqual(severity, "UNKNOWN")
        location = self.mod.format_location(sparse)
        self.assertIsInstance(location, str)
        payload = self.mod.build_slack_payload(
            repository="example/repo",
            branch="master",
            changes=changes,
        )
        self.assertIn("blocks", payload)


class ScanReflectedTests(unittest.TestCase):
    mod: ModuleType

    @classmethod
    def setUpClass(cls) -> None:
        cls.mod = _load_module()

    def test_positive_results_require_an_alert_for_this_commit(self) -> None:
        analysis = [_analysis(results=7)]
        self.assertFalse(self.mod.scan_reflected([], [], analysis))
        listed = [_alert(1, "open", commit_sha="abc123", category="python")]
        self.assertTrue(self.mod.scan_reflected([], listed, analysis))

    def test_pending_results_count_is_not_a_clean_scan(self) -> None:
        self.assertFalse(self.mod.scan_reflected([], [], [_analysis(results=None)]))

    def test_clean_scan_waits_for_an_open_alert_to_be_fixed(self) -> None:
        before = [_alert(1, "open", commit_sha="old", category="python")]
        still_open = [_alert(1, "open", commit_sha="old", category="python")]
        fixed = [_alert(1, "fixed", commit_sha="old", category="python", fixed_at="2026-01-03T00:00:00Z")]
        analysis = [_analysis(results=0)]
        self.assertFalse(self.mod.scan_reflected(before, still_open, analysis))
        self.assertTrue(self.mod.scan_reflected(before, fixed, analysis))

    def test_other_categories_do_not_block_a_clean_scan(self) -> None:
        before = [_alert(1, "open", commit_sha="old", category="javascript")]
        after = [_alert(1, "open", commit_sha="old", category="javascript")]
        self.assertTrue(self.mod.scan_reflected(before, after, [_analysis(results=0, category="python")]))

    def test_stale_open_alert_blocks_even_when_a_new_alert_is_listed(self) -> None:
        before = [_alert(1, "open", commit_sha="old", category="python")]
        after = [
            _alert(1, "open", commit_sha="old", category="python"),
            _alert(2, "open", commit_sha="abc123", category="python"),
        ]
        self.assertFalse(self.mod.scan_reflected(before, after, [_analysis(results=1)]))


class WaitForAlertsTests(unittest.TestCase):
    mod: ModuleType

    @classmethod
    def setUpClass(cls) -> None:
        cls.mod = _load_module()

    def setUp(self) -> None:
        self._fetch = self.mod.fetch_code_scanning_alerts
        self._analyses = self.mod._analyses_for_commit
        self._sleep = self.mod.time.sleep
        self.mod.time.sleep = lambda _seconds: None

    def tearDown(self) -> None:
        self.mod.fetch_code_scanning_alerts = self._fetch
        self.mod._analyses_for_commit = self._analyses
        self.mod.time.sleep = self._sleep

    def _wait(self, attempts: int, *, before: str | None = None) -> int:
        args = argparse.Namespace(repository="example/repo", commit_sha="abc123", attempts=attempts, interval=0, before=before)
        return int(self.mod.cmd_wait(args))

    def test_empty_list_is_not_ready_when_the_analysis_has_results(self) -> None:
        self.mod._analyses_for_commit = lambda _repository, _commit: [_analysis(results=7)]
        self.mod.fetch_code_scanning_alerts = lambda _repository: self.mod.AlertFetch("ok", [])
        self.assertEqual(self._wait(3), 2)

    def test_absent_alert_list_is_retried(self) -> None:
        self.mod._analyses_for_commit = lambda _repository, _commit: [_analysis(results=7)]
        self.mod.fetch_code_scanning_alerts = lambda _repository: self.mod.AlertFetch("absent", [])
        self.assertEqual(self._wait(2), 2)

    def test_forbidden_alert_list_skips_the_report(self) -> None:
        self.mod._analyses_for_commit = lambda _repository, _commit: [_analysis(results=7)]
        self.mod.fetch_code_scanning_alerts = lambda _repository: self.mod.AlertFetch("forbidden", [])
        self.assertEqual(self._wait(2), 2)

    def test_wait_returns_only_after_the_alert_list_is_stable(self) -> None:
        partial = [_alert(1, "open", commit_sha="abc123", category="python")]
        full = [
            _alert(1, "open", commit_sha="abc123", category="python"),
            _alert(2, "open", commit_sha="abc123", category="python"),
        ]
        polls = [partial, full, full]
        seen = {"n": 0}

        def fetch(_repository: str) -> Any:
            alerts = polls[min(seen["n"], len(polls) - 1)]
            seen["n"] += 1
            return self.mod.AlertFetch("ok", alerts)

        self.mod._analyses_for_commit = lambda _repository, _commit: [_analysis(results=2)]
        self.mod.fetch_code_scanning_alerts = fetch
        self.assertEqual(self._wait(5), 0)
        self.assertEqual(seen["n"], 3)

    def test_one_reflected_poll_is_not_enough(self) -> None:
        listed = [_alert(1, "open", commit_sha="abc123", category="python")]
        self.mod._analyses_for_commit = lambda _repository, _commit: [_analysis(results=1)]
        self.mod.fetch_code_scanning_alerts = lambda _repository: self.mod.AlertFetch("ok", listed)
        self.assertEqual(self._wait(1), 2)

    def test_clean_scan_waits_until_a_fix_is_listed_twice(self) -> None:
        before_alert = _alert(1, "open", commit_sha="old", category="python")
        fixed = [_alert(1, "fixed", commit_sha="old", category="python", fixed_at="2026-01-03T00:00:00Z")]
        polls = [[before_alert], fixed, fixed]
        seen = {"n": 0}

        def fetch(_repository: str) -> Any:
            alerts = polls[min(seen["n"], len(polls) - 1)]
            seen["n"] += 1
            return self.mod.AlertFetch("ok", alerts)

        self.mod._analyses_for_commit = lambda _repository, _commit: [_analysis(results=0)]
        self.mod.fetch_code_scanning_alerts = fetch
        handle = tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False)
        try:
            self.mod.save_snapshot(handle.name, [before_alert])
            handle.close()
            self.assertEqual(self._wait(5, before=handle.name), 0)
        finally:
            os.unlink(handle.name)
        self.assertEqual(seen["n"], 3)


if __name__ == "__main__":
    unittest.main()
