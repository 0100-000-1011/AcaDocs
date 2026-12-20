#!/bin/bash
# ============================================================
#  MAT2040 Wiki 本地启动器（macOS）—— 放在 site/ 根目录
#  双击本文件：在 localhost 启动本地服务，并用默认浏览器打开首页。
#  关闭本终端窗口（或按 Ctrl+C）：自动停止服务，不残留后台进程。
#  所有路径都相对本脚本所在目录（site/），整个文件夹可任意移动。
# ============================================================
set -u

cd "$(dirname "$0")" || exit 1
ROOT="$(pwd)"

if [ ! -f "./index.html" ]; then
  echo "✗ 当前目录下找不到 index.html：$ROOT"
  read -n 1 -s -r -p "按任意键退出…"
  exit 1
fi

# 优先用系统自带的 python3（Finder 启动时 PATH 很干净）
PY="$(command -v python3 2>/dev/null || true)"
[ -x "$PY" ] || PY="/usr/bin/python3"

# 选一个空闲端口：从 8735 起顺延
PORT=8735
while [ "$PORT" -le 8799 ]; do
  if "$PY" - "$PORT" <<'EOF' 2>/dev/null
import socket, sys
s = socket.socket()
try:
    try:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    except OSError:
        pass
    s.bind(("127.0.0.1", int(sys.argv[1])))
except OSError:
    sys.exit(1)
finally:
    s.close()
EOF
  then break; fi
  PORT=$((PORT + 1))
done
if [ "$PORT" -gt 8799 ]; then
  echo "✗ 8735–8799 端口都被占用了，无法启动服务。"
  read -n 1 -s -r -p "按任意键退出…"
  exit 1
fi

# 启动本地静态服务（仅监听本机回环地址 127.0.0.1，服务本目录）
"$PY" -m http.server "$PORT" --bind 127.0.0.1 --directory . >/dev/null 2>&1 &
PID=$!

# 无论脚本如何退出（关窗口 HUP / Ctrl+C INT / quit TERM / 正常结束），都杀掉服务进程
cleanup() {
  trap - EXIT INT TERM HUP
  kill "$PID" 2>/dev/null
  wait "$PID" 2>/dev/null
}
trap cleanup EXIT INT TERM HUP

# 等服务就绪后再打开浏览器
for _ in $(seq 1 40); do
  if curl -s -o /dev/null --max-time 1 "http://127.0.0.1:$PORT/index.html"; then break; fi
  kill -0 "$PID" 2>/dev/null || break
  sleep 0.1
done

URL="http://localhost:$PORT/"
if [ -z "${COURSEWIKI_NO_OPEN:-}" ]; then
  open "$URL"
fi

echo "============================================================"
echo "  MAT2040 Wiki 已启动：$URL"
echo "  英文版：${URL}en/"
echo "  站点目录：$ROOT"
echo ""
echo "  服务运行中……关闭本窗口（或按 Ctrl+C）即可停止服务。"
echo "============================================================"

wait "$PID"
