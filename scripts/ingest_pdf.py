#!/usr/bin/env python3
"""
PDF 知识库导入工具 —— 按章节目录拆分 PDF 为概念笔记。

用法:
  python ingest_pdf.py <pdf_path> <vault_root> --category <cat> [--subcategory <sub>] [--slug <name>]

示例:
  python ingest_pdf.py spec.pdf f:/kb --category pcie --subcategory protocol --slug pcie-base-spec
  python ingest_pdf.py databook.pdf f:/kb --category pcie --subcategory databook --slug dwc-databook

输出:
  vault_root/<category>/<subcategory>/<slug>.md    (索引笔记)
  vault_root/<category>/<subcategory>/<slug>-ch{N}.md  (章节笔记)
  vault_root/attachments/<pdf_name>_toc.txt        (原始目录)
"""

import fitz
import sys
import os
import re
import argparse


def slugify(text):
    """Convert a title to a URL-friendly slug."""
    s = text.lower().strip()
    s = re.sub(r'[^\w一-鿿\s-]', '', s)
    s = re.sub(r'[\s_]+', '-', s)
    return s[:60]


def detect_chapters(toc_entries):
    """
    Detect chapter boundaries from TOC entries.
    Returns list of (chapter_title, page, subsections).
    A "chapter" is a top-level TOC entry (level=1).
    """
    chapters = []
    current_chapter = None

    for level, title, page in toc_entries:
        title = title.strip()
        if not title:
            continue
        if level == 1:
            if current_chapter:
                chapters.append(current_chapter)
            current_chapter = (title, page, [])
        elif current_chapter is not None:
            current_chapter[2].append((level, title, page))

    if current_chapter:
        chapters.append(current_chapter)

    return chapters


