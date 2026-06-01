# marryskill

婚姻家事法律 Codex Skill 工具箱。

## 结构

- `skills/marry`：主入口，负责识别婚姻家事问题并路由到专项 Skill。
- `skills/marry-*`：专项 Skill，覆盖婚前、彩礼、协议离婚、诉讼离婚、夫妻财产、子女抚养、夫妻债务、家暴保护、证据准备和法源核验。
- `marryskill_建设报告.md`：建设过程、结构、验证和后续迭代缺口。

## 使用

把 `skills/` 下的目录复制或同步到 Codex 的 Skill 目录：

```bash
cp -R skills/marry* ~/.codex/skills/
```

然后在 Codex 里使用：

```text
/marry
```

或直接触发具体专项：

```text
/marry-litigation-divorce
/marry-property
/marry-child-custody
/marry-domestic-violence
```

## 边界

本 Skill 用于婚姻家事问题分诊、法律信息整理、证据清单和律师沟通准备，不替代执业律师对完整材料的审查。
