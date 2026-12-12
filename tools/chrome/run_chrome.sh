#!/usr/bin/env bash
# Chạy 1 bước trình duyệt bằng phiên Claude con có Chrome (mỗi lần 1 phiên MỚI, không --resume để đỡ token).
# Dùng (từ Bash tool, KHÔNG dùng PowerShell 5.1 vì nó cắt prompt có dấu "):
#   bash docs/scripts/chrome/run_chrome.sh <mẫu.txt> KEY=VALUE KEY2=@file.txt ...
#   KEY=@file đọc giá trị từ file (dùng cho lời đọc / prompt dài).
set -euo pipefail
export PYTHONIOENCODING=utf-8 PYTHONUTF8=1
TPL="$1"; shift
# Lấy claude.exe MỚI NHẤT (Cursor hoặc VS Code). Bản cũ (2.1.193) không upload được file từ máy.
C=$(ls -d /c/Users/ad/.cursor/extensions/anthropic.claude-code-*-win32-x64/resources/native-binary/claude.exe /c/Users/ad/.vscode/extensions/anthropic.claude-code-*-win32-x64/resources/native-binary/claude.exe 2>/dev/null | sort -V -t- -k3 | tail -1)
PROMPT=$(python - "$TPL" "$@" <<'PY'
import sys,re
t=open(sys.argv[1],encoding='utf-8').read()
for kv in sys.argv[2:]:
    k,v=kv.split('=',1)
    if v.startswith('@'): v=open(v[1:],encoding='utf-8').read().strip()
    t=t.replace('{{'+k+'}}',v)
left=re.findall(r'\{\{\w+\}\}',t)
if left: sys.exit('Thiếu giá trị: '+' '.join(sorted(set(left))))
import os; sys.stdout.write(open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])),'_common.txt'),encoding='utf-8').read()+chr(10)*2+t)
PY
)
if [ "${DRY:-}" = 1 ]; then printf "%s
" "$PROMPT"; exit 0; fi
cd /c/Users/ad/Downloads/tiktok
"$C" --chrome -p "$PROMPT" --allowedTools "mcp__claude-in-chrome" --model sonnet --output-format text
