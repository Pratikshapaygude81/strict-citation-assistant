import json

with open("extracted_pages.json","r",encoding="utf-8") as file:
    pages=json.load(file)
chunks=[]

chunk_size=1000
overlap=200

for page_data in pages:
    text=page_data["text"]
    if not text.strip():
        continue
    start=0
    chunk_number=1

    while start < len(text):
        end=start+chunk_size

        chunk_text=text[start:end]

        chunks.append({
            "document_name": page_data["document_name"],
            "page_number": page_data["page_number"],
            "chunk_number": chunk_number,
            "text": chunk_text
        })

        start+=chunk_size-overlap
        chunk_number+=1

with open("chunks.json","w",encoding="utf-8")as file:
    json.dump(chunks,file,ensure_ascii=False,indent=4)

print("total chunks created :",len(chunks))
print("first chunks:",chunks[0])
print("chunks saved successfully")
