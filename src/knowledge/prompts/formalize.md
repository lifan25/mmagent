<!-- provenance: paper_skeleton + self_designed validation constraints -->
# 知识形式化（草案）

论文依据：BIBM §III-B, pp.1713–1714。论文给出 knowledge、candidate predicates、examples 和目标疾病的模板骨架，但未在此处刊出 `{examples}` 的正文。下列占位结构据此整理；格式校验和来源约束是本项目自设计。

```text
Formalize the following knowledge into first-order logical expression.
Here are examples:
{examples_or_explicitly_empty}
Here is the knowledge of {disease}:
{source_linked_knowledge}
(End of knowledge)
Candidate predicates:
{predicate_name_and_definition_list}
Now output first-order logical expressions for diagnosing {disease}.
```

自设计约束：仅使用给定谓词；使用统一患者变量；输出每条规则的来源片段 ID；保留原文条件、否定和不确定性；知识不足时返回 `INSUFFICIENT_SOURCE`；不要生成药物建议。未运行模型时，不产生自动提取规则。
