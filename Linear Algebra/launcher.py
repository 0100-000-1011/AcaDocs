#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""MAT2040 Wiki 本地启动器 —— 放在 site/ 根目录，与 index.html 同级。

- 以本文件所在目录为站点根（全部相对定位，整个文件夹可任意移动）
- 用 Python 自带 http.server 在 127.0.0.1 上服务当前目录
- 端口从 8735 起自动找空闲的
- 服务就绪后用系统默认浏览器打开首页
- 服务就在本进程里：按 Ctrl+C 或关闭控制台窗口即停止，不残留后台进程
"""
import functools
import http.server
import os
import sys
import webbrowser

SITE = os.path.dirname(os.path.abspath(__file__))  # 本文件所在目录 = site 根目录


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):  # 不在控制台刷访问日志
        pass


def open_server(handler, start=8735, end=8799):
    """从 start 起逐端口直接绑定，返回 (httpd, port)；全占用则 (None, None)。"""
    for port in range(start, end + 1):
        try:
            return http.server.ThreadingHTTPServer(("127.0.0.1", port), handler), port
        except OSError:
            continue
    return None, None


def main():
    if not os.path.isfile(os.path.join(SITE, "index.html")):
        print("[X] 当前目录下找不到 index.html:", SITE)
        return 1

    handler = functools.partial(QuietHandler, directory=SITE)
    httpd, port = open_server(handler)
    if httpd is None:
        print("[X] 8735-8799 端口都被占用了，无法启动服务。")
        return 1

    # 供 Website 索引控制器读取实际端口
    port_file = os.environ.get("COURSEWIKI_PORT_FILE")
    if port_file:
        try:
            with open(port_file, "w", encoding="ascii") as f:
                f.write(str(port))
        except OSError:
            pass

    url = "http://localhost:%d/" % port
    if not os.environ.get("COURSEWIKI_NO_OPEN"):
        try:
            webbrowser.open(url)
        except Exception as e:
            print("[!] 无法自动打开浏览器，请手动访问:", url, "(", e, ")")

    print("=" * 60)
    print("  MAT2040 Wiki 已启动:", url)
    print("  英文版:", url + "en/")
    print("  站点目录:", SITE)
    print("")
    print("  服务运行中……按 Ctrl+C 或关闭本窗口即可停止服务。")
    print("=" * 60)
    sys.stdout.flush()

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n服务已停止。")
    finally:
        httpd.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
