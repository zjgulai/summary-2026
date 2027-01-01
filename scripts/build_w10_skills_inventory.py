#!/usr/bin/env python3
"""W10 技能库盘点（MacBook Pro 626）：~/.agents/skills 与 ~/.claude/skills → ledger/w10-agents-skills-inventory.csv
每项：dir/库/是否p2s/l1_plane/l2_domain/p2s_code_level/has_impl_py/impl_size/nfiles/size_kb/hash8/mtime/mini541同名/desc
只读；第三方安装技能正文不入仓。"""
import os, csv, re, hashlib
from datetime import datetime

ROOT = os.path.expanduser("~")
OUT = os.path.join(ROOT, "summary_2026", "ledger", "w10-agents-skills-inventory.csv")
LIBS = [("~/.agents/skills", "agents"), ("~/.claude/skills", "claude")]

def load_mini():
    p = os.path.join(ROOT, "summary_2026", "ledger", "claude-skills-inventory.csv")
    s = set()
    if os.path.exists(p):
        for r in csv.DictReader(open(p, encoding="utf-8")):
            s.add((r["dir"], r.get("hash8", "")))
    return s

mini = load_mini()
mini_dirs = {d for d, _ in mini}
mini_hashes = {h for _, h in mini if h}

def dir_hash(d):
    h = hashlib.sha256()
    n = 0; size = 0
    for dp, dn, fns in os.walk(d):
        dn.sort()
        for fn in sorted(fns):
            fp = os.path.join(dp, fn)
            try:
                with open(fp, "rb") as f:
                    h.update(fn.encode()); h.update(f.read())
                size += os.path.getsize(fp); n += 1
            except OSError:
                pass
    return h.hexdigest()[:8], n, round(size / 1024, 1)

def fm(skill, key):
    m = re.search(rf'^{key}:\s*"?([^"\n]+)"?', skill, re.M)
    return m.group(1).strip() if m else ""

rows = []
for base, lib in LIBS:
    p = os.path.expanduser(base)
    if not os.path.isdir(p):
        continue
    for d in sorted(os.listdir(p)):
        if d.startswith("."):
            continue
        sp = os.path.join(p, d, "SKILL.md")
        if not os.path.exists(sp):
            continue
        try:
            skill = open(sp, errors="ignore").read(6000)
        except OSError:
            continue
        impl = os.path.join(p, d, "references", "implementation.py")
        has_impl = os.path.exists(impl)
        impl_size = os.path.getsize(impl) if has_impl else 0
        h8, nfiles, size_kb = dir_hash(os.path.join(p, d))
        try:
            skill_text = open(sp, encoding="utf-8", errors="replace").read()
        except OSError:
            skill_text = ""
        skill_h8 = hashlib.sha256(skill_text.encode()).hexdigest()[:8] if skill_text else ""
        mt = datetime.fromtimestamp(os.path.getmtime(sp)).strftime("%Y-%m-%d")
        rows.append({
            "lib": lib, "dir": d, "is_p2s": int(d.startswith("p2s-")),
            "l1_plane": fm(skill, "l1_plane"), "l2_domain": fm(skill, "l2_domain"),
            "p2s_code_level": fm(skill, "p2s_code_level"),
            "has_impl_py": int(has_impl), "impl_size": impl_size,
            "nfiles": nfiles, "size_kb": size_kb, "hash8": h8, "skill_md_hash8": skill_h8, "mtime": mt,
            "mini541_same_dir": int(d in mini_dirs), "mini541_same_hash": int(skill_h8 in mini_hashes),
            "desc": fm(skill, "description")[:160],
        })

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)

from collections import Counter
print("TOTAL", len(rows), dict(Counter(r["lib"] for r in rows)))
print("p2s", sum(r["is_p2s"] for r in rows), "has_impl_py", sum(r["has_impl_py"] for r in rows))
print("mini541_same_dir", sum(r["mini541_same_dir"] for r in rows), "mini541_same_hash", sum(r["mini541_same_hash"] for r in rows))
print("both same dir&hash", sum(1 for r in rows if r["mini541_same_dir"] and r["mini541_same_hash"]))
print("net new (no same dir)", sum(1 for r in rows if not r["mini541_same_dir"]))
