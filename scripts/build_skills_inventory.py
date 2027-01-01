#!/usr/bin/env python3
"""W1 技能专项盘点：扫描各技能库 SKILL.md，提取 name/description，输出 ledger/skills-inventory.csv。"""
import os, csv, re
ROOT = "/Users/lute"
SKILL_ROOTS = [
    ("ai-now/skills", "ai-now"),
    ("ai-now/skills-active", "ai-now-active"),
    ("ai-now/skill-pending", "ai-now-pending"),
    ("Project/any2skills/skills", "any2skills"),
    ("Project/lute_skills_starlink/core_skills_library", "starlink"),
    ("Project/SI-Agent/skills", "SI-Agent"),
    ("Project/SI-Agent/houxuan-skills", "SI-Agent-candidate"),
    ("Project/VOC-Agent/runtime", "VOC-runtime"),
    ("Doubao/skills", "Doubao"),
    ("DoubaoWork/skills", "DoubaoWork"),
]
OUT = os.path.join(ROOT, "summary_2026", "ledger", "skills-inventory.csv")

def frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    name = desc = ""
    if m:
        fm = m.group(1)
        nm = re.search(r"^name:\s*(.+)$", fm, re.M)
        dm = re.search(r"^description:\s*(.+)$", fm, re.M | re.S)
        if nm: name = nm.group(1).strip().strip('"\'')
        if dm: desc = dm.group(1).split("\n")[0].strip().strip('"\'')
    if not name:
        h = re.search(r"^#\s+(.+)$", text, re.M)
        if h: name = h.group(1).strip()
    return name, desc[:300]

rows = []
for rel, lib in SKILL_ROOTS:
    base = os.path.join(ROOT, rel)
    if not os.path.isdir(base):
        continue
    for dirpath, dirnames, filenames in os.walk(base):
        dirnames[:] = [d for d in dirnames if d not in ("node_modules", ".git", "__pycache__")]
        for fn in filenames:
            if fn.lower() == "skill.md":
                fp = os.path.join(dirpath, fn)
                try:
                    text = open(fp, encoding="utf-8", errors="replace").read()
                except OSError:
                    continue
                name, desc = frontmatter(text)
                st = os.stat(fp)
                from datetime import datetime
                rows.append({"lib": lib, "dir": os.path.basename(dirpath),
                             "name": name or os.path.basename(dirpath),
                             "description": desc, "path": fp,
                             "size_kb": round(st.st_size/1024, 1),
                             "mtime": datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d")})
rows.sort(key=lambda r: (r["lib"], r["name"]))
with open(OUT, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["lib","dir","name","description","path","size_kb","mtime"])
    w.writeheader(); w.writerows(rows)
from collections import Counter
print("TOTAL SKILLS:", len(rows))
print(dict(Counter(r["lib"] for r in rows)))
names = Counter(r["name"] for r in rows)
print("重名技能:", {k: v for k, v in names.items() if v > 1})