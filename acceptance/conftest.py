"""Acceptance test'lerin ortak altyapısı. Bu dosya insan yoludur; agent'lar değiştiremez.

Testler black-box'tır: uygulamaya yalnızca preview URL'i üzerinden erişir.
"""
import json
import os
import urllib.error
import urllib.request

import pytest


class Api:
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def call(self, method: str, path: str, body=None):
        """-> (status, json gövde ya da None)"""
        data = json.dumps(body).encode("utf-8") if body is not None else None
        req = urllib.request.Request(self.base_url + path, data=data, method=method,
                                     headers={"Content-Type": "application/json"} if data else {})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                raw, status = resp.read(), resp.status
        except urllib.error.HTTPError as e:
            raw, status = e.read(), e.code
        try:
            return status, json.loads(raw) if raw else None
        except json.JSONDecodeError:
            return status, None

    def get(self, path):
        return self.call("GET", path)

    def post(self, path, body):
        return self.call("POST", path, body)

    def delete(self, path):
        return self.call("DELETE", path)


@pytest.fixture(scope="session")
def api() -> Api:
    url = os.environ.get("PREVIEW_URL")
    if not url:
        pytest.fail("PREVIEW_URL tanımlı değil: acceptance test'ler bir preview environment'a karşı çalışır")
    return Api(url)
