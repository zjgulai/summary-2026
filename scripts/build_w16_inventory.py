#!/usr/bin/env python3
"""W16 本机（MacBook Air）全量盘点：扫描 $HOME 工作目录 2026 年成果文件，输出 ledger/w16-air-inventory.csv。
口径与 W10 一致：mtime 落在 2026 年，或文件名含 2026 日期锚点；排除数据/依赖/临时/系统目录；只读源目录。
去重：与 MacBook Pro 台账 w10-macbook-inventory.csv 按 sha8 字节级比对（相同＝部署镜像仅登记），
与 Mac mini 台账 inventory.csv 按 文件名+size 比对（沿用 W10 的 mini_mirror 口径）。
敏感排除：与 W10 同口径，路径或文件名含敏感关键字即跳过，不登记。"""
import os, csv, re, hashlib
from datetime import datetime
from collections import Counter

ROOT = os.path.expanduser("~")
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(REPO, "ledger")
OUT = os.path.join(LEDGER, "w16-air-inventory.csv")

SCAN_DIRS = ["Project", "Desktop", "Documents", "Downloads"]
EXCLUDE_DIR_PARTS = {"node_modules", ".git", ".venv", "venv", "__pycache__", "data",
                     "raw", "logs", "dist", "build", ".next", "coverage", ".cache",
                     "site-packages", ".tox", "egg-info"}
EXCLUDE_PREFIX = ("tmp", "~$", "._", ".dsh-pf-backup")
SENSITIVE_PARTS = {"述职", "baoxiao", "bxjt", "yq", "桌面 - Pray.Chow的MacBook Pro",
                   "桌面 - lute的MacBook Pro (573)", "桌面 - lute的MacBook Pro",
                   "文稿 - Pray.Chow的MacBook Pro", "文稿 - lute的MacBook Pro (573)",
                   "用所选项目新建的文件夹", "图片", "lute_job_sum"}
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

def load_csv(name):
    p = os.path.join(LEDGER, name)
    return list(csv.DictReader(open(p, encoding="utf-8"))) if os.path.exists(p) else []

mini = {}
for name in ("inventory.csv", "skills-inventory.csv", "claude-skills-inventory.csv"):
    for r in load_csv(name):
        fp = r.get("path", "")
        mini[(os.path.basename(fp), r.get("size_kb", ""))] = name
pro_sha = {}
for r in load_csv("w10-macbook-inventory.csv"):
    if r.get("sha8"):
        pro_sha[r["sha8"]] = r["path"]

def bucket(path):
    """体量桶：这些目录不是萃取对象，只按桶聚合登记数量/体积，不逐行入明细。
    - run-dump: 运行/检查流水导出与数据湖分析输出（原始数据不入仓）
    - zip-snapshot: Downloads 中项目仓的早期解压快照，以 Project 下现行副本为准
    - third-party-source: 为源码阅读而解压的第三方仓正文（第三方正文不入仓），用户自撰挖掘报告保留
    - skills-mirror: 技能正文镜像/分类副本（第三方技能正文不入仓）
    """
    if "/内容治理知识库/" in path or "/Brand_Data_Lake/" in path or "/_chk-run" in path:
        return "bulk:run-dump"
    if path.startswith("~/Downloads/audit_multi_content-main/"):
        return "bulk:zip-snapshot"
    if "/research/repos/" in path and not (path.endswith("挖掘报告.md") or "跨仓对照" in path):
        return "bulk:third-party-source"
    if path.startswith("~/Desktop/626-skills分类/"):
        rest = path[len("~/Desktop/626-skills分类/"):]
        if rest.count("/") >= 2:
            return "bulk:skills-mirror"
    if path.startswith("~/Desktop/skills/") and path[len("~/Desktop/skills/"):].count("/") >= 1:
        return "bulk:skills-mirror"
    return "core"

rows = []
bulk = {}
def scan(base, project):
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames
                       if d not in EXCLUDE_DIR_PARTS and d not in SENSITIVE_PARTS
                       and not d.startswith(EXCLUDE_PREFIX) and not d.startswith(".")
                       and not d.endswith(".egg-info")]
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
                b = bucket(fp.replace(ROOT, "~", 1))
                top = fp.replace(ROOT, "~", 1).split("/")[:4]
                bk = (b, "/".join(top))
                bulk.setdefault(bk, [0, 0.0])
                bulk[bk][0] += 1; bulk[bk][1] += size_kb
                if b != "core":
                    continue
                s8 = sha8(fp)
                rel = re.sub(r"ou_[a-f0-9]{32}", "ou_redacted", fp.replace(ROOT, "~", 1))
                rows.append({
                    "path": rel, "project": project, "ext": ext,
                    "size_kb": size_kb, "mtime": mt.strftime("%Y-%m-%d"),
                    "date_in_name": int(in_name), "sha8": s8,
                    "pro626_mirror": pro_sha.get(s8, ""),
                    "mini_mirror": mini.get((fn, str(size_kb)), mini.get((fn, str(int(size_kb))), "")),
                })

for d in SCAN_DIRS:
    base = os.path.join(ROOT, d)
    if os.path.isdir(base):
        scan(base, d)

rows.sort(key=lambda r: (r["project"], r["path"]))
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["path","project","ext","size_kb","mtime","date_in_name","sha8","pro626_mirror","mini_mirror"])
    w.writeheader(); w.writerows(rows)
BULK_OUT = os.path.join(LEDGER, "w16-air-bulk.csv")
with open(BULK_OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["bucket", "top_dir", "count", "size_mb"])
    for (b, top), (n, kb) in sorted(bulk.items()):
        w.writerow([b, top, n, round(kb / 1024, 1)])

print(f"CORE: {len(rows)}")
print("BY PROJECT:", dict(Counter(r['project'] for r in rows).most_common()))
print("BY EXT:", dict(Counter(r['ext'] for r in rows).most_common()))
print("PRO626 MIRROR:", sum(1 for r in rows if r['pro626_mirror']))
print("MINI MIRROR:", sum(1 for r in rows if r['mini_mirror']))
print("NET NEW (no mirror):", sum(1 for r in rows if not r['pro626_mirror'] and not r['mini_mirror']))
bc = Counter(); bs = Counter()
for (b, _), (n, kb) in bulk.items():
    bc[b] += n; bs[b] += kb / 1024
print("BULK:", {b: f"{bc[b]} 文件 / {round(bs[b],1)} MB" for b in bc})
