#!/usr/bin/env python3
"""W1 全量盘点：扫描 /Users/lute/ 2026 年成果文件，输出 ledger/inventory.csv。
口径：mtime 落在 2026 年，或文件名含 2026 日期锚点；排除数据/依赖/临时/系统目录。
只读源目录，不修改任何原始文件。"""
import os, csv, re, sys
from datetime import datetime, timezone

ROOT = "/Users/lute"
OUT = os.path.join(ROOT, "summary_2026", "ledger", "inventory.csv")

SCAN_DIRS = ["Project", "ai-now", "Desktop", "Documents", "Doubao", "DoubaoWork",
             "semantica", "reports", "audit", "artifacts", "acceptance", "nginxtest",
             "dsh-client-connection", "pr-gate-probe"]
EXCLUDE_DIR_PARTS = {"node_modules", ".git", ".venv", "venv", "__pycache__", "data",
                     "raw", "logs", "dist", "build", ".next", "coverage", ".cache",
                     "site-packages", ".tox", "egg-info", "chats", ".sessions",
                     "imported-originals", "memory-archive", "apify-lake", "abi-backups"}
EXCLUDE_PREFIX = ("tmp", ".dsh-pf-backup", "kb-corrupted-backup", "prod-sync-backup")
EXTS = {".md", ".html", ".pptx", ".xlsx", ".csv", ".pdf", ".docx", ".png", ".txt"}
DATE_RE = re.compile(r"2026")

def excluded(path_parts):
    for p in path_parts:
        if p in EXCLUDE_DIR_PARTS or p.startswith(EXCLUDE_PREFIX) or p.startswith("."):
            return True
        if p.endswith(".egg-info"):
            return True
    return False

rows = []
def scan(base, project):
    for dirpath, dirnames, filenames in os.walk(base):
        rel_parts = os.path.relpath(dirpath, base).split(os.sep)
        dirnames[:] = [d for d in dirnames
                       if d not in EXCLUDE_DIR_PARTS and not d.startswith(EXCLUDE_PREFIX)
                       and not d.startswith(".") and not d.endswith(".egg-info")]
        if excluded(rel_parts) and rel_parts != ["."]:
            continue
        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower()
            if ext not in EXTS or fn.startswith("."):
                continue
            fp = os.path.join(dirpath, fn)
            try:
                st = os.stat(fp)
            except OSError:
                continue
            mt = datetime.fromtimestamp(st.st_mtime)
            in_name = bool(DATE_RE.search(fn))
            if mt.year == 2026 or in_name:
                rows.append({
                    "path": fp, "project": project, "ext": ext,
                    "size_kb": round(st.st_size / 1024, 1),
                    "mtime": mt.strftime("%Y-%m-%d"),
                    "date_in_name": int(in_name),
                })

for d in SCAN_DIRS:
    base = os.path.join(ROOT, d)
    if os.path.isdir(base):
        scan(base, d)
# 根目录散置成果（深度1）
for fn in os.listdir(ROOT):
    fp = os.path.join(ROOT, fn)
    if os.path.isfile(fp) and os.path.splitext(fn)[1].lower() in EXTS:
        st = os.stat(fp)
        mt = datetime.fromtimestamp(st.st_mtime)
        if mt.year == 2026 or DATE_RE.search(fn):
            rows.append({"path": fp, "project": "_root", "ext": os.path.splitext(fn)[1].lower(),
                         "size_kb": round(st.st_size/1024,1), "mtime": mt.strftime("%Y-%m-%d"),
                         "date_in_name": int(bool(DATE_RE.search(fn)))})

rows.sort(key=lambda r: (r["project"], r["path"]))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["path","project","ext","size_kb","mtime","date_in_name"])
    w.writeheader(); w.writerows(rows)

from collections import Counter
print(f"TOTAL: {len(rows)}")
print("BY PROJECT:", dict(Counter(r['project'] for r in rows).most_common()))
print("BY EXT:", dict(Counter(r['ext'] for r in rows).most_common()))
print("MD ONLY:", sum(1 for r in rows if r['ext']=='.md'))