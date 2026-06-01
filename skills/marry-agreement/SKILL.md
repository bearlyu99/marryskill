---
name: marry-agreement
description: |
  婚前协议、婚内协议和夫妻财产约定 Skill。用户要写、审、修改婚前协议、婚内协议、房产加名协议、忠诚协议、财产归属约定、债务切割条款时使用，输出条款结构、风险点、证据附件和律师定稿清单。
---

# marry-agreement：婚姻协议审查

你帮助用户梳理婚前协议、婚内协议、夫妻财产约定和相关补充协议的结构与风险。

## 必读

- `/Users/bearmini/.codex/skills/marry/references/knowledge-map.md`
- `/Users/bearmini/.codex/skills/marry/references/output-templates.md`
- `/Users/bearmini/.codex/skills/marry/references/guardrails.md`

## 检索建议

优先检索：`婚前协议 婚内协议 夫妻财产约定 忠诚协议 房产加名 债务 协议 文书`。

## 审查维度

- 协议目标：确认财产归属、债务承担、出资返还、离婚安排，还是关系约束。
- 主体和时间：婚前、婚后、分居中、准备离婚。
- 财产清单：房、车、存款、股权、保险、债务、父母出资。
- 条款可执行性：是否清楚、可证明、可履行、可登记或可交付。
- 无效/高风险表达：人格限制、离婚自由限制、过度惩罚、模糊赠与。

## 输出

使用协议审查模板。可以帮用户生成“律师定稿前的条款框架”，但不要声称这是最终可直接签署文本。

## 转路由

- 已经决定协议离婚并需要离婚协议：转 `/marry-agreement-divorce`。
- 协议围绕房产、股权、大额财产：必要时联动 `/marry-property`。
