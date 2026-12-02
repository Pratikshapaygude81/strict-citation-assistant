import pymupdf 
import json
from pathlib import Path
folder=Path("data/document")

pdf_files=list(folder.glob("*.pdf"))

print(pdf_files)
print(len(pdf_files))
pages =[]
for pdf_path in pdf_files:
    doc=pymupdf.open(pdf_path)
    print(f"\nProcessing: {pdf_path.name}")

    for page in doc:
        pages.append({
                "document_name":pdf_path.name,
                "page_number": page.number+1,
                "text":page.get_text()
            })
    doc.close()

text_pages=0
empty_pages=0
for page_data in pages:
    if page_data["text"].strip():
        text_pages+=1
    else:
        empty_pages+=1
print("\nTotal pages stored:", len(pages))
print("pages_with_text:",text_pages)
print("pages_without_extractable_text:",empty_pages)

with open("extracted_pages.json", "w", encoding="utf-8") as file:
    json.dump(pages, file, ensure_ascii=False, indent=4)

print("Extracted pages saved successfully!")