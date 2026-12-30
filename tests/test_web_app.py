import json
import subprocess
import sys
import threading
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
import urllib.error
import urllib.request
from unittest import mock

import web_app


class LocalDashboardSecurityTests(unittest.TestCase):
    def test_loopback_host_is_allowed(self):
        self.assertTrue(web_app.is_loopback_host("127.0.0.1:8765", 8765))
        self.assertTrue(web_app.is_loopback_host("localhost:8765", 8765))

    def test_non_loopback_host_is_rejected(self):
        for host in ("example.com:8765", "192.0.2.10:8765", "0.0.0.0:8765", ""):
            with self.subTest(host=host):
                self.assertFalse(web_app.is_loopback_host(host, 8765))

    def test_wrong_port_is_rejected(self):
        self.assertFalse(web_app.is_loopback_host("127.0.0.1:8080", 8765))

    def test_loopback_origin_is_allowed(self):
        self.assertTrue(web_app.is_loopback_origin("http://127.0.0.1:8765", 8765))
        self.assertTrue(web_app.is_loopback_origin("http://localhost:8765", 8765))
        self.assertTrue(web_app.is_loopback_origin(None, 8765))

    def test_external_or_wrong_origin_is_rejected(self):
        self.assertFalse(web_app.is_loopback_origin("https://example.com", 8765))
        self.assertFalse(web_app.is_loopback_origin("http://127.0.0.1:8080", 8765))
        self.assertFalse(web_app.is_loopback_origin("http://127.0.0.1:8765/path", 8765))

    def test_server_refuses_non_loopback_binding(self):
        for host in ("0.0.0.0", "192.0.2.10", "::1"):
            with self.subTest(host=host):
                with self.assertRaises(ValueError):
                    web_app.create_server(host, 8765)

    @mock.patch("web_app.subprocess.run")
    def test_scan_uses_fixed_command_without_shell(self, run):
        run.return_value = subprocess.CompletedProcess(args=[], returncode=0, stdout="IT RAN", stderr="")
        result = web_app.execute_scan()
        self.assertTrue(result["ok"])
        self.assertEqual(result["exit_code"], 0)
        args, kwargs = run.call_args
        self.assertEqual(args[0][0], sys.executable)
        self.assertTrue(args[0][1].endswith("umber_finch_check.py"))
        self.assertFalse(kwargs["shell"])
        self.assertEqual(kwargs["timeout"], web_app.SCAN_TIMEOUT_SECONDS)
        self.assertEqual(len(args[0]), 2)


class LocalDashboardHTTPTests(unittest.TestCase):
    def setUp(self):
        self.server = web_app.create_server(port=0)
        self.port = self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.base_url = "http://127.0.0.1:" + str(self.port)

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)

    def test_dashboard_is_served_locally(self):
        with urllib.request.urlopen(self.base_url + "/", timeout=3) as response:
            self.assertEqual(response.status, 200)
            self.assertIn(b"UMBER FINCH CHECK", response.read())

    def test_external_assets_are_served_with_static_content_types(self):
        for path, content_type, marker in (
            ("/styles.css", "text/css", b".shell"),
            ("/app.js", "text/javascript", b"setLanguage")
        ):
            with self.subTest(path=path):
                with urllib.request.urlopen(self.base_url + path, timeout=3) as response:
                    self.assertIn(content_type, response.headers.get("Content-Type", ""))
                    self.assertIn(marker, response.read())

    def test_health_endpoint(self):
        with urllib.request.urlopen(self.base_url + "/api/health", timeout=3) as response:
            self.assertEqual(json.loads(response.read().decode("utf-8"))["ok"], True)

    @mock.patch("web_app.execute_scan")
    def test_scan_endpoint_calls_fixed_scanner(self, scan):
        scan.return_value = {"ok": True, "exit_code": 1, "output": "NO TRACE FOUND", "error": ""}
        request = urllib.request.Request(
            self.base_url + "/api/scan", data=b"{}",
            headers={"Content-Type": "application/json"}, method="POST"
        )
        with urllib.request.urlopen(request, timeout=3) as response:
            payload = json.loads(response.read().decode("utf-8"))
        self.assertEqual(payload["output"], "NO TRACE FOUND")
        scan.assert_called_once_with()

    def test_scan_endpoint_rejects_browser_supplied_paths(self):
        request = urllib.request.Request(
            self.base_url + "/api/scan", data=b'{"path":"/etc/passwd"}',
            headers={"Content-Type": "application/json"}, method="POST"
        )
        with self.assertRaises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(request, timeout=3)
        self.assertEqual(error.exception.code, 400)

    def test_scan_endpoint_rejects_external_origin(self):
        request = urllib.request.Request(
            self.base_url + "/api/scan", data=b"{}",
            headers={
                "Content-Type": "application/json",
                "Origin": "http://attacker.example:" + str(self.port)
            },
            method="POST"
        )
        with self.assertRaises(urllib.error.HTTPError) as error:
            urllib.request.urlopen(request, timeout=3)
        self.assertEqual(error.exception.code, 403)


if __name__ == "__main__":
    unittest.main()


class DocumentationDiagramTests(unittest.TestCase):
    def test_architecture_and_workflow_diagrams_are_valid_svg(self):
        repository_root = Path(__file__).resolve().parents[1]
        svg_namespace = "{http://www.w3.org/2000/svg}"
        for relative_path in (
            "docs/images/architecture.svg",
            "docs/images/scan-workflow.svg",
        ):
            with self.subTest(path=relative_path):
                diagram = ET.parse(repository_root / relative_path).getroot()
                self.assertEqual(diagram.tag, svg_namespace + "svg")
                self.assertTrue(diagram.find(svg_namespace + "title").text)
                self.assertTrue(diagram.find(svg_namespace + "desc").text)
