# 用药核查接口自检记录（synthetic fixture）

状态：本地确定性接口检查；不是医学验证、真实候选审查或 BIBM 论文方法复现。

## 输入与版本

- 共享契约参考：`docs/protocol.md` 0.1-draft。
- 核查实现：`src/knowledge/check.py`。
- 规则：`src/knowledge/rules/fixture_rule.json`，ID `SYNTH-CHECK-001`，version `0.1`，仅 synthetic。
- 病例/候选：测试代码内明确虚构，编号 `SYNTH-C-001`，药物编码 `fixture-drug:DEMO-1`。这不是实际药物。
- 运行命令：`PYTHONPATH=src/knowledge python -m unittest discover -s src/knowledge/tests -v`。
- 当前执行环境 `python` 命令不可用，但 `python3` 为 3.10.12；以下检查已实际运行并通过。

## 分支预期与实现覆盖

| 情况 | 预期状态 | 记录内容 |
|---|---|---|
| 明确虚构字段为 true，匹配已加载规则 | issues_found | rule_id、候选编码、匹配事实、来源标注 |
| 字段明确为 false，规则完整执行 | checked | applied rule、checked 数量；不表示安全 |
| 适用规则所需字段缺失/unknown | insufficient_information | missing_fields 含字段与规则 |
| 没加载规则 | not_checked | `no_applicable_loaded_rules` |
| 候选编码未覆盖 | not_checked | 没有 finding；仍属未检查 |
| 真实来源规则仍为 draft | not_checked | `not_reviewed` 原因；规则不执行 |

实际结果：上述命令运行 6 项 unittest，全部通过（2026-12-04）。这只验证接口分支与虚构规则行为，不代表医疗知识、药物编码或临床效能得到验证。

`checked` 仅表示某条规则在此虚构接口中完成条件比较；输出范围不是临床安全判断。实现不筛除/重排候选，也不声称提高推荐指标。

## 与正式核查的差距

目前只有单条件 equality 的最小语义，尚未支持复杂逻辑、否定/时间条件、复合编码关系、疾病诊断推理、规则来源自动验证或完整共享协议校验。规则人工复核/医学专业审核均未发生。B 尚未提供药物编码说明，故没有选真实药物规则；不得把本 fixture 移入真实路径。
