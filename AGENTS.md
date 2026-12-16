<!-- AUTO-GENERATED FROM SKILL.md BY scripts/enforce_bias_lints.py. DO NOT EDIT DIRECTLY. -->
# Bias Correction Agent Rules

> 触发范围：审查高后果判断的前提漏洞与偏误，或明确挑错/复盘；建构走 thinking-models，简单禁触。

1. 边界：只查前提漏洞；复合仅1段清洗+证伪，方案交 `thinking-models`，禁双开。
2. 规则：纯事实旁路；价值权衡不误诊；限1-2个偏误，禁内部编号。
3. 停机：“有没有可能……”切入，反方自检1次即停；见 `scripts/`。
