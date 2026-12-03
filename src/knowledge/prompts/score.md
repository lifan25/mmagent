<!-- provenance: self_designed; the paper describes criteria but does not publish the prompt/examples -->
# FOL 评分提示（自设计草案，非作者原模板）

论文依据：BIBM §III-B, p.1714。论文描述 0–20 分，并检查符号使用、谓词是否有效、逻辑关系是否准确、知识表达是否完整；提到三个上下文示例，但未给出评分 prompt 与三个示例正文。

```text
Review the candidate first-order rules using only the supplied source and predicate list.
Score each dimension from 0 to 5:
1. Syntax and connective/implication symbols are well formed.
2. Every predicate exists in the supplied predicate inventory and is used consistently.
3. The logical relationships preserve the source, including conditions, negation, and uncertainty.
4. The rules cover the source-supported diagnostic content without adding unsupported claims.
Return the four scores, total (0-20), concise evidence-linked issues, and actionable revisions.
Do not infer missing medical facts. If a dimension cannot be judged, state why and do not award an unsupported pass.
```

评分维度的细化、JSON 输出要求以及没有来源支持时不通过，是本项目自设计。自评分不替代人工来源审核。论文所述接受条件为分数 **大于 15**，不是大于等于 15；迭代次数为 10。此处不执行评分。
