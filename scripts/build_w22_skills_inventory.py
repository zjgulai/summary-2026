#!/usr/bin/env python3
"""W22 技能库盘点（Pray.Chow 的 MacBook Pro）：~/.claude/skills、~/.agents/skills、~/技能库 子目录
→ ledger/w22-macbookpray-skills-inventory.csv
每项：lib/dir/skill_md_sha8/dir_hash8/nfiles/size_kb/mtime/has_impl_py/is_p2s/mini541_same_dir/mini541_same_hash/w10_same_hash/w10_same_dir/desc/grade/reason
只读；第三方安装技能正文不入仓。去重口径：SKILL.md sha8 对 W7 541 台账（dir,hash8），目录哈希对 W10 2583 台账（hash8/skill_md_hash8）。"""
import os, csv, re, hashlib
from datetime import datetime

ROOT = os.path.expanduser("~")
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(REPO, "ledger")
OUT = os.path.join(LEDGER, "w22-macbookpray-skills-inventory.csv")
LIBS = [("~/.claude/skills", "claude"), ("~/.agents/skills", "agents"), ("~/技能库", "skill_lib")]


def load_csv(name):
    p = os.path.join(LEDGER, name)
    return list(csv.DictReader(open(p, encoding="utf-8"))) if os.path.exists(p) else []


mini541 = load_csv("claude-skills-inventory.csv")
mini541_dirs = {r["dir"] for r in mini541}
mini541_hashes = {r.get("hash8", "") for r in mini541 if r.get("hash8")}
w10 = load_csv("w10-agents-skills-inventory.csv")
w10_dir_hashes = {r.get("hash8", "") for r in w10 if r.get("hash8")}
w10_skill_hashes = {r.get("skill_md_hash8", "") for r in w10 if r.get("skill_md_hash8")}
w10_dirs = {r["dir"] for r in w10}


def file_sha8(fp):
    h = hashlib.sha256()
    with open(fp, "rb") as f:
        h.update(f.read())
    return h.hexdigest()[:8]


def dir_hash(d):
    h = hashlib.sha256(); n = 0; size = 0; impl = False
    for dp, dn, fns in os.walk(d):
        dn.sort()
        for fn in sorted(fns):
            fp = os.path.join(dp, fn)
            try:
                with open(fp, "rb") as f:
                    h.update(fn.encode()); h.update(f.read())
                size += os.path.getsize(fp); n += 1
                if fn == "implementation.py":
                    impl = True
            except OSError:
                pass
    return h.hexdigest()[:8], n, round(size / 1024, 1), impl


def fm(skill, key):
    m = re.search(rf'^{key}:\s*"?([^"\n]+)"?', skill, re.M)
    return m.group(1).strip() if m else ""


rows = []
def lib_dirs(base):
    """技能库为两层结构（技能库/<库名>/<技能>/SKILL.md），其余库为一层。"""
    for d in sorted(os.listdir(base)):
        p = os.path.join(base, d)
        if not os.path.isdir(p) or d.startswith("."):
            continue
        if os.path.isdir(os.path.join(p, "skills-genspark")) or (
                not os.path.isfile(os.path.join(p, "SKILL.md")) and any(
                    os.path.isfile(os.path.join(os.path.join(p, s), "SKILL.md")) for s in os.listdir(p)[:50] if os.path.isdir(os.path.join(p, s)))):
            for s in sorted(os.listdir(p)):
                sp = os.path.join(p, s)
                if os.path.isdir(sp) and os.path.isfile(os.path.join(sp, "SKILL.md")):
                    yield sp, f"{lib_rel}/{d}/{s}".replace("~", "~", 1), f"{lib}:{d}"
        elif os.path.isfile(os.path.join(p, "SKILL.md")):
            yield p, f"{lib_rel}/{d}", lib


for lib_rel, lib in LIBS:
    base = lib_rel.replace("~", ROOT, 1)
    if not os.path.isdir(base):
        continue
    for p, skill_rel, libname in lib_dirs(base):
        d = os.path.basename(p)
        skill_md = os.path.join(p, "SKILL.md")
        s_md = file_sha8(skill_md)
        dh, n, kb, impl = dir_hash(p)
        try:
            text = open(skill_md, encoding="utf-8", errors="replace").read(4000)
        except OSError:
            text = ""
        rows.append({
            "lib": libname, "path": skill_rel, "dir": d, "skill_md_sha8": s_md, "dir_hash8": dh, "nfiles": n, "size_kb": kb,
            "mtime": datetime.fromtimestamp(os.path.getmtime(skill_md)).strftime("%Y-%m-%d"),
            "has_impl_py": int(impl), "is_p2s": int(bool(re.match(r"^(p2s|paper2skills)", d))),
            "mini541_same_dir": int(d in mini541_dirs),
            "mini541_same_hash": int(s_md in mini541_hashes),
            "w10_same_dir": int(d in w10_dirs),
            "w10_same_hash": int(dh in w10_dir_hashes or s_md in w10_skill_hashes),
            "desc": re.sub(r"[,\n]", " ", fm(text, "description") or fm(text, "name"))[:120],
            "status": ("mirror" if (s_md in mini541_hashes or dh in w10_dir_hashes or s_md in w10_skill_hashes)
                       else "drift" if (d in mini541_dirs or d in w10_dirs) else "net_new"),
            "grade": "", "reason": "",
        })

rows.sort(key=lambda r: (r["lib"], r["dir"]))
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else
                       ["lib", "dir", "skill_md_sha8", "dir_hash8", "nfiles", "size_kb", "mtime", "has_impl_py",
                        "is_p2s", "mini541_same_dir", "mini541_same_hash", "w10_same_dir", "w10_same_hash", "desc", "grade", "reason"])
    w.writeheader(); w.writerows(rows)

print("TOTAL:", len(rows))
print("BY LIB:", {l: sum(1 for r in rows if r["lib"] == l) for l in {r["lib"] for r in rows}})
print("MINI541 same dir:", sum(r["mini541_same_dir"] for r in rows), "same SKILL.md hash:", sum(r["mini541_same_hash"] for r in rows))
print("W10 same dir:", sum(r["w10_same_dir"] for r in rows), "same hash:", sum(r["w10_same_hash"] for r in rows))
print("STATUS:", {st: sum(1 for r in rows if r["status"] == st) for st in ("mirror", "drift", "net_new")})
print("P2S:", sum(r["is_p2s"] for r in rows), "has implementation.py:", sum(r["has_impl_py"] for r in rows))
print("MTIME years:", sorted({r["mtime"][:4] for r in rows}))
