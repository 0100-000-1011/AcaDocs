#!/bin/bash
# ============================================================
#  Website 本地索引启动器（macOS）—— 放在 Website/ 根目录
#  双击：启动本地索引控制器（8734），并用默认浏览器打开索引页。
#  之后在索引页点任一网站「启动并打开」，会自动运行该站部署脚本并打开网站。
#  关闭本终端窗口（或按 Ctrl+C）：控制器及所有由它启动的站点服务一并停止。
#  所有路径相对本脚本所在目录，整个 Website 文件夹可任意移动。
# ============================================================
set -u
cd "$(dirname "$0")" || exit 1
ROOT="$(pwd)"

if [ ! -f "./index.html" ] || [ ! -f "./_index_server.py" ]; then
  echo "✗ 当前目录下找不到 index.html 或 _index_server.py：$ROOT"
  read -n 1 -s -r -p "按任意键退出…"
  exit 1
fi

PY="$(command -v python3 2>/dev/null || true)"
[ -x "$PY" ] || PY="/usr/bin/python3"

"$PY" ./_index_server.py &
PID=$!
cleanup() {
  trap - EXIT INT TERM HUP
  kill "$PID" 2>/dev/null
  wait "$PID" 2>/dev/null
}
trap cleanup EXIT INT TERM HUP

# 等服务就绪（控制器自己会打开浏览器；这里仅等待）
for _ in $(seq 1 40); do
  if curl -s -o /dev/null --max-time 1 "http://127.0.0.1:8734/index.html"; then break; fi
  kill -0 "$PID" 2>/dev/null || break
  sleep 0.1
done

echo "============================================================"
echo "  Website 索引控制器已启动：http://localhost:8734/"
echo "  索引页：http://localhost:8734/index.html"
echo "  关闭本窗口（或按 Ctrl+C）即停止全部站点服务。"
echo "============================================================"

wait "$PID"
