import fitz
import sys
import os

pdf_path = sys.argv[1]
out_dir = sys.argv[2]

# Use PDF filename (without extension) as prefix to avoid overwrites
pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]

doc = fitz.open(pdf_path)
os.makedirs(out_dir, exist_ok=True)

# Extract metadata
meta = doc.metadata
print(f"Total pages: {doc.page_count}")
print(f"Title: {meta.get('title', 'N/A')}")
print(f"Author: {meta.get('author', 'N/A')}")

# TOC
toc = doc.get_toc()
toc_path = os.path.join(out_dir, f"{pdf_name}_toc.txt")
if toc:
    with open(toc_path, "w", encoding="utf-8") as f:
        for level, title, page in toc:
            indent = "  " * (level - 1)
            f.write(f"{indent}{title} (p{page})\n")
    print(f"TOC: {len(toc)} entries -> {toc_path}")

# Preview (first 30 pages)
preview_path = os.path.join(out_dir, f"{pdf_name}_preview.txt")
with open(preview_path, "w", encoding="utf-8") as f:
    f.write(f"Title: {meta.get('title', 'N/A')}\n")
    f.write(f"Total pages: {doc.page_count}\n\n")
    for i in range(min(30, doc.page_count)):
        text = doc[i].get_text()
        f.write(f"\n=== PAGE {i+1} ===\n{text}\n")
print(f"Preview: {preview_path}")

doc.close()
print("Done.")
