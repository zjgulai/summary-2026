#!/usr/bin/env python3
"""W22 本机（Pray.Chow 的 MacBook Pro，$HOME=/Users/pray）全量盘点：扫描 $HOME 下 2026 年成果文件，
输出 ledger/w22-macbookpray-inventory.csv（明细）与 ledger/w22-macbookpray-bulk.csv（体量桶，只记数量/体积）。
口径与 W10/W16 一致：mtime 落在 2026 年，或文件名含 2026 日期锚点；文档/代码/表格/矢量扩展名白名单；
排除数据/依赖/临时/系统目录；只读源目录。
本机差异：主目录为扁平结构（Project/project、技能库/产品库/方法库、笔记导出、.codex 会话等），
故改为「扫描全部非隐藏一级目录 + 主目录散文件；隐藏目录与归档/备份目录只计数不入明细」。
去重：与 Mac mini 台账（inventory/skills-inventory/claude-skills-inventory）按 文件名+size 比对；
与 MacBook Pro (626) 台账 w10-macbook-inventory.csv、MacBook Air 台账 w16-air-inventory.csv 按 sha8 字节级比对。
敏感排除：路径或文件名含敏感关键字即跳过不登记；笔记导出类路径打 privacy_flag（正文入仓前须隐私筛查）。"""
import os, csv, re, hashlib
from datetime import datetime
from collections import Counter

ROOT = os.path.expanduser("~")
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(REPO, "ledger")
OUT = os.path.join(LEDGER, "w22-macbookpray-inventory.csv")
BULK_OUT = os.path.join(LEDGER, "w22-macbookpray-bulk.csv")

SKIP_TOP = {"Library", "Applications", "Music", "Pictures", "Movies", "Public", "go", "lib",
            "tmp", "tmp-screenshots", "Developer", "Releases", "summary-2026"}
BULK_TOP = {"archive", "Backups", "BOS-backups", "cleanup-archive"}
EXCLUDE_DIR_PARTS = {"node_modules", ".git", ".venv", "venv", "__pycache__", "data", "raw", "logs",
                     "dist", "build", ".next", "coverage", "site-packages", ".tox", "egg-info",
                     "Library", "Caches", "Application Support"}
EXCLUDE_PREFIX = ("tmp", "~$", "._")
SENSITIVE_PARTS = {"述职", "baoxiao", "bxjt", "yq", "letter-to-pray-2026", "lute_job_sum",
                   "用所选项目新建的文件夹", "图片", "node_modules",
                   "文稿 - lute的MacBook Pro (573)", "文稿 - Pray.Chow的MacBook Pro",
                   "桌面 - lute的MacBook Pro (573)", "桌面 - Pray.Chow的MacBook Pro"}
SENSITIVE_PREFIX = ("~/产品库/profile/", "~/Documents/文稿 - ", "~/Desktop/桌面 - ")
SENSITIVE_FILE_KW = ("学历", "身份证", "简历", "转正", "报销", "工资", "合同", "offer", "述职",
                     "密钥", "secret", "credential", "token", ".pem", ".key", "key.txt", "password", "passwd")
PRIVACY_PARTS = {"Notes-Export", "Notes-PARA-Organized", "备忘录"}
EXTS = {".md", ".html", ".pptx", ".xlsx", ".csv", ".pdf", ".docx", ".txt", ".py", ".sh", ".json",
        ".svg", ".yaml", ".yml", ".toml", ".rtf", ".applescript",
        ".ts", ".tsx", ".js", ".jsx", ".mjs"}
DATE_RE = re.compile(r"2026")


def excluded_dir(d):
    return (d in EXCLUDE_DIR_PARTS or d in SENSITIVE_PARTS
            or d.startswith(EXCLUDE_PREFIX) or d.endswith(".egg-info"))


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
        fp = r.get("path", "") or r.get("dir", "")
        for k in ("size_kb", "size"):
            if r.get(k):
                mini[(os.path.basename(fp.rstrip("/")), str(r[k]))] = name
                try:
                    mini[(os.path.basename(fp.rstrip("/")), str(int(float(r[k]))))] = name
                except ValueError:
                    pass
pro626 = {r["sha8"]: r["path"] for r in load_csv("w10-macbook-inventory.csv") if r.get("sha8")}
air = {r["sha8"]: r["path"] for r in load_csv("w16-air-inventory.csv") if r.get("sha8")}

