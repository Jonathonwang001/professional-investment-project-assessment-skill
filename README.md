# Professional Investment Project Assessment Skill

> An institutional-quality workflow skill for PE/VC, industrial investment, strategic investment, and fund-LP project assessment.

[简体中文](#简体中文) | [English](#english)

---

## 简体中文

### 简介

本技能用于完成或修订**机构级项目投资评估**，适用于PE/VC、产业投资、战略投资、基金LP与高风险投决项目。它将GP材料、财务/法务/业务/技术尽调、管理层经营数据、会议纪要、模型和公开资料组织为可追溯证据链，并同时交付领导主评估报告、领导质询支持详版及公式化LP收益模型。

### 核心能力

| 模块 | 交付要求 |
|---|---|
| 多源尽调 | 来源登记、证据分级、事实矩阵、冲突裁决和更新决策台账 |
| 实际交易约束 | 将会议纪要中的可得资料、不可谈事项、ESOP、价格与治理边界转化为可执行内部建议 |
| 三法估值 | SOTP、可比公司、DCF的独立假设、适用理由、敏感性和估值桥 |
| LP收益模型 | 完全摊薄持股、新老股、ESOP、费用、Carry、上市/非上市退出、IRR/MOIC/DPI/TVPI及敏感性 |
| 双版本报告 | 宋体主评估报告与领导质询支持详版，附同内容黄色高亮定位版 |
| 战略协同溢价 | 反事实、单项协同现金流、概率加权NPV、现金流归属、战略溢价上限、治理与失败情景 |
| 质量复核 | 公式错误缓存、来源评论、跨文件结论、Office完整性和版式检查 |

### 战略协同的使用原则

本技能将战略协同溢价视为独立、可量化的资本配置判断。战略溢价必须同时满足**可识别、可量化、可归属、可执行、可增量**五道闸门。若协同收益不通过订单、利润分成、协议、持股或退出价值回流基金LP，基金LP可支持的战略溢价为零。不得以产业地位、品牌背书、未签约客户、送样、政策或战略投资者身份直接推导溢价。

### 安装与使用

将本目录作为技能包安装，或将 `SKILL.md` 导入支持技能的Agent环境。触发项目投资研判任务时，先阅读 `SKILL.md`，再按其指引加载相应的 `references/` 与 `templates/` 资源。

模型重算后可使用以下命令进行只读审计：

```bash
python scripts/audit_investment_model.py <模型路径.xlsx>
```

该脚本统计公式、查找错误缓存，并列出缺少来源评论的数值候选；不会修改模型。

### 资源结构

```text
.
├── SKILL.md
├── references/
│   ├── evidence_and_decision_rules.md
│   ├── valuation_and_returns_framework.md
│   ├── strategic_synergy_premium_framework.md
│   └── report_model_delivery_standard.md
├── templates/
│   ├── dual_report_outlines.md
│   ├── source_evidence_decision_register.md
│   ├── lp_returns_model_tab_map.md
│   └── strategic_synergy_value_bridge.md
└── scripts/
    └── audit_investment_model.py
```

### 使用边界

本仓库提供研究、估值和模型工程方法，不构成个性化投资建议、交易承诺或法律/税务意见。所有硬编码数据必须可追溯至来源；未验证材料必须明确标识，不能写为已审验事实。

---

## English

### Overview

This skill supports **institutional-quality investment project assessment** for private equity, venture capital, industrial investment, strategic investment, and fund-LP decisions. It converts GP materials, third-party diligence, management data, meeting minutes, financial models, and public information into an auditable evidence chain and produces an executive assessment report, a detailed leadership challenge/Q&A report, and a formula-driven LP return model.

### What It Covers

| Module | Required Output |
|---|---|
| Multi-source diligence | Source register, evidence tiers, fact matrix, conflict adjudication, and decision log |
| Executable deal terms | Meeting-minute constraints, unavailable information, non-negotiables, ESOP, valuation, and governance translated into an executable internal decision |
| Three valuation methods | SOTP, public comps, and DCF with assumptions, rationale, sensitivities, and valuation bridge |
| LP return model | Fully diluted ownership, primary/secondary structure, ESOP, fees, carry, public/private exits, IRR/MOIC/DPI/TVPI, and sensitivities |
| Dual reports | Songti-based Chinese executive assessment and detailed leadership challenge/Q&A report, each with a yellow-highlighted change locator version |
| Strategic synergy premium | Counterfactuals, discrete synergy cash flows, probability-weighted NPV, value attribution, premium cap, governance, and failure cases |
| QA | Formula-cache checks, source comments, cross-file consistency, Office-package integrity, and visual-layout review |

### Strategic Premium Rule

Strategic premium is not a qualitative label. It must pass five gates: **identifiable, quantifiable, attributable, executable, and incremental**. If the synergy cash flow does not return to the fund LP through verifiable orders, profit sharing, agreements, ownership, or exit value, the strategic premium supportable by the LP is zero.

### Installation and Use

Install this directory as a skill package or import `SKILL.md` into a skills-enabled agent environment. Start with `SKILL.md`, then load the relevant references and templates for the deal at hand.

After recalculation, audit a workbook without modifying it:

```bash
python scripts/audit_investment_model.py <workbook.xlsx>
```

The script counts formulas, identifies cached formula errors, and lists numeric-input candidates without source comments.

### Scope Disclaimer

This repository provides research, valuation, and financial-model engineering methods. It is not personalized investment advice, a transaction commitment, or legal/tax advice. Every hardcoded data point must remain traceable to a source, and unverified information must be labeled accordingly.

## License

Released under the MIT License. See [LICENSE](LICENSE).
