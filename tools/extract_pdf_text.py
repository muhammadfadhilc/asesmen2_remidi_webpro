import sys
from pathlib import Path

from pypdf import PdfReader


sys.stdout.reconfigure(encoding="utf-8")
pdf_path = Path(sys.argv[1])
reader = PdfReader(str(pdf_path))

print(f"pages {len(reader.pages)}")
for index, page in enumerate(reader.pages, 1):
    text = page.extract_text() or ""
    print(f"--- PAGE {index} ---")
    print(text)