def bucket_of(rel):
    """体量桶：不是逐文件萃取对象，只按桶聚合登记数量/体积，不逐行入明细。
    - bulk:skill-corpus  生成式/第三方技能正文语料（skill-lifecycle、Career 技能库、xpert answers、p2s vault、
                         Qoder 技能导出、ai-now skill_*、KB 资源/归档），正文不入仓，只萃取治理方法与目录体系
    - bulk:third-party    为源码阅读克隆的第三方仓（Github/repos、Sage/vendor）
    - bulk:run-dump      运行/评测/导出流水与数据湖分析输出、worktree 副本、部署副本（原始数据不入仓）
    """
    P = "~/project/"
    if (rel.startswith(P + "Sage_hub/sage_skill_mangage/skill管理/skill-lifecycle/")
            or rel.startswith(P + "Sage_hub/Career/skill-library/skills/")
            or rel.startswith(P + "Sage_hub/sage_workflow/sources/")
            or rel.startswith(P + "Sage_hub/sage_workflow/xpert/answers/")
            or rel.startswith(P + "Sage_hub/sage_workflow/xpert/batches/")
            or rel.startswith(P + "Sage_hub/sage_workflow/eval/")
            or rel.startswith(P + "lute_skills_starlink/xpert-skills/")
            or rel.startswith(P + "Sage_hub/sage_workflow/xpert-skills/")
            or rel.startswith(P + "Sage_hub/sage_skill_mangage/skill管理/library-backup-writeback-")
            or rel.startswith(P + "xpert/answers/")
            or rel.startswith(P + "Sage_hub/思维模型/docs/models/")
            or rel.startswith(P + "paper_to_skills/")
            or rel.startswith("~/技能库/skills-Qoder/")
            or rel.startswith("~/ai-now/skills/")
            or rel.startswith("~/KB-For-Agent/30-Resources/")
            or rel.startswith("~/KB-For-Agent/40-Archives/")):
        return "bulk:skill-corpus"
    if (rel.startswith(P + "Github/repos/") or rel.startswith(P + "Sage_hub/Sage/vendor/")
            or rel.startswith(P + "FlowAgentic/flowise")):
        return "bulk:third-party"
    if (rel.startswith("~/crowdtest_eval/") and not rel.startswith("~/crowdtest_eval/EVALUATION_REPORT")
            or rel.startswith(P + "Reddit_VOC/export/")
            or rel.startswith(P + "hermes_evo/AI_vedio/output/")
            or rel.startswith(P + "hermes_evo/AI_vedio-dsh-storyboard-mvp/output/")
            or rel.startswith(P + "audit/prod/")
            or "/repository-snapshot/" in rel
            or rel.startswith(P + "Sage_hub/data_achieve/meltwater/outputs/")
            or "/worktrees/" in rel or "/graphify-out/" in rel
            or rel.startswith(P + "Sage_hub/思维模型/deploy/")
            or rel.startswith(P + "Sage_hub/思维模型/site/")
            or rel.startswith(P + "Sage_hub/思维模型/knowledge/")):
        return "bulk:run-dump"
    if "archive" in rel.split("/")[2:-1]:
        return "bulk:archive"
    return "core"


rows, bulk = [], {}


def add_bulk(key, n, kb):
    b = bulk.setdefault(key, [0, 0.0]); b[0] += n; b[1] += kb


def visit(fp, top, bucket):
    fn = os.path.basename(fp)
    ext = os.path.splitext(fn)[1].lower()
    if ext not in EXTS or fn.startswith(".") or sens_file(fn):
        return
    try:
        st = os.stat(fp)
    except OSError:
        return
    mt = datetime.fromtimestamp(st.st_mtime)
    in_name = bool(DATE_RE.search(fn))
    if not (mt.year == 2026 or in_name):
        return
    size_kb = round(st.st_size / 1024, 1)
    rel = fp.replace(ROOT, "~", 1)
    if rel.startswith(SENSITIVE_PREFIX) or rel.split("/")[1] in SENSITIVE_PARTS:
        return
    if bucket == "core":
        bucket = bucket_of(rel)
    add_bulk((bucket, top), 1, size_kb)
    if bucket != "core":
        return
    s8 = sha8(fp)
    rel = re.sub(r"ou_[a-f0-9]{32}", "ou_redacted", rel)
    parts = set(rel.split("/"))
    rows.append({
        "path": rel, "top": top, "ext": ext, "size_kb": size_kb,
        "mtime": mt.strftime("%Y-%m-%d"), "date_in_name": int(in_name), "sha8": s8,
        "mini_mirror": mini.get((fn, str(size_kb)), mini.get((fn, str(int(size_kb))), "")),
        "pro626_mirror": pro626.get(s8, ""), "air_mirror": air.get(s8, ""),
        "privacy_flag": int(bool(parts & PRIVACY_PARTS)),
    })


def scan(base, top, bucket):
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if not excluded_dir(d) and not d.startswith(".")]
        for fn in filenames:
            visit(os.path.join(dirpath, fn), top, bucket)


for d in sorted(os.listdir(ROOT)):
    p = os.path.join(ROOT, d)
    if os.path.isdir(p):
        if d in SKIP_TOP:
            continue
        if d.startswith("."):
            scan(p, d, "dot")          # 工具状态/会话目录：只计数
        elif d in BULK_TOP:
            scan(p, d, "bulk")         # 归档/备份：只计数
        else:
            scan(p, d, "core")
    else:
        visit(p, "(home)", "core")

rows.sort(key=lambda r: (r["top"], r["path"]))
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["path", "top", "ext", "size_kb", "mtime", "date_in_name", "sha8",
                                      "mini_mirror", "pro626_mirror", "air_mirror", "privacy_flag"])
    w.writeheader(); w.writerows(rows)
with open(BULK_OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["bucket", "top_dir", "count", "size_mb"])
    for (b, top), (n, kb) in sorted(bulk.items()):
        w.writerow([b, top, n, round(kb / 1024, 1)])

print(f"CORE: {len(rows)}")
print("BY TOP:", dict(Counter(r["top"] for r in rows).most_common()))
print("BY EXT:", dict(Counter(r["ext"] for r in rows).most_common()))
print("MINI MIRROR:", sum(1 for r in rows if r["mini_mirror"]))
print("PRO626 MIRROR:", sum(1 for r in rows if r["pro626_mirror"]))
print("AIR MIRROR:", sum(1 for r in rows if r["air_mirror"]))
print("NET NEW (no mirror):", sum(1 for r in rows if not (r["mini_mirror"] or r["pro626_mirror"] or r["air_mirror"])))
print("PRIVACY FLAG:", sum(1 for r in rows if r["privacy_flag"]))
bc, bs = Counter(), Counter()
for (b, _), (n, kb) in bulk.items():
    bc[b] += n; bs[b] += kb / 1024
print("BULK:", {b: f"{bc[b]} files / {round(bs[b], 1)} MB" for b in bc})