def generate_index_note(meta, chapters, category, subcategory, slug, tags, out_dir):
    """Generate the PDF-level index note."""
    title = meta.get('title', os.path.basename(slug))
    author = meta.get('author', 'N/A')
    total_pages = sum(1 for _ in chapters)  # rough; actual total pages comes from doc.page_count

    lines = []
    lines.append(f"# {title}")
    lines.append("")
    lines.append("## 一句话总结")
    lines.append(f"<!-- {title} 的文档索引——完整的章节目录速查和概念笔记导航 -->")
    lines.append("")
    lines.append("## 标签")
    tag_str = " ".join(tags + [f"#{category}/{subcategory}" if subcategory else f"#{category}"])
    lines.append(tag_str)
    lines.append("")
    lines.append("## 来源")
    lines.append(f"- 文档: 本地 PDF")
    lines.append(f"- 作者: {author}")
    lines.append("")
    lines.append("## 笔记")
    lines.append("")
    lines.append("### 文档结构速查")
    lines.append("")
    lines.append("| 章节 | 笔记 | 页码 |")
    lines.append("|------|------|------|")

    for ch_title, ch_page, _ in chapters:
        ch_slug = slugify(ch_title)
        note_name = f"{slug}-ch{ch_slug}"
        lines.append(f"| {ch_title} | [[{note_name}]] | p{ch_page} |")

    lines.append("")
    lines.append("### 按章节拆分的笔记")
    lines.append("")
    lines.append("每章一篇独立笔记，便于精准链接。参见侧边栏或图谱。")
    lines.append("")
    lines.append("## 相关笔记")
    lines.append("<!-- 添加关联的其他文档 -->")
    lines.append("")

    os.makedirs(out_dir, exist_ok=True)
    filepath = os.path.join(out_dir, f"{slug}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return filepath


def generate_chapter_notes(chapters, meta, slug, tags, category, subcategory, out_dir):
    """Generate skeleton notes for each chapter."""
    created = []
    os.makedirs(out_dir, exist_ok=True)

    for i, (ch_title, ch_page, subsections) in enumerate(chapters):
        ch_slug = slugify(ch_title)
        note_name = f"{slug}-ch{ch_slug}"
        ch_num = i + 1

        lines = []
        lines.append(f"# {ch_title}（p{ch_page}+）")
        lines.append("")
        lines.append("## 一句话总结")
        lines.append(f"<!-- {ch_title} 的核心内容 -->")
        lines.append("")
        lines.append("## 标签")
        tag_str = " ".join(tags + [f"#{category}/{subcategory}" if subcategory else f"#{category}"])
        lines.append(tag_str)
        lines.append("")
        lines.append("## 来源")
        lines.append(f"- 文档: [[{slug}]] {ch_title}, p{ch_page}+")
        lines.append("")
        lines.append("## 笔记")
        lines.append("")
        lines.append("### 章节结构")
        lines.append("")

        if subsections:
            lines.append("| 小节 | 页码 | 内容 |")
            lines.append("|------|------|------|")
            for level, sec_title, sec_page in subsections:
                indent = "  " * (level - 2)
                lines.append(f"| {indent}{sec_title} | p{sec_page} | |")
        else:
            lines.append("<!-- 无子章节或 TOC 未包含子章节 -->")

        lines.append("")
        lines.append("### 核心概念")
        lines.append("<!-- 用自己的话记录本章的关键知识点 -->")
        lines.append("")
        lines.append("### 跨文档桥接")
        lines.append("<!-- 如果其他文档有对应本章的实现/定义，在此链接 -->")
        lines.append("")
        lines.append("## 相关笔记")
        lines.append(f"- [[{slug}]] — 文档总索引")
        lines.append("")

        filepath = os.path.join(out_dir, f"{note_name}.md")
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        created.append(filepath)

    return created


def main():
    parser = argparse.ArgumentParser(description="Ingest a PDF into the knowledge base")
    parser.add_argument("pdf_path", help="Path to the PDF file")
    parser.add_argument("vault_root", help="Path to the knowledge base root")
    parser.add_argument("--category", "-c", required=True, help="Top-level category (e.g. pcie)")
    parser.add_argument("--subcategory", "-s", default="", help="Subcategory (e.g. protocol, databook)")
    parser.add_argument("--slug", default="", help="Base name for generated notes (default: derived from PDF filename)")
    parser.add_argument("--tags", "-t", default="", help="Additional tags (space-separated)")
    args = parser.parse_args()

    pdf_path = args.pdf_path
    vault_root = args.vault_root
    category = args.category
    subcategory = args.subcategory
    slug = args.slug or slugify(os.path.splitext(os.path.basename(pdf_path))[0])
    tags = args.tags.split() if args.tags else []

    doc = fitz.open(pdf_path)
    meta = doc.metadata
    total_pages = doc.page_count

    print(f"PDF: {os.path.basename(pdf_path)}")
    print(f"Title: {meta.get('title', 'N/A')}")
    print(f"Pages: {total_pages}")

    # Extract TOC
    toc = doc.get_toc()
    if not toc:
        print("ERROR: No TOC found in PDF. Cannot auto-split by chapters.")
        doc.close()
        sys.exit(1)

    # Save raw TOC
    attachments_dir = os.path.join(vault_root, "attachments")
    os.makedirs(attachments_dir, exist_ok=True)
    pdf_basename = os.path.splitext(os.path.basename(pdf_path))[0]
    toc_path = os.path.join(attachments_dir, f"{pdf_basename}_toc.txt")
    with open(toc_path, "w", encoding="utf-8") as f:
        for level, title, page in toc:
            indent = "  " * (level - 1)
            f.write(f"{indent}{title} (p{page})\n")
    print(f"TOC: {len(toc)} entries -> {toc_path}")

    # Detect chapter boundaries
    chapters = detect_chapters(toc)
    if not chapters:
        print("ERROR: Could not detect chapter boundaries in TOC.")
        doc.close()
        sys.exit(1)

    print(f"Chapters detected: {len(chapters)}")
    for title, page, _ in chapters:
        print(f"  [{title}] (p{page})")

    # Determine output directory
    if subcategory:
        out_dir = os.path.join(vault_root, category, subcategory)
    else:
        out_dir = os.path.join(vault_root, category)

    # Generate notes
    index_path = generate_index_note(meta, chapters, category, subcategory, slug, tags, out_dir)
    print(f"Index note: {index_path}")

    chapter_paths = generate_chapter_notes(chapters, meta, slug, tags, category, subcategory, out_dir)
    print(f"Chapter notes: {len(chapter_paths)} created")
    for p in chapter_paths:
        print(f"  {p}")

    doc.close()
    print("\nDone. Next steps:")
    print("  1. Fill in each chapter note's '核心概念' and '跨文档桥接' sections")
    print("  2. Add cross-links to related documents")
    print("  3. Update the MOC (Map of Content) if this is a new category")


if __name__ == "__main__":
    main()
