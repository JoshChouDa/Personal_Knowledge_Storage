import fitz
import json
import sys
import os

pdf_path = sys.argv[1]
out_dir = sys.argv[2]

doc = fitz.open(pdf_path)
os.makedirs(out_dir, exist_ok=True)

# Extract metadata
meta = doc.metadata
print(f"Total pages: {doc.page_count}")
print(f"Title: {meta.get('title', 'N/A')}")
print(f"Author: {meta.get('author', 'N/A')}")

# Extract TOC (table of contents) for structure
toc = doc.get_toc()
if toc:
    with open(os.path.join(out_dir, "_toc.txt"), "w", encoding="utf-8") as f:
        for level, title, page in toc:
            indent = "  " * (level - 1)
            f.write(f"{indent}{title} (p{page})\n")
    print(f"TOC extracted: {len(toc)} entries")

# Extract full text
all_text = []
for i in range(doc.page_count):
    text = doc[i].get_text()
    all_text.append(f"=== PAGE {i+1} ===\n{text}")

full_path = os.path.join(out_dir, "_full_text.txt")
with open(full_path, "w", encoding="utf-8") as f:
    f.write(f"Total pages: {doc.page_count}\n\n")
    f.write("\n".join(all_text))

print(f"Full text: {full_path} ({os.path.getsize(full_path)} bytes)")

# Extract first 20 pages separately for quick preview
preview_path = os.path.join(out_dir, "_preview.txt")
with open(preview_path, "w", encoding="utf-8") as f:
    f.write(f"Total pages: {doc.page_count}\n\n")
    for i in range(min(20, doc.page_count)):
        text = doc[i].get_text()
        f.write(f"\n=== PAGE {i+1} ===\n{text}\n")

print(f"Preview (20 pages): {preview_path}")
doc.close()
print("Done.")
