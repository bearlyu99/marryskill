# marryskill 建设报告

生成时间：2026-06-01

## 目标

参考 `skill-creator` 和 `dbs` 系列主入口路由方式，在 `/Users/bearmini/.codex/skills` 下建立一套婚姻家事法律 Skill 工具箱。

## 已创建结构

主入口：

- `/Users/bearmini/.codex/skills/marry/SKILL.md`

专项 Skill：

- `/Users/bearmini/.codex/skills/marry-triage/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-premarital/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-betrothal/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-agreement/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-agreement-divorce/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-litigation-divorce/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-property/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-child-custody/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-debt/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-domestic-violence/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-evidence/SKILL.md`
- `/Users/bearmini/.codex/skills/marry-law-research/SKILL.md`

共用资源：

- `/Users/bearmini/.codex/skills/marry/references/route-matrix.md`
- `/Users/bearmini/.codex/skills/marry/references/knowledge-map.md`
- `/Users/bearmini/.codex/skills/marry/references/guardrails.md`
- `/Users/bearmini/.codex/skills/marry/references/output-templates.md`
- `/Users/bearmini/.codex/skills/marry/references/authority-sources.md`
- `/Users/bearmini/.codex/skills/marry/scripts/search_marriage_kb.py`

每个 Skill 均已生成 `agents/openai.yaml`。

## 知识库接入

本地知识库入口：

- `/Users/bearmini/Desktop/03_老吕/2026最重要的事情/07_法律知识库/00_入口/00_HOME_婚姻法律知识库.md`

已接入检索脚本：

```bash
python3 /Users/bearmini/.codex/skills/marry/scripts/search_marriage_kb.py 彩礼 返还 --limit 8
```

本地知识库主题覆盖：

- 婚前结婚与彩礼
- 离婚程序与诉讼
- 子女抚养
- 夫妻共同财产
- 债务与财产保全
- 过错第三者与侵权
- 家暴与人身安全
- 证据与取证
- 协议与文书
- 再婚继承与养老
- 关系风险识别

## 官方法源补充

已在 `authority-sources.md` 固定官方入口：

- 国家法律法规数据库：《中华人民共和国民法典》
- 最高人民法院：民法典婚姻家庭编解释（一）
- 最高人民法院：民法典婚姻家庭编解释（二）发布会
- 最高人民法院：涉彩礼纠纷案件适用法律若干问题的规定
- 中国人大网：《中华人民共和国反家庭暴力法》
- 最高人民法院：人身安全保护令司法解释
- 中国政府网：《中华人民共和国妇女权益保障法》
- 国家法律法规数据库：《中华人民共和国未成年人保护法》

## 验证结果

结构检查：

- `marry*` Skill 目录数量：13
- 文件数量：32
- TODO 模板残留：0
- 所有 `marry*` Skill 通过 `quick_validate.py`

检索脚本验证：

- `彩礼 返还 --limit 2` 可召回本地 MLK 材料
- `家暴 保护令 证据 --body --limit 3` 可召回家暴与证据主题材料

路由测试：

| 测试问题 | 期望路由 | 结果 |
|---|---|---|
| 我要离婚但对方不同意 | `/marry-litigation-divorce` | PASS |
| 彩礼还能不能退 | `/marry-betrothal` | PASS |
| 婚前买的房离婚怎么分 | `/marry-property` | PASS |
| 孩子抚养权怎么争取 | `/marry-child-custody` | PASS |
| 对方转移财产怎么办 | `/marry-property` | PASS |
| 家暴了现在怎么办 | `/marry-domestic-violence` | PASS |
| 离婚协议怎么写 | `/marry-agreement-divorce` | PASS |
| 夫妻债务我需要承担吗 | `/marry-debt` | PASS |
| 最新婚姻司法解释是什么 | `/marry-law-research` | PASS |

## 后续可迭代缺口

1. 可以继续增加真实咨询样本，做更细的 route regression。
2. 可以把每个专项 Skill 的常用输出模板进一步产品化，例如协议条款审查表、证据附件清单、律师沟通单。
3. 地方法院流程、调查令、保全、保护令表格需要按城市逐步补充，不能用全国通用答案替代。
4. 未来遇到“最新法”“某地口径”“知识库没有”的问题，应使用 `/marry-law-research` 联网核验后再补充。
