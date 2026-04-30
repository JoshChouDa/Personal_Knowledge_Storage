# CLAUDE.md

## 知识库检索指南

当用户向 Claude Code 提问时，应在此知识库中检索相关内容。

### 目录结构

| 目录 | 内容 |
|------|------|
| `ai/` | AI/ML 学习笔记、模型原理、论文阅读 |
| `programming/` | 编程语言、框架、最佳实践、代码片段 |
| `reading/` | 文章、论文、书籍的阅读笔记 |
| `projects/` | 项目记录、复盘、经验教训 |
| `ideas/` | 灵感碎片、待探索方向 |
| `pcie/` | PCIe 相关笔记，按子类细分（protocol/ 协议规范、databook/ 控制器文档） |
| `hardware/` | 硬件协议、总线规范、电路设计 |
| `tools/` | 开发工具、效率工具使用笔记 |
| `daily/` | 每日日志与周记 |

### LLM 检索策略

查询知识库时按以下流程：

1. **定位相关笔记** — 用 Grep 搜索关键词，或用 Glob 列出某目录下所有笔记
2. **快速判断相关性** — 优先阅读每篇笔记的 `## 一句话总结` 和 `## 标签` 字段
3. **深度阅读** — 对匹配的笔记阅读全文 `## 笔记` 部分
4. **顺藤摸瓜** — 检查 `## 相关笔记` 中的 wiki-link，发现关联知识
5. **综合回答** — 引用笔记内容回答用户问题，注明来源文件

### 笔记格式

每篇笔记遵循 `_template.md` 结构：
- `## 一句话总结` → 快速判断相关性（LLM 优先读这个）
- `## 标签` → 跨目录的主题关联，格式 `#主题/子主题`
- `## 来源` → 原始出处 URL 和日期
- `## 笔记` → 用户自己的话记录的要点
- `## 与我相关` → 和当前工作/兴趣的关联
- `## 待验证` → 需要进一步实践确认的点
- `## 相关笔记` → wiki-link `[[其他笔记]]`，构建知识图谱

### PDF 导入工作流

使用 `scripts/ingest_pdf.py` 将 PDF 文档按章节目录拆分为概念笔记。

**拆分原则**：**1 章 = 1 篇笔记**，严格遵循 PDF 自身的目录结构（TOC），不主观切分。这保证任何 PDF 都能复现相同的拆分结果。

**用法**：
```
python scripts/ingest_pdf.py <pdf_path> <vault_root> -c <category> [-s <subcategory>] [--slug <name>] [-t <tags>]
```

**示例**：
```
python scripts/ingest_pdf.py spec.pdf f:/kb -c pcie -s protocol --slug pcie-base-spec
python scripts/ingest_pdf.py databook.pdf f:/kb -c pcie -s databook --slug dwc-databook
```

**输出**：
- `vault/<cat>/<sub>/<slug>.md` — 索引笔记（含章节目录速查表）
- `vault/<cat>/<sub>/<slug>-ch{slug}.md` — 按章拆分的笔记骨架（含小节表格、跨文档桥接占位）
- `vault/attachments/<pdf>_toc.txt` — 原始目录文本

**导入后的链路建设**（Claude Code 执行）：
1. 对每一对相关的跨文档章节编写 `### 跨文档桥接` 内容，建立 `[[wiki-link]]`
2. 更新 MOC（`<category>/_index.md`）的章节映射表
3. 更新 `CLAUDE.md` 的目录结构（如果是新分类）

**笔记类型约定**：
- **索引型**：一个 PDF 对应一篇，含全章节目录速查表
- **章节型**：1 章 = 1 篇，含小节结构、核心概念、跨文档桥接
- **理解型**：用户手写，串联多个文档的某一主题（如 [[msi-msix]]）
