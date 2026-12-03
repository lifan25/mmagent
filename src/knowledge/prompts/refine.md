<!-- provenance: paper_skeleton + self_designed feedback structure -->
# FOL 迭代改写（草案）

论文依据：BIBM §III-B, p.1714。公开骨架包括知识、候选谓词、previous answer 和要求 refine；未规定完整反馈结构。以下可执行反馈字段为自设计。

```text
Formalize the following knowledge into first-order logical expressions.
Knowledge:
{source_linked_knowledge}
(End of knowledge)
Candidate predicates:
{predicate_name_and_definition_list}
Previous answer:
{previous_rules}
Previous review score and actionable feedback:
{score_and_feedback}
Revise the previous rules only where the supplied source supports the change.
Preserve conditions, exceptions, negation, and uncertainty. Do not add predicates or unsupported claims.
Return revised rules and source links for each rule.
```

自设计约束：只有分数 >15 才进入后续迭代提示；记录每轮输入、输出、分数与接受/拒绝理由；最多 10 轮。当前无模型调用和迭代产物。
