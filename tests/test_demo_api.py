"""Contract the Mac app relies on: launch, session, state (demo mode, no phone)."""

import http.client
import json
import subprocess
import sys
import time
import unittest
from urllib.parse import parse_qs, urlsplit


class DemoApi(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = subprocess.Popen(
            [sys.executable, "-u", "-m", "ios_homescreen", "editor", "--demo", "--no-browser"],
            stdout=subprocess.PIPE,
            text=True,
        )
        for line in cls.server.stdout:
            if line.startswith("Open: "):
                url = urlsplit(line[6:].strip())
                break
        else:
            raise AssertionError("the engine did not print its address")
        cls.port = url.port
        cls.token = parse_qs(url.query)["token"][0]
        _, headers, _ = cls.request("GET", f"/?token={cls.token}")
        cls.cookie = headers["set-cookie"].split(";")[0]

    @classmethod
    def tearDownClass(cls):
        cls.server.terminate()
        cls.server.wait(timeout=10)
        cls.server.stdout.close()

    @classmethod
    def request(cls, method, path, headers=None, body=None):
        connection = http.client.HTTPConnection("127.0.0.1", cls.port, timeout=10)
        try:
            connection.request(method, path, body=body, headers=headers or {})
            response = connection.getresponse()
            found = {k.lower(): v for k, v in response.getheaders()}
            return response.status, found, response.read()
        finally:
            connection.close()

    def session(self, **extra):
        return {"Cookie": self.cookie, "x-ihs-token": self.token, **extra}

    def state(self):
        for _ in range(50):
            status, _, body = self.request("GET", "/api/state", self.session())
            self.assertEqual(status, 200)
            state = json.loads(body)
            if state["read"] and not (state["job"] and state["job"]["state"] == "running"):
                return state
            time.sleep(0.2)
        self.fail("the demo phone was never read")

    def test_state_describes_the_phone_and_its_layout(self):
        state = self.state()
        self.assertTrue(state["demo"])
        self.assertEqual(state["page_cells"], 24)
        self.assertIn("model", state["device"])
        view = state["read"]["view"]
        self.assertIn("dock", view)
        self.assertTrue(view["pages"][0]["items"])
        self.assertTrue({"id", "name"} <= set(state["read"]["apps"][0]))

    def test_the_token_header_is_required(self):
        status, _, _ = self.request("GET", "/api/state", {"Cookie": self.cookie})
        self.assertEqual(status, 403)

    def test_a_write_request_needs_our_origin(self):
        self.state()
        status, _, _ = self.request("POST", "/api/read", self.session(), body="{}")
        self.assertEqual(status, 403)
        origin = f"http://127.0.0.1:{self.port}"
        headers = self.session(Origin=origin, **{"Content-Type": "application/json"})
        status, _, _ = self.request("POST", "/api/read", headers, body="{}")
        self.assertEqual(status, 202)


if __name__ == "__main__":
    unittest.main()
