import json
import threading
import time
import urllib.request
import unittest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from server import Handler, APP_NAME, VARIANT  # noqa: E402
from http.server import HTTPServer  # noqa: E402


class AlertsServiceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        time.sleep(0.2)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def _get(self, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{self.port}{path}") as r:
            return r.status, json.loads(r.read())

    def test_health(self):
        code, body = self._get("/health")
        self.assertEqual(code, 200)
        self.assertEqual(body["status"], "ok")

    def test_version_app_name(self):
        _, body = self._get("/version")
        self.assertEqual(body["app"], APP_NAME)

    def test_version_variant(self):
        _, body = self._get("/version")
        self.assertEqual(body["variant"], VARIANT)

    def test_version_release(self):
        _, body = self._get("/version")
        self.assertIn("release", body)

    def test_alerts_list(self):
        _, body = self._get("/alerts")
        self.assertGreaterEqual(len(body["alerts"]), 2)

    def test_alerts_fields(self):
        _, body = self._get("/alerts")
        for a in body["alerts"]:
            self.assertIn("device", a)
            self.assertIn("level", a)

    def test_404(self):
        try:
            self._get("/nope")
        except urllib.error.HTTPError as e:
            self.assertEqual(e.code, 404)
        else:
            self.fail("expected 404")


if __name__ == "__main__":
    unittest.main()