#!/usr/bin/env python3
"""Fixture'ın deploy adapter'ı (deploy interface: build, deploy, seed, url, health, rollback, destroy).

Hedef: aynı makinede çalışan bir süreç. Environment, komutun çalıştığı makinede (CI runner'ı) yaşar;
iş bitince kaybolur. Kalıcı bir cloud hedefi bağlanınca yalnızca bu dosya değişir; fabrika yalnızca
bu yedi komutu bilir.

Kullanım: adapter.py <komut> --env <preview-<id>|test> --work-item <WI-...> --commit <sha> --out <dosya>
Çıkış kodu 0 ise komut başarılıdır. Sonuç --out dosyasına factory/deploy-result@1 olarak yazılır.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import signal
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATE = ROOT / ".factory-deploy"
PORTS = {"test": 8100}
SEED = ["Fabrika fixture notu 1", "Fabrika fixture notu 2"]


def env_kind(env: str) -> str:
    if env == "test":
        return "test"
    if re.fullmatch(r"preview-[A-Za-z0-9-]+", env):
        return "preview"
    sys.exit(f"izinli olmayan environment: {env}")  # production dahil


def state_file(env: str) -> Path:
    return STATE / f"{env}.json"


def load(env: str) -> dict:
    f = state_file(env)
    return json.loads(f.read_text()) if f.is_file() else {}


def save(env: str, data: dict) -> None:
    STATE.mkdir(exist_ok=True)
    state_file(env).write_text(json.dumps(data))


def port_for(env: str) -> int:
    return PORTS.get(env, 8101)


def http(method: str, url: str, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={"Content-Type": "application/json"} if data else {})
    with urllib.request.urlopen(req, timeout=5) as r:
        return r.status, json.loads(r.read() or b"null")


def stop(pid: int | None) -> None:
    if not pid:
        return
    try:
        os.kill(pid, signal.SIGTERM)
    except (OSError, ProcessLookupError):
        pass


def cmd_build(a, st):
    return {"artifacts": {"api": f"source@{a.commit}"}}


def cmd_deploy(a, st):
    port = port_for(a.env)
    previous = st.get("commit")
    stop(st.get("pid"))
    env = {**os.environ, "APP_COMMIT": a.commit, "PYTHONPATH": str(ROOT / "services" / "api" / "src")}
    log = open(STATE / f"{a.env}.log", "ab") if STATE.is_dir() or not STATE.mkdir(exist_ok=True) else None
    proc = subprocess.Popen([sys.executable, "-m", "app.server", "--port", str(port)], env=env, cwd=ROOT,
                            stdout=log, stderr=log, start_new_session=True)
    save(a.env, {"pid": proc.pid, "port": port, "commit": a.commit, "previous": previous, "work_item": a.work_item})
    for _ in range(50):
        try:
            http("GET", f"http://127.0.0.1:{port}/health")
            return {}
        except Exception:
            time.sleep(0.2)
    raise RuntimeError("uygulama ayağa kalkmadı")


def cmd_seed(a, st):
    for text in SEED:  # synthetic base data; tekrar çalıştırılabilir
        http("POST", f"http://127.0.0.1:{st['port']}/notes", {"text": text})
    return {}


def cmd_url(a, st):
    url = f"http://127.0.0.1:{st['port']}"
    return {"url": url, "components": {"api": url}, "ephemeral": True}


def cmd_health(a, st):
    status, body = http("GET", f"http://127.0.0.1:{st['port']}/health")
    if status != 200 or body.get("status") != "ok":
        raise RuntimeError(f"sağlıksız: {status} {body}")
    if a.commit and body.get("commit") != a.commit:
        raise RuntimeError(f"beklenen commit çalışmıyor: {body.get('commit')} != {a.commit}")
    return {"healthy": True}


def cmd_rollback(a, st):
    if env_kind(a.env) != "test":
        raise RuntimeError("rollback yalnızca test environment'ta çalışır")
    if not st.get("previous"):
        raise RuntimeError("önceki artifact kaydı yok")
    a.commit = st["previous"]
    return cmd_deploy(a, st)


def cmd_destroy(a, st):
    stop(st.get("pid"))
    state_file(a.env).unlink(missing_ok=True)
    return {}


COMMANDS = {"build": cmd_build, "deploy": cmd_deploy, "seed": cmd_seed, "url": cmd_url,
            "health": cmd_health, "rollback": cmd_rollback, "destroy": cmd_destroy}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("command", choices=sorted(COMMANDS))
    ap.add_argument("--env", required=True)
    ap.add_argument("--work-item", default="")
    ap.add_argument("--commit", default="")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    env_kind(a.env)
    result = {"schema": "factory/deploy-result@1", "command": a.command, "environment": a.env, "ok": True}
    try:
        st = load(a.env)
        if a.command in ("seed", "url", "health") and not st:
            raise RuntimeError("environment kurulu değil")
        result.update(COMMANDS[a.command](a, st) or {})
    except Exception as e:
        result.update(ok=False, reason=str(e))
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(json.dumps(result, ensure_ascii=False))
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
# drill
