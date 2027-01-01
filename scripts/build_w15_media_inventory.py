#!/usr/bin/env python3
"""W15 媒体与数据资产盘点：图片/视频/设计源/数据表，按类型×用途×项目分类。

仅扫工作目录（Project/Desktop/Documents/Downloads），不碰 Photos/Movies/Library。
敏感目录与敏感文件名与 W10 同口径跳过；路径中的 iCloud 个人目录名折叠。
产物两种：
  - 明细 CSV：仅 2026 年文件逐行（路径/项目/类型/用途/体积/日期）
  - 汇总 CSV：全年份按 类型×用途 与 项目 聚合（数量/体积）
二进制本体永不入仓。
"""
from __future__ import annotations
import csv, os, re, sys, time
from collections import Counter, defaultdict

ROOT = os.path.expanduser("~")
SCANS = ["Project", "Desktop", "Documents", "Downloads"]
SKIP_DIRS = {"node_modules", ".git", "__pycache__", ".venv", "venv", ".cache", ".Trash", "Library"}
SENSITIVE_PARTS = {"述职", "baoxiao", "bxjt", "yq", "桌面 - Pray.Chow的MacBook Pro",
                   "桌面 - lute的MacBook Pro (573)", "桌面 - lute的MacBook Pro",
                   "文稿 - Pray.Chow的MacBook Pro", "文稿 - lute的MacBook Pro (573)",
                   "用所选项目新建的文件夹", "图片", "lute_job_sum"}
SENSITIVE_FILE_KW = ("学历", "身份证", "简历", "转正", "报销", "工资", "合同", "offer",
                     "密钥", "secret", "credential", "token", ".pem", ".key")
EXT_TYPES = {
    "图片(位图)": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".tiff", ".heic"},
    "图片(矢量)": {".svg"},
    "视频": {".mp4", ".mov", ".mkv", ".webm", ".m4v", ".avi"},
    "设计源": {".psd", ".ai", ".fig", ".sketch", ".afdesign"},
    "数据表": {".csv", ".xlsx", ".xls", ".tsv", ".parquet"},
    "数据JSON": {".json", ".jsonl", ".yaml", ".yml"},
}
EXT2TYPE = {e: t for t, s in EXT_TYPES.items() for e in s}
JSON_DATA_HINT = re.compile(r"(^|/)(data|datasets?|samples?|fixtures?|outputs?|results?|eval-reports?|reports?)(/|$)", re.I)

USAGE_RULES = [
    ("数据集/样本", re.compile(r"(Brand_)?Data_Lake|数据湖", re.I)),
    ("截图/过程件", re.compile(r"(截图|截屏|screenshot|screen[-_]?shot|^shot|录屏|recording|验证|verify|debug|test[-_]?|ci-|m3b-|wx\d+|img_\d+|image_\d+|untitled|pasted|clipboard|^tmp|^temp|_bak|备份)", re.I)),
    ("品牌/图标资产", re.compile(r"(^|/)(assets?|icons?|brand|logo|logos|favicons?|avatars?|badges?)(/|$)|brand|logo|icon", re.I)),
    ("生成/渲染产物", re.compile(r"(^|/)(output|outputs|generated|renders?|rendered|dist|build|results?|exports?|eval-reports?|evals?|reports?|figures)(/|$)", re.I)),
    ("数据集/样本", re.compile(r"(^|/)(data|datasets?|samples?|fixtures?|corpus|goldens?)(/|$)", re.I)),
    ("文档配图", re.compile(r"(^|/)(images?|img|figures?|figs?|media|static|public|screens|pics|photos|assets)(/|$)", re.I)),
]

def sens_file(fn: str) -> bool:
    low = fn.lower()
    return any(k.lower() in low for k in SENSITIVE_FILE_KW)

def classify_usage(rel: str, typ: str) -> str:
    for name, rx in USAGE_RULES:
        if rx.search(rel):
            return name
    if typ.startswith("数据"):
        return "数据集/样本" if "/data" in rel else "其他数据"
    return "其他"

def in_2026(path: str, mtime: float) -> bool:
    if re.search(r"2026", os.path.basename(path)):
        return True
    return time.localtime(mtime).tm_year == 2026

