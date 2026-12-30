import threading
import unittest
import unittest.mock
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

import server


class ServerTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = ThreadingHTTPServer(("127.0.0.1", 0), server.Handler)
        cls.base = f"http://127.0.0.1:{cls.httpd.server_address[1]}"
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def get(self, path):
        with urllib.request.urlopen(self.base + path) as r:
            return r.status, r.read().decode()

    def test_root_greets(self):
        status, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn("Hi there, staging!!", body)

    def test_healthz(self):
        self.assertEqual(self.get("/healthz"), (200, "ok\n"))

    def test_readme(self):
        status, body = self.get("/readme")
        self.assertEqual(status, 200)
        self.assertIn("greet", body)

    def test_unknown_path(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.get("/nope")
        self.assertEqual(e.exception.code, 404)

    def test_root_body_exact(self):
        with unittest.mock.patch.object(server, "VERSION", "v9"):
            self.assertEqual(self.get("/"), (200, "Hi there, staging!!\nversion v9\n"))

    def test_readme_is_file_content(self):
        self.assertEqual(self.get("/readme")[1], server.README.read_text())

    def test_content_type_is_plain_text(self):
        with urllib.request.urlopen(self.base + "/healthz") as r:
            self.assertEqual(r.headers["Content-Type"], "text/plain; charset=utf-8")

    def test_unhealthy_returns_500(self):
        with unittest.mock.patch.object(server, "healthy", lambda: False):
            with self.assertRaises(urllib.error.HTTPError) as e:
                self.get("/healthz")
        self.assertEqual(e.exception.code, 500)
        self.assertEqual(e.exception.read().decode(), "unhealthy\n")

    def test_404_body(self):
        with self.assertRaises(urllib.error.HTTPError) as e:
            self.get("/nope")
        self.assertEqual(e.exception.read().decode(), "not found\n")

    def test_query_string_is_not_stripped(self):
        # Looks like a bug: the path is compared verbatim, so "/?x=1" and "/healthz?x" are 404.
        for path in ("/?x=1", "/healthz?x=1", "/healthz/"):
            with self.assertRaises(urllib.error.HTTPError) as e:
                self.get(path)
            self.assertEqual(e.exception.code, 404)

    def test_post_not_supported(self):
        req = urllib.request.Request(self.base + "/", data=b"x", method="POST")
        with self.assertRaises(urllib.error.HTTPError) as e:
            urllib.request.urlopen(req)
        self.assertEqual(e.exception.code, 501)
