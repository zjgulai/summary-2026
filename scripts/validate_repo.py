#!/usr/bin/env python3
"""W4 治理校验：死链检查 + 元数据完整性 + 敏感信息终扫 + MECE 归域唯一性。只读校验，退出码非零即阻断。"""
import os, re, glob, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
errors = []

mds = [p for p in glob.glob(os.path.join(ROOT, "**", "*.md"), recursive=True)
       if ".git" not in p]
# 1. 死链（相对路径 md 链接）
link_re = re.compile(r"\[[^\]]*\]\(([^)#\s]+)(?:#[^)]*)?\)")
for p in mds:
    base = os.path.dirname(p)
    for m in link_re.finditer(open(p, encoding="utf-8").read()):
        t = m.group(1)
        if t.startswith(("http", "mailto:")):
            continue
        if not os.path.exists(os.path.normpath(os.path.join(base, t))):
            errors.append(f"DEADLINK {os.path.relpath(p,ROOT)} -> {t}")
# 2. 能力卡元数据 + 归域唯一性
ids = {}
for p in glob.glob(os.path.join(ROOT, "domains", "D*", "L-*.md")) + glob.glob(os.path.join(ROOT, "supply", "S-*.md")):
    text = open(p, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not m:
        errors.append(f"NO-FRONTMATTER {p}"); continue
    fm = m.group(1)
    for key in ("id:", "title:", "evidence:", "source:"):
        if key not in fm:
            errors.append(f"MISSING-{key[:-1]} {os.path.relpath(p,ROOT)}")
    idm = re.search(r"^id:\s*(\S+)", fm, re.M)
    if idm:
        cid = idm.group(1)
        if cid in ids:
            errors.append(f"DUP-ID {cid}: {ids[cid]} & {p}")
        ids[cid] = p
    ev = re.search(r"^evidence:\s*(\S+)", fm, re.M)
    if ev and ev.group(1) not in ("IMPL-GATE", "IMPL-PART", "SPEC-ONLY", "DESIGN", "GAP"):
        errors.append(f"BAD-EVIDENCE {p}: {ev.group(1)}")
# 3. 敏感信息终扫（全部待提交文本）
pat = re.compile(r"(-----BEGIN [A-Z ]*PRIVATE KEY-----|ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-[A-Za-z0-9-]{10,}|ou_[a-f0-9]{32}|password\s*[:=]\s*\S+)", re.I)
for p in mds + glob.glob(os.path.join(ROOT, "**", "*.py"), recursive=True) + glob.glob(os.path.join(ROOT, "**", "*.csv"), recursive=True):
    if ".git" in p:
        continue
    try:
        text = open(p, encoding="utf-8", errors="replace").read()
    except OSError:
        continue
    for m in pat.finditer(text):
        errors.append(f"SECRET? {os.path.relpath(p,ROOT)}: {m.group(0)[:24]}...")
# 4. 禁止扩展名入库
for p in glob.glob(os.path.join(ROOT, "**", "*"), recursive=True):
    if ".git" in p:
        continue
    if os.path.isfile(p) and p.lower().endswith((".pem", ".key", ".p12", ".env", ".zip", ".tgz", ".sqlite", ".db")):
        errors.append(f"FORBIDDEN-FILE {os.path.relpath(p,ROOT)}")

if errors:
    print("\n".join(errors)); print(f"FAIL: {len(errors)} issue(s)"); sys.exit(1)
print(f"PASS: {len(mds)} md checked, {len(ids)} cards unique, no dead links / secrets / forbidden files")