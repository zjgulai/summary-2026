#!/usr/bin/env python3
"""W10 本机（MacBook Pro 626）全量盘点：扫描 $HOME 2026 年成果文件，输出 ledger/w10-macbook-inventory.csv。
口径：mtime 落在 2026 年，或文件名含 2026 日期锚点；排除数据/依赖/临时/系统目录。
只读源目录，不修改任何原始文件。
去重：与 Mac mini 台账 inventory.csv / skills-inventory.csv / claude-skills-inventory.csv 按文件名+size 比对，
并计算 sha256 前 8 位用于 W11 字节级镜像判定。
敏感排除：述职/报销/证书/凭据/个人身份文件一律不登记（路径含关键字即跳过）。"""
import os, csv, re, hashlib
from datetime import datetime
from collections import Counter

ROOT = os.path.expanduser("~")
OUT = os.path.join(ROOT, "summary_2026", "ledger", "w10-macbook-inventory.csv")

SCAN_DIRS = ["Project", "Desktop", "Documents", "Downloads"]
EXCLUDE_DIR_PARTS = {"node_modules", ".git", ".venv", "venv", "__pycache__", "data",
                     "raw", "logs", "dist", "build", ".next", "coverage", ".cache",
                     "site-packages", ".tox", "egg-info", "__init__"}
EXCLUDE_PREFIX = ("tmp", "~$", "._", ".dsh-pf-backup")
# 个人/敏感目录：不登记
SENSITIVE_PARTS = {"述职", "baoxiao", "bxjt", "yq", "桌面 - Pray.Chow的MacBook Pro",
                   "桌面 - lute的MacBook Pro (573)", "用所选项目新建的文件夹", "图片"}
SENSITIVE_FILE_KW = ("学历", "身份证", "简历", "转正", "报销", "工资", "合同", "offer",
                     "密钥", "secret", "credential", "token", ".pem", ".key")
EXTS = {".md", ".html", ".pptx", ".xlsx", ".csv", ".pdf", ".docx", ".txt", ".py", ".sh", ".json", ".svg"}
DATE_RE = re.compile(r"2026")

def excluded(parts):
    for p in parts:
        if p in EXCLUDE_DIR_PARTS or p in SENSITIVE_PARTS or p.startswith(EXCLUDE_PREFIX) or p.startswith("."):
            return True
        if p.endswith(".egg-info"):
            return True
    return False

def sens_file(fn):
    low = fn.lower()
    return any(k.lower() in low for k in SENSITIVE_FILE_KW)

def sha8(fp):
    h = hashlib.sha256()
    try:
        with open(fp, "rb") as f:
            h.update(f.read(1 << 20))
    except OSError:
        return ""
    return h.hexdigest()[:8]

# Mac mini 台账（跨机映射用）
mini = {}
for name in ("inventory.csv", "skills-inventory.csv", "claude-skills-inventory.csv"):
    p = os.path.join(ROOT, "summary_2026", "ledger", name)
    if os.path.exists(p):
        for r in csv.DictReader(open(p, encoding="utf-8")):
            fp = r.get("path", "")
            mini[(os.path.basename(fp), r.get("size_kb", ""))] = name

rows = []
def scan(base, project):
    for dirpath, dirnames, filenames in os.walk(base):
        rel_parts = os.path.relpath(dirpath, base).split(os.sep)
        dirnames[:] = [d for d in dirnames
                       if d not in EXCLUDE_DIR_PARTS and d not in SENSITIVE_PARTS
                       and not d.startswith(EXCLUDE_PREFIX) and not d.startswith(".")
                       and not d.endswith(".egg-info")]
        if excluded(rel_parts) and rel_parts != ["."]:
            continue
        for fn in filenames:
            ext = os.path.splitext(fn)[1].lower()
            if ext not in EXTS or fn.startswith(".") or sens_file(fn):
                continue
            fp = os.path.join(dirpath, fn)
            try:
                st = os.stat(fp)
            except OSError:
                continue
            mt = datetime.fromtimestamp(st.st_mtime)
            in_name = bool(DATE_RE.search(fn))
            if mt.year == 2026 or in_name:
                size_kb = round(st.st_size / 1024, 1)
                rows.append({
                    "path": fp.replace(ROOT, "~", 1), "project": project, "ext": ext,
                    "size_kb": size_kb, "mtime": mt.strftime("%Y-%m-%d"),
                    "date_in_name": int(in_name), "sha8": sha8(fp),
                    "mini_mirror": mini.get((fn, str(size_kb)), mini.get((fn, str(int(size_kb))), "")),
                })

for d in SCAN_DIRS:
    base = os.path.join(ROOT, d)
    if os.path.isdir(base):
        scan(base, d)

rows.sort(key=lambda r: (r["project"], r["path"]))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["path","project","ext","size_kb","mtime","date_in_name","sha8","mini_mirror"])
    w.writeheader(); w.writerows(rows)

print(f"TOTAL: {len(rows)}")
print("BY PROJECT:", dict(Counter(r['project'] for r in rows).most_common()))
print("BY EXT:", dict(Counter(r['ext'] for r in rows).most_common()))
print("MINI MIRROR:", sum(1 for r in rows if r['mini_mirror']), dict(Counter(r['mini_mirror'] for r in rows if r['mini_mirror'])))
