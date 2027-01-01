#!/usr/bin/env python3
"""W3：扫描 domains/supply/wiki 生成 INDEX.md 与 llms.txt（可重复执行，与实物一致）。"""
import os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def fm(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    d = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith((" ", "-", "\t")):
                k, v = line.split(":", 1)
                d[k.strip()] = v.strip()
    return d

cards = []
for p in sorted(glob.glob(os.path.join(ROOT, "domains", "D*", "L-*.md"))):
    d = fm(p)
    cards.append((d.get("id", "?"), d.get("title", os.path.basename(p)),
                  d.get("domain", os.path.basename(os.path.dirname(p))),
                  d.get("evidence", "?"), os.path.relpath(p, ROOT)))
sup = []
for p in sorted(glob.glob(os.path.join(ROOT, "supply", "S-*.md"))):
    d = fm(p)
    sup.append((d.get("id", "?"), d.get("title", os.path.basename(p)),
                d.get("domain_ref", "P"), d.get("evidence", "?"), os.path.relpath(p, ROOT)))

lines = ["# INDEX｜全站索引", "",
         f"> 原子能力卡 {len(cards)} 张 · 供给卡 {len(sup)} 张 · 十域综述 10 篇 · Wiki 2 篇。每页一行：ID｜标题｜域｜证据态｜路径。",
         "", "## 原子能力卡（domains/）", "",
         "| ID | 标题 | 域 | 证据态 | 路径 |", "|---|---|---|---|---|"]
for i, t, dom, ev, rel in cards:
    lines.append(f"| {i} | {t} | {dom} | {ev} | [{rel}]({rel}) |")
lines += ["", "## 技能供给卡（supply/）", "",
          "| ID | 标题 | 对标域 | 证据态 | 路径 |", "|---|---|---|---|---|"]
for i, t, dom, ev, rel in sup:
    lines.append(f"| {i} | {t} | {dom} | {ev} | [{rel}]({rel}) |")
lines += ["", "## 域综述与 Wiki", "",
          "| 页面 | 说明 |", "|---|---|"]
for dom in range(1, 11):
    rel = f"domains/D{dom:02d}/README.md"
    lines.append(f"| [{rel}]({rel}) | D{dom:02d} 域综述：沉淀/对标/缺口 |")
for rel, desc in [("wiki/glossary.md", "术语表（本机增量，对齐灵魂仓 106 术语）"),
                  ("wiki/timeline-2026.md", "2026 时间线（记忆层）"),
                  ("supply/README.md", "供给层总览与去重/重分类记录"),
                  ("ledger/grading.md", "A/B/C 分级台账（30 集群全覆盖）"),
                  ("ledger/wave2-backlog.md", "W2 排产清单"),
                  ("CHARTER.md", "萃取宪章"), ("EXECUTION-PLAN.md", "分波次执行方案")]:
    lines.append(f"| [{rel}]({rel}) | {desc} |")
open(os.path.join(ROOT, "INDEX.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")

ll = ["# llms.txt — summary_2026", "",
      "> /Users/lute/ 2026 年成果萃取层。分类框架：Sage-Native-soul 十大能力域（D01–D10）。",
      "> 证据态五态：IMPL-GATE / IMPL-PART / SPEC-ONLY / DESIGN / GAP。供给层为候选，非已验证 SOP。", "",
      "## 入口", "- [INDEX.md](INDEX.md): 全站索引",
      "- [CHARTER.md](CHARTER.md): 准入四条与安全底线",
      "- [wiki/glossary.md](wiki/glossary.md): 术语", "- [wiki/timeline-2026.md](wiki/timeline-2026.md): 时间线", "",
      "## 原子能力卡"]
for i, t, dom, ev, rel in cards:
    ll.append(f"- [{i} {t}]({rel}): {dom} · {ev}")
ll += ["", "## 技能供给卡"]
for i, t, dom, ev, rel in sup:
    ll.append(f"- [{i} {t}]({rel}): {ev}")
ll += ["", "## 域综述"]
for dom in range(1, 11):
    ll.append(f"- [D{dom:02d}](domains/D{dom:02d}/README.md)")
open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(ll) + "\n")
print(f"INDEX: {len(cards)} cards + {len(sup)} supply; llms.txt written")