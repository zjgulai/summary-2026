#!/usr/bin/env python3
"""W7 技能缺口盘点：扫描 ~/.claude/skills（W1 209 项盘点未覆盖的隐藏目录）。
输出 ledger/claude-skills-inventory.csv：定名/来源聚类/活性/哈希去重/与209项交叉。
只读源目录，不修改任何技能文件。"""
import os, csv, re, hashlib, json
from datetime import datetime
from collections import Counter

ROOT = "/Users/lute/.claude/skills"
OUT = "/Users/lute/summary_2026/ledger/claude-skills-inventory.csv"
OLD = "/Users/lute/summary_2026/ledger/skills-inventory.csv"

def frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    fm = m.group(1) if m else ""
    def field(k):
        mm = re.search(r"^" + k + r":\s*(.+)$", fm, re.M)
        return mm.group(1).strip().strip('"\'') if mm else ""
    body = text[m.end():] if m else text
    return fm, field, body

def cn_ratio(s):
    if not s: return 0.0
    cn = sum(1 for c in s if '\u4e00' <= c <= '\u9fff')
    return round(cn / max(len(s), 1), 2)

rows = []
for d in sorted(os.listdir(ROOT)):
    base = os.path.join(ROOT, d)
    if not os.path.isdir(base):
        continue
    skill = None
    for fn in os.listdir(base):
        if fn.lower() == "skill.md":
            skill = os.path.join(base, fn); break
    extra = [x for x in os.listdir(base) if x.lower() != "skill.md" and not x.startswith('.')]
    extra_dirs = [x for x in extra if os.path.isdir(os.path.join(base, x))]
    nfiles = sum(len(fs) for _, _, fs in os.walk(base))
    if not skill:
        rows.append(dict(dir=d, name=d, title="", cluster="NO-SKILL-MD", lang="", flags="",
                         size_kb=0, mtime="", hash8="", nfiles=nfiles, extra="|".join(extra_dirs), desc=""))
        continue
    text = open(skill, encoding="utf-8", errors="replace").read()
    fm, field, body = frontmatter(text)
    name = field("name") or d
    title = field("title")
    desc = field("description")
    flags = []
    for k in ("disable-model-invocation", "user-invocable", "hidden"):
        v = field(k)
        if v: flags.append(f"{k}={v}")
    if field("allowed-tools"): flags.append("allowed-tools")
    for k in ("license", "author", "version", "homepage", "repository"):
        v = field(k)
        if v: flags.append(f"{k}={v[:40]}")
    # 来源聚类
    has_biz = ("workflow:" in fm and ("input_contract:" in fm or "output_contract:" in fm))
    has_trigger = ("触发词" in desc or "何时不用" in desc or "user_summary" in fm)
    toolish = bool(field("allowed-tools")) or field("hidden") == "true"
    cr = cn_ratio(desc + title)
    if has_biz or (has_trigger and cr > 0.2):
        cluster = "biz-pack-CN"
    elif toolish:
        cluster = "tool-3rd"
    elif cr > 0.3:
        cluster = "cn-other"
    else:
        cluster = "en-other"
    st = os.stat(skill)
    h = hashlib.sha256(text.encode()).hexdigest()[:8]
    rows.append(dict(dir=d, name=name, title=title, cluster=cluster,
                     lang="CN" if cr > 0.2 else "EN", flags=";".join(flags),
                     size_kb=round(st.st_size / 1024, 1),
                     mtime=datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d"),
                     hash8=h, nfiles=nfiles, extra="|".join(extra_dirs),
                     desc=desc[:160].replace("\n", " ")))

# 交叉去重
old_names, old_hashes = set(), set()
if os.path.exists(OLD):
    for r in csv.DictReader(open(OLD)):
        old_names.add(r["name"]); old_names.add(r["dir"])
        p = r["path"]
        if os.path.exists(p):
            old_hashes.add(hashlib.sha256(open(p, encoding="utf-8", errors="replace").read().encode()).hexdigest()[:8])
name_overlap = [r["dir"] for r in rows if r["name"] in old_names or r["dir"] in old_names]
hash_dup_internal = {h: c for h, c in Counter(r["hash8"] for r in rows if r["hash8"]).items() if c > 1}
hash_overlap_old = [r["dir"] for r in rows if r["hash8"] and r["hash8"] in old_hashes]

with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)

print("TOTAL:", len(rows))
print("CLUSTERS:", dict(Counter(r["cluster"] for r in rows)))
print("LANG:", dict(Counter(r["lang"] for r in rows)))
print("MTIME_YEAR:", dict(Counter(r["mtime"][:4] for r in rows if r["mtime"])))
print("NAME_OVERLAP_209:", len(name_overlap), name_overlap[:20])
print("HASH_DUP_INTERNAL:", hash_dup_internal)
print("HASH_OVERLAP_209:", len(hash_overlap_old), hash_overlap_old[:20])
print("NO_SKILL_MD:", [r["dir"] for r in rows if r["cluster"] == "NO-SKILL-MD"])
print("RICH_DIRS(nfiles>=5):", sum(1 for r in rows if r["nfiles"] >= 5))
print("WITH_LICENSE/AUTHOR:", [r["dir"] for r in rows if "license=" in r["flags"] or "author=" in r["flags"]][:20])