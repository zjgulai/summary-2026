#!/usr/bin/env python3
"""W22 分级：按子项目给 ledger/w22-macbookpray-inventory.csv 写入 grade/reason（A 直接萃取／B 提炼后萃取／C 不萃取）。
分级依据：W1 CHARTER 准入四条；子项目级判定，行级继承。镜像行（已在其他机器台账）标 M 仅登记。"""
import csv, os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(REPO, "ledger", "w22-macbookpray-inventory.csv")

GRADE = {
    # A：核心产品/方法/知识资产，W23 进入精读
    "project/Sage_hub": ("A", "Sage 产品仓群（Sage/Sage-2.0/Sanbao/ST-Workbench/Guard_Workbench/VOA/VOC_Workbench/sage_data_asset D02–D10/sage_workflow/skill 管理/AI组织变革）：十域框架源码与文档"),
    "project/Reddit_VOC": ("A", "Reddit VOC 分析文档 3.3k：VOC 采集/分析方法与结论，与 Echo/VOC 既有卡比对净新增"),
    "project/ai_nlp_voc": ("A", "VOC NLP 工程（configs 标签字典/tests/research 数据资产）：方法与契约"),
    "project/hermes_evo": ("A", "AI 视频流水线与 dsh-storyboard MVP（src/tests/docs/runbooks）：可锚定代码与测试"),
    "KB-For-Agent": ("A", "PARA 知识库（Areas/Projects/Skills-Factory/Archives）：知识工程方法与技能工厂"),
    # B：提炼后萃取
    "project/xpert": ("B", "xpert 任务/文档 1.2k：需从项目上下文剥离"),
    "project/ecom_ana_overview": ("B", "电商分析知识库：方法提炼"),
    "project/stock_markting_ana": ("B", "库存/营销分析：方法提炼"),
    "project/business_insight": ("B", "商业洞察：方法提炼"),
    "project/hot_article": ("B", "热文分析：方法提炼"),
    "project/data_ana": ("B", "数据分析整理资料库：方法提炼，数据不搬"),
    "project/medical_audit": ("B", "医疗审计草稿/分析：方法提炼"),
    "project/audit": ("B", "审计 playbook 与 receipts：方法提炼（prod 副本已入桶）"),
    "project/adk": ("B", "ADK companion 代码与调研：方法提炼"),
    "project/ai_software": ("B", "doccanvas 等软件产出：方法提炼"),
    "project/VOA": ("B", "VOA 文档/代码：与 Sage_hub/VOA 去重后提炼"),
    "project/cdp": ("B", "PRD 与多智能体调研：方案级（SPEC）"),
    "project/AD": ("B", "广告 Agent 文档：方案级"),
    "project/AD-Growth": ("B", "AD-Growth 代码与文档：与 S-13/S-16 比对净新增"),
    "project/mkt53": ("B", "营销 53 文档：方法提炼"),
    "project/dsh_sage_playbook": ("B", "DSH/Sage playbook：与 S-17 比对净新增"),
    "project/dsh_palybook": ("B", "DSH playbook：与 dsh_sage_playbook 合并评估"),
    "project/FlowAgentic-playbook": ("B", "FlowAgentic playbook：方法提炼（flowise 克隆已入桶）"),
    "project/skills_graph": ("B", "技能图谱：方法提炼，镜像多只取净新增"),
    "project/plugin_hub": ("B", "插件中心代码/文档：方法提炼"),
    "project/under_eat_skills": ("B", "技能集：与技能台账去重后评估"),
    "project/ai_pm_library": ("B", "AI PM 资料库：方法提炼"),
    "project/distillation": ("B", "蒸馏方法文档：与本仓方法互证"),
    "project/bi_index_system": ("B", "BI 指标体系：口径提炼"),
    "project/cloud_hub": ("B", "云端 hub 文档：方法提炼"),
    "project/business_insight_hub": ("B", "商业洞察 hub 文档：方法提炼"),
    "project/Analysis_report": ("B", "分析报告：结论提炼"),
    "project/platform-operations -wiki": ("B", "平台运营 wiki：镜像 44%，只取净新增"),
    "project/lute_skills_starlink": ("B", "starlink 技能库：镜像 53%，净新增技能与 W1 台账去重"),
    "project/freefish": ("B", "闲鱼相关项目：方法待 W23 判定"),
    "ai-now": ("B", "ai-now 记忆归档与配置（技能语料已入桶）"),
    "Documents": ("B", "Codex/Qoder 会话产出与多模态知识蒸馏研究：按价值筛选"),
    "产品库": ("B", "Sanbao 文档/AGENTS/CONTEXT 与产品物料：文档提炼，物料不搬"),
    "Notes-Export": ("B", "Apple 备忘录导出：须隐私筛查后提炼"),
    "Notes-PARA-Organized": ("B", "备忘录 PARA 整理稿：须隐私筛查后提炼"),
    "side_info": ("B", "辅助信息文档：待 W23 判定"),
    "Gain-SB": ("B", "Gain-SB 文档：待 W23 判定"),
    "yqx_video": ("B", "视频脚本/工程：待 W23 判定"),
    "model-matchmaker": ("B", "模型匹配工具：方法提炼"),
    "方法库": ("B", "VOC 洞察自动化工作流：方法提炼"),
    "(home)": ("B", "主目录散文件（诊断报告/脚本/Para 脚本）：逐件判定"),
    "context-snapshots": ("B", "上下文快照：待 W23 判定"),
    "project/prompt-analysis": ("B", "提示词分析：方法提炼"),
    "project/lute_digital_process": ("B", "数字化流程文档：待判定"),
    "project/Sage-lark-kb": ("B", "Sage 飞书知识库脚本：方法提炼"),
    "project/Pic_ZYT": ("B", "图片相关脚本：待判定"),
    "crowdtest_eval": ("B", "评测报告 1 份（运行输出已入桶）"),
    "docs": ("B", "单份文档：待判定"),
    "project/知识库标准": ("B", "知识库标准文档"),
    "project/ai_product_select": ("B", "AI 产品选型文档：方法提炼"),
    "project/SI": ("B", "SI 残留 2 行：W1 已覆盖 SI-Agent"),
    "project/ai_employ_platform": ("B", "1 行：待判定"),
    # C：不萃取
    "Downloads": ("C", "下载目录交付包/安装件：以 Project 现行副本为准，镜像 11%"),
    "技能库": ("C", "skills-genspark 217 项第三方技能正文：仅台账登记目录体系"),
    "project/Github": ("C", "GitHub 克隆：第三方正文不入仓（repos 已入桶）"),
    "project/DTC-Agent": ("C", "26/28 为其他机器镜像，净新增 2 行：已在 S-25 覆盖"),
    "project/mas-router-method": ("C", "64/72 镜像，已在 L-055 覆盖"),
    "project/kb": ("C", "75% 镜像，W1 已覆盖 kb/knowledge-v2"),
    "project/Plugins": ("C", "2 行插件配置：待有更多证据再议"),
    "project/codex_review": ("C", "2 行：过程件"),
    "project/lute_bug": ("C", "1 行：过程件"),
    "project/job_goal": ("C", "3 行非文档：过程件"),
    "project/workflow_a_validation.py": ("C", "单文件验证脚本：过程件"),
    "project/workflow_a_validation_report.md": ("C", "单份验证报告：过程件"),
    "project/yqx": ("C", "1 行：过程件"),
    "project/_archive": ("C", "归档 1 行"),
    "Claude": ("C", "2 行镜像：工具状态"),
    "DoubaoWork": ("C", "工具状态文件"),
}


def key_of(path, top):
    p = path.split("/")
    if top == "project" and len(p) > 2 and not p[2].endswith((".py", ".md")):
        return "project/" + p[2]
    if top == "project":
        return "project/" + p[2]
    return top


rows = list(csv.DictReader(open(P, encoding="utf-8")))
ungraded = set()
for r in rows:
    k = key_of(r["path"], r["top"])
    g = GRADE.get(k)
    if not g:
        ungraded.add(k); g = ("B", "未单列子项目：W23 逐项判定")
    if r["mini_mirror"] or r["pro626_mirror"] or r["air_mirror"]:
        r["grade"] = "M"; r["reason"] = "镜像（已在其他机器台账）仅登记"
    else:
        r["grade"], r["reason"] = g

with open(P, "w", newline="", encoding="utf-8") as f:
    fields = [k for k in rows[0].keys() if k not in ("grade", "reason")] + ["grade", "reason"]
    w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    w.writeheader(); w.writerows(rows)
from collections import Counter
print("GRADES:", dict(Counter(r["grade"] for r in rows)))
print("UNGRADED KEYS:", sorted(ungraded))
print("NET NEW A:", sum(1 for r in rows if r["grade"] == "A"),
      "B:", sum(1 for r in rows if r["grade"] == "B"), "C:", sum(1 for r in rows if r["grade"] == "C"))
print("A by subproject:", Counter(key_of(r["path"], r["top"]) for r in rows if r["grade"] == "A").most_common())
