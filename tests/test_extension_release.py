import importlib.util
import json
import sys
import tempfile
import unittest
from types import SimpleNamespace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import audit_extension
import generate_extension_acceptance
import package_extension
import collect_exact_checks


class ExtensionReleaseTests(unittest.TestCase):
    def fixture(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        (root / "licenses").mkdir()
        (root / "_locales" / "en").mkdir(parents=True)
        (root / "_locales" / "zh_CN").mkdir(parents=True)
        manifest = {
            "manifest_version": 3,
            "name": "__MSG_extensionName__",
            "description": "__MSG_extensionDescription__",
            "default_locale": "en",
            "version": "0.1.2",
            "version_name": "0.1.0-alpha.3",
            "permissions": ["activeTab", "scripting", "storage"],
            "action": {"default_popup": "popup.html"},
            "background": {"service_worker": "service-worker.js"},
            "content_security_policy": {"extension_pages": "script-src 'self'; object-src 'self';"},
        }
        (root / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        for locale, label in (("en", "Fixture"), ("zh_CN", "测试扩展")):
            (root / "_locales" / locale / "messages.json").write_text(
                json.dumps({
                    "extensionName": {"message": label},
                    "extensionDescription": {"message": label + " description"},
                }),
                encoding="utf-8",
            )
        (root / "popup.html").write_text("<script src=\"popup.js\"></script>", encoding="utf-8")
        (root / "popup.js").write_text(
            "chrome.storage.local; const SENSITIVE_HINTS='password email';"
            "if (sender.id !== chrome.runtime.id) throw Error('FIELD_NOT_EMPTY');"
            "const key='nickspeare.preferences.v1'; replaceExisting;",
            encoding="utf-8",
        )
        (root / "service-worker.js").write_text("chrome.runtime.id;\n", encoding="utf-8")
        (root / "licenses" / "LICENSE").write_text("AGPL-3.0-or-later\n", encoding="utf-8")
        (root / "SOURCE.md").write_text("https://github.com/styayur/Nickspeare\n", encoding="utf-8")
        (root / "licenses" / "DATA_SOURCES.md").write_text(
            "CC BY-NC 3.0 noncommercial attribution\n", encoding="utf-8"
        )
        return root

    def test_audit_passes_minimal_fixture_and_detects_host_permission(self):
        root = self.fixture()
        self.assertEqual(audit_extension.audit(root)["status"], "PASS")
        manifest_path = root / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["host_permissions"] = ["https://example.com/*"]
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        report = audit_extension.audit(root)
        self.assertEqual(report["status"], "FAIL")
        self.assertIn("noHostPermissions", report["blockers"][0])

    def test_zip_entry_validation_rejects_traversal_and_missing_runtime_files(self):
        manifest = {"icons": {"16": "icon.png"}}
        problems = package_extension.validate_entries(["manifest.json", "../private.txt", "icon.png"], manifest)
        self.assertTrue(any("unsafe path" in problem for problem in problems))
        self.assertTrue(any("missing runtime files" in problem for problem in problems))

    def test_coverage_and_node_logs_are_parsed_with_thresholds(self):
        node = "ℹ tests 10\nℹ pass 10\nℹ fail 0\n"
        self.assertEqual(generate_extension_acceptance.parse_node(node)["status"], "PASS")
        tap = "# tests 19\n# pass 19\n# fail 0\n"
        tap_result = generate_extension_acceptance.parse_node(tap)
        self.assertEqual(tap_result["status"], "PASS")
        self.assertEqual((tap_result["tests"], tap_result["passed"], tap_result["failed"]), (19, 19, 0))
        coverage = "all files | 85.00 | 80.00 | 90.00 |\n"
        self.assertEqual(generate_extension_acceptance.parse_coverage(coverage)["status"], "PASS")
        below = "all files | 50.00 | 50.00 | 50.00 |\n"
        self.assertEqual(generate_extension_acceptance.parse_coverage(below)["status"], "FAIL")

    def test_exact_check_collector_accepts_complete_codeql_analyze_jobs(self):
        def check(name, conclusion="success", status="completed"):
            return {
                "name": name,
                "status": status,
                "conclusion": conclusion,
                "html_url": f"https://example.test/{name}",
                "app": {"slug": "github-actions"},
            }

        names = collect_exact_checks.CODEQL_ANALYZE_CHECKS
        complete = collect_exact_checks.latest_runs([check(name) for name in names])
        summary = collect_exact_checks.summarize_codeql(complete)
        self.assertEqual(summary["status"], "PASS")
        self.assertEqual(summary["source"], "github-actions")

        partial = collect_exact_checks.latest_runs([check(name) for name in names[:-1]])
        self.assertNotEqual(collect_exact_checks.summarize_codeql(partial)["status"], "PASS")

        failed = collect_exact_checks.latest_runs([check(name) for name in names[:-1]] + [check(names[-1], conclusion="failure")])
        self.assertEqual(collect_exact_checks.summarize_codeql(failed)["status"], "FAIL")

    def test_edge_evidence_uses_edge_version_and_requires_coronation(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as folder:
            path = Path(folder) / "report.json"
            checks = {name: {"status": "PASS"} for name in generate_extension_acceptance.REQUIRED_BROWSER_CHECKS}
            report = {"status": "PASS", "browser": "msedge", "checks": checks,
                      "userAgent": "Mozilla/5.0 Chrome/156.0.0.0 Safari/537.36 Edg/157.0.0.0"}
            path.write_text(json.dumps(report))
            result = generate_extension_acceptance.browser_result(path)
            self.assertEqual(result["version"], "157.0.0.0")
            self.assertEqual(result["status"], "PASS")
            del checks["coronation"]
            path.write_text(json.dumps(report))
            self.assertEqual(generate_extension_acceptance.browser_result(path)["status"], "FAIL")

    def test_exact_governance_requires_native_extension_check_on_this_commit(self):
        root = self.fixture()
        report = root / "checks.json"
        args = SimpleNamespace(exact_checks=report, commit="a" * 40, codeql_url="")
        extension = {"source": "github-actions", "status": "PASS", "url": "https://example.test/run"}
        evidence = {"repo": "styayur/Nickspeare", "sha": args.commit, "status": "PASS",
                    "checks": {"extension": extension}}
        report.write_text(json.dumps(evidence))
        generate_extension_acceptance.apply_exact_checks(args)
        self.assertEqual(args.governance_status, "PASS")
        for update in ({"sha": "b" * 40}, {"status": "FAIL"}, {"checks": {}},
                       {"repo": "example/other"}, {"checks": {"extension": {**extension, "source": "other"}}}):
            with self.subTest(update=update):
                report.write_text(json.dumps({**evidence, **update}))
                generate_extension_acceptance.apply_exact_checks(args)
                self.assertEqual(args.governance_status, "FAIL")

    def test_newer_failed_codeql_run_does_not_reuse_old_success(self):
        old = {"name": "CodeQL", "started_at": "2026-11-08T12:00:00Z", "status": "completed",
               "conclusion": "success", "app": {"slug": "github-advanced-security"}}
        new = {**old, "started_at": "2026-11-08T13:00:00Z", "conclusion": "failure"}
        for runs in ([old, new], [new, old]):
            self.assertEqual(collect_exact_checks.summarize_codeql(
                collect_exact_checks.latest_runs(runs))["status"], "FAIL")

    def test_release_workflow_is_tag_scoped_prerelease_and_non_overwriting(self):
        workflow = (ROOT / ".github" / "workflows" / "extension-release.yml").read_text(encoding="utf-8")
        self.assertIn("tags: ['extension-v*.*.*']", workflow)
        self.assertIn("prerelease: true", workflow)
        self.assertIn("make_latest: false", workflow)
        self.assertIn("Refuse to overwrite an existing release", workflow)
        self.assertIn("collect_exact_checks.py", workflow)
        self.assertNotIn("--governance-status PASS", workflow)
        self.assertIn("extension-acceptance.json", workflow)
        self.assertNotIn("permissions: write-all", workflow)

    def test_release_checks_require_native_evidence_without_retired_scanner(self):
        names = ("build", "browser", "extension", "python (3.9)", "python (3.12)", "python (3.14)", "CodeQL")
        complete = {name: {
            "name": name, "status": "completed", "conclusion": "success",
            "app": {"slug": "github-actions"},
        } for name in names}
        summaries, pending = collect_exact_checks.summarize_required(complete)
        self.assertEqual(pending, [])
        self.assertTrue(all(item["status"] == "PASS" for item in summaries.values()))
        for name in names:
            with self.subTest(missing=name):
                incomplete = {key: value for key, value in complete.items() if key != name}
                self.assertTrue(collect_exact_checks.summarize_required(incomplete)[1])
            with self.subTest(failed=name):
                failed = {**complete, name: {**complete[name], "conclusion": "failure"}}
                self.assertTrue(collect_exact_checks.summarize_required(failed)[1])


if __name__ == "__main__":
    unittest.main()
