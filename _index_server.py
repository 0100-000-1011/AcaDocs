#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Website 本地索引控制器 —— 放在 Website/ 根目录，与 index.html 同级。

- 在 127.0.0.1:8734 提供静态索引页与 /api/* 接口
- /api/sites          列出 Website 下所有可用站点
- /api/launch?site=X  调用 X/launcher.py 启动该站本地服务，返回 URL
- 退出时自动关闭由本控制器启动的所有站点服务
"""
import atexit
import functools
import http.server
import json
import os
import re
import signal
import socket
import subprocess
import sys
import time
import urllib.parse
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PORT = 8734
SAFE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 _-]{0,80}$")
RUNTIME = ROOT / ".runtime"
CHILDREN = []


def site_dir(name: str) -> Path:
    # the generated site lives directly in Website/<Course>/ (index.html + launcher.py at its root)
    return ROOT / name


def listening(port: int) -> bool:
    s = socket.socket()
    s.settimeout(0.3)
    try:
        s.connect(("127.0.0.1", port))
        return True
    except OSError:
        return False
    finally:
        s.close()


def read_sites():
    out = []
    if not ROOT.is_dir():
        return out
    for d in sorted(ROOT.iterdir(), key=lambda p: p.name.lower()):
        if not d.is_dir() or d.name.startswith("."):
            continue
        site = d
        if not (site / "index.html").is_file():
            continue
        title = d.name
        try:
            html = (site / "index.html").read_text(encoding="utf-8", errors="ignore")
            m = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
            if m:
                title = re.sub(r"\s+", " ", m.group(1)).strip() or d.name
        except OSError:
            pass
        out.append({"name": d.name, "title": title, "path": str(site)})
    return out


def launch(name: str):
    if not SAFE.match(name or ""):
        return None, "invalid site name"
    site = site_dir(name)
    if not (site / "index.html").is_file():
        return None, "site not found: " + name
    launcher = site / "launcher.py"
    if not launcher.is_file():
        return None, "launcher.py missing in " + name

    if not RUNTIME.exists():
        try:
            RUNTIME.mkdir()
        except FileExistsError:
            pass
    pf = RUNTIME / (name + ".port")
    if pf.exists():
        try:
            port = int(pf.read_text().strip())
            if listening(port):
                return "http://127.0.0.1:%d/" % port, None
        except (ValueError, OSError):
            pass

    fresh = pf.with_suffix(".port.new")
    try:
        fresh.unlink()
    except OSError:
        pass
    env = os.environ.copy()
    env["COURSEWIKI_NO_OPEN"] = "1"
    env["COURSEWIKI_PORT_FILE"] = str(fresh)
    env["MAT1011_NO_OPEN"] = "1"          # 兼容旧版启动器
    env["MAT1011_PORT_FILE"] = str(fresh)  # 兼容旧版启动器
    proc = subprocess.Popen(
        [sys.executable, str(launcher)], cwd=str(site), env=env,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    CHILDREN.append(proc)

    deadline = time.time() + 10
    while time.time() < deadline:
        if fresh.exists():
            try:
                port = int(fresh.read_text().strip())
            except (ValueError, OSError):
                port = 0
            if port:
                pf.write_text(str(port))
                try:
                    fresh.unlink()
                except OSError:
                    pass
                return "http://127.0.0.1:%d/" % port, None
        if proc.poll() is not None:
            break
        time.sleep(0.15)
    return None, "failed to start site: " + name


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(ROOT), **kw)

    def log_message(self, fmt, *args):
        pass

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def _json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)
        if parsed.path == "/api/sites":
            return self._json({"ok": True, "sites": read_sites()})
        if parsed.path == "/api/launch":
            name = (qs.get("site") or [""])[0]
            url, err = launch(name)
            return self._json({"ok": bool(url), "url": url, "error": err}, 200 if url else 500)
        return super().do_GET()

    do_HEAD = http.server.SimpleHTTPRequestHandler.do_HEAD


def cleanup():
    for p in CHILDREN:
        if p.poll() is None:
            try:
                p.terminate()
            except OSError:
                pass
    for p in CHILDREN:
        try:
            p.wait(timeout=3)
        except subprocess.TimeoutExpired:
            try:
                p.kill()
            except OSError:
                pass

atexit.register(cleanup)
signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
signal.signal(signal.SIGINT, lambda *_: sys.exit(0))


def main():
    handler = functools.partial(Handler)
    try:
        httpd = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
    except OSError as e:
        print("[X] 端口 %d 已被占用：%s" % (PORT, e))
        return 1
    url = "http://127.0.0.1:%d/index.html" % PORT
    if not os.environ.get("MAT1011_NO_OPEN"):
        try:
            webbrowser.open(url)
        except Exception:
            pass
    print("Website 索引控制器已启动：", url)
    print("站点服务随点击启动；关闭本窗口即停止全部服务。")
    sys.stdout.flush()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