def scan(root: str) -> list[dict]:
    rows = []
    for top in SCANS:
        base = os.path.join(root, top)
        if not os.path.isdir(base):
            continue
        for dp, dns, fns in os.walk(base):
            dns[:] = [d for d in dns if d not in SKIP_DIRS and d not in SENSITIVE_PARTS and not d.startswith(".")]
            for fn in fns:
                if fn.startswith(".") or sens_file(fn):
                    continue
                ext = os.path.splitext(fn)[1].lower()
                typ = EXT2TYPE.get(ext)
                if not typ:
                    continue
                fp = os.path.join(dp, fn)
                rel = os.path.relpath(fp, root)
                parts = rel.split(os.sep)
                # iCloud 文稿/桌面目录名含个人标识：折叠到顶层目录
                if parts[0] in ("Documents", "Desktop") and len(parts) > 2:
                    rel = os.path.join(parts[0], *parts[2:])
                    parts = rel.split(os.sep)
                relx = rel.replace(os.sep, "/")
                if typ == "数据JSON" and not JSON_DATA_HINT.search(relx):
                    continue
                try:
                    st = os.stat(fp)
                except OSError:
                    continue
                proj = parts[1] if len(parts) > 2 else parts[0]
                rows.append({
                    "path": "~/" + relx,
                    "project": proj,
                    "type": typ,
                    "ext": ext,
                    "usage": classify_usage(relx, typ),
                    "size_kb": round(st.st_size / 1024, 1),
                    "mtime": time.strftime("%Y-%m-%d", time.localtime(st.st_mtime)),
                    "in_2026": int(in_2026(fp, st.st_mtime)),
                })
    return rows

def main():
    machine = sys.argv[1] if len(sys.argv) > 1 else "mac"
    detail = "ledger/w15-media-inventory-%s.csv" % machine
    summary = "ledger/w15-media-summary-%s.csv" % machine
    rows = scan(ROOT)
    rows.sort(key=lambda r: (-r["size_kb"]))
    # 目录级折叠：同一目录×类型×用途超过 200 个文件（数据集/帧序列）折叠为一行，避免台账被数据集撑爆
    COLLAPSE_AT = 1  # 目录粒度：同目录×类型×用途折叠为一行（文件数入 count）
    groups = defaultdict(list)
    for r in rows:
        # 数据JSON 多为流水输出，只进汇总不进明细
        if r["in_2026"] and r["type"] != "数据JSON":
            groups[(os.path.dirname(r["path"]), r["type"], r["usage"])].append(r)
    collapsed, detail_rows = set(), []
    for key, grp in groups.items():
        if len(grp) > COLLAPSE_AT:
            head = dict(grp[0])
            head["path"] = key[0] + "/"
            head["ext"] = "*." + key[1]
            head["size_kb"] = round(sum(float(g["size_kb"]) for g in grp), 1)
            head["mtime"] = min(g["mtime"] for g in grp) + "~" + max(g["mtime"] for g in grp)
            head["count"] = len(grp)
            collapsed.add(key)
            detail_rows.append(head)
    for r in rows:
        if r["in_2026"] and r["type"] != "数据JSON" and (os.path.dirname(r["path"]), r["type"], r["usage"]) not in collapsed:
            r["count"] = 1
            detail_rows.append(r)
    # 小文件聚合：目录粒度后仍为单文件且 <256KB 的，按 项目×类型×用途 聚合为一行，控制台账体积
    small = defaultdict(list); kept = []
    for r in detail_rows:
        if int(r["count"]) == 1 and float(r["size_kb"]) < 256:
            small[(r["project"], r["type"], r["usage"])].append(r)
        else:
            kept.append(r)
    for (proj, typ, usage), grp in small.items():
        kept.append({"path": "~/%s/（%s 小文件聚合）" % (proj, usage), "project": proj, "type": typ, "ext": "*",
                     "usage": usage, "size_kb": round(sum(float(g["size_kb"]) for g in grp), 1),
                     "mtime": min(g["mtime"] for g in grp)[:10] + "~" + max(g["mtime"] for g in grp)[:10],
                     "in_2026": 1, "count": len(grp)})
    detail_rows = kept
    detail_rows.sort(key=lambda r: (-float(r["size_kb"])))
    with open(detail, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["path", "project", "type", "ext", "usage", "size_kb", "mtime", "in_2026", "count"])
        w.writeheader(); w.writerows(detail_rows)
    agg = defaultdict(lambda: [0, 0.0])
    for r in rows:
        a = agg[("all", r["type"], r["usage"])]
        a[0] += 1; a[1] += r["size_kb"]
        a = agg[("2026", r["type"], r["usage"])]
        if r["in_2026"]:
            a[0] += 1; a[1] += r["size_kb"]
    for r in rows:
        a = agg[("2026-project", r["project"], "")]
        if r["in_2026"]:
            a[0] += 1; a[1] += r["size_kb"]
    with open(summary, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["scope", "type_or_project", "usage", "count", "size_mb"])
        for (scope, k, u), (n, kb) in sorted(agg.items(), key=lambda kv: -kv[1][1]):
            if n == 0:
                continue
            w.writerow([scope, k, u, n, round(kb / 1024, 1)])
    print("all", len(rows), "| 2026", len(detail_rows))
    for scope in ("all", "2026"):
        c = Counter(); s = defaultdict(float)
        for r in rows:
            if scope == "all" or r["in_2026"]:
                c[r["type"]] += 1; s[r["type"]] += r["size_kb"]
        print(scope, "by type", dict(c), "| MB", {k: round(v / 1024) for k, v in s.items()})

if __name__ == "__main__":
    main()
