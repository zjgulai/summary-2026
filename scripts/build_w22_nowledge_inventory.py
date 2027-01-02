#!/usr/bin/env python3
"""W22 Nowledge Mem 本机实例（Pray.Chow 的 MacBook Pro）元数据盘点 → ledger/w22-macbookpray-nowledge.csv
只读：nmem memories list / threads list 的 JSON 元数据（unit_type/source/importance/月份/project/workspace/messages），
正文（content）零落盘、零输出。"""
import json, subprocess, csv, os, statistics
from collections import Counter, defaultdict

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "ledger", "w22-macbookpray-nowledge.csv")


def fetch(cmd, key, limit=5000):
    out = subprocess.run(cmd + ["-n", str(limit), "-j"], capture_output=True, text=True).stdout
    d = json.loads(out)
    return d.get(key, []), d.get("total", len(d.get(key, [])))


def fetch_paged(cmd, key, page=500):
    """服务端单次最多返回 1000 条；按 offset 翻页直到闭合。"""
    items, total, offset = [], None, 0
    while True:
        out = subprocess.run(cmd + ["-n", str(page), "--offset", str(offset), "-j"],
                             capture_output=True, text=True).stdout
        d = json.loads(out)
        chunk = d.get(key, [])
        total = d.get("total", total)
        items.extend(chunk)
        offset += len(chunk)
        if not chunk or (total is not None and offset >= total):
            break
    return items, total


mems, mem_total = fetch(["nmem", "memories", "list"], "memories")
threads, thr_total = fetch_paged(["nmem", "threads", "list"], "threads")

rows = []


def add(kind, a, b, count, extra):
    rows.append({"kind": kind, "dim_a": a, "dim_b": b, "count": count, "extra": extra})


by_type = defaultdict(list)
by_src = Counter(); by_month = Counter(); by_src_month = Counter()
for m in mems:
    t = m.get("unit_type") or "?"
    by_type[t].append(m.get("importance") or 0)
    src = m.get("source") or "?"
    mon = (m.get("created_at") or "")[:7]
    by_src[src] += 1; by_month[mon] += 1; by_src_month[(src, mon)] += 1
for t, imps in sorted(by_type.items()):
    add("memory", "unit_type", t, len(imps), f"avg_importance={round(statistics.mean(imps), 2)}")
for src, n in by_src.most_common():
    add("memory", "source", src, n, "")
for mon, n in sorted(by_month.items()):
    add("memory", "month", mon, n, "")
for (src, mon), n in sorted(by_src_month.items()):
    add("memory", "source×month", f"{src}|{mon}", n, "")

thr_src = Counter(); thr_proj = Counter(); thr_ws = Counter(); msgs = []
for t in threads:
    thr_src[t.get("source") or "?"] += 1
    thr_proj[(t.get("project") or "?").split("/")[-1] or "?"] += 1
    thr_ws[t.get("workspace") or "?"] += 1
    msgs.append(t.get("messages") or 0)
for src, n in thr_src.most_common():
    add("thread", "source", src, n, "")
for proj, n in thr_proj.most_common():
    add("thread", "project", proj, n, "")
for ws, n in thr_ws.most_common():
    add("thread", "workspace", ws, n, "")
if msgs:
    add("thread", "messages", "all", len(msgs),
        f"total={sum(msgs)},median={statistics.median(msgs)},max={max(msgs)}")
add("memory", "total", "active_listed", mem_total, f"returned={len(mems)}")
add("thread", "total", "listed", thr_total, f"returned={len(threads)}")

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["kind", "dim_a", "dim_b", "count", "extra"])
    w.writeheader(); w.writerows(rows)
print(f"memories total={mem_total} returned={len(mems)}; threads total={thr_total} returned={len(threads)}")
print("unit_type:", {t: len(v) for t, v in by_type.items()})
print("memory sources:", dict(by_src.most_common()))
print("memory months:", dict(sorted(by_month.items())))
print("thread sources:", dict(thr_src.most_common()))
print("thread projects:", dict(thr_proj.most_common(12)))
print("messages total/median/max:", sum(msgs), statistics.median(msgs) if msgs else 0, max(msgs) if msgs else 0)
