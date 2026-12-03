<!-- provenance: paper_skeleton + self_designed input/output labels -->
# 疾病知识摘要（草案）

论文依据：Zhang et al., IEEE BIBM 2023, §III-A, p.1713。原文公开模板的关键结构为：`Medical Knowledge Summarization`、提供疾病 D 的知识块、按 query 摘要且不超过 500 words。以下 XML 标签与来源保留约束是本项目自设计，未声称为论文原提示词全文。

```text
Medical Knowledge Summarization
Query: {query}
Here is the content of the medical knowledge of D:
{source_chunks}
Summarize the above medical knowledge chunks with the query: {query} within 500 words.
```

本地输出约定（自设计）：每条摘要陈述附 source_id 和原文位置；区分明确条件、否定和不确定措辞；来源未支持的内容输出 `unsupported_or_missing`，不补充常识。此模板尚未调用模型。
