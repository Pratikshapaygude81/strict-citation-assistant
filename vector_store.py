import json
import chromadb

client=chromadb.PersistentClient(path="chroma_db")
collection=client.get_or_create_collection(name="pdf_knowledge")

with open("embeded_chunks.json","r",encoding="utf-8")as file:
    chunks=json.load(file)

ids=[f"chunks{i}"for i in range(len(chunks))]
documents=[chunk["text"]for chunk in chunks]
embeddings=[chunk["embedding"]for chunk in chunks]

metadatas=[
    {
    "document_name":chunk["document_name"],
    "page_number":chunk["page_number"],
    "chunk_number":chunk["chunk_number"]
    }
    for chunk in chunks 
]

collection.add(
    ids=ids,
    embeddings=embeddings,
    documents=documents,
    metadatas=metadatas
)

print("total record stored:",collection.count())