import json
from sentence_transformers import SentenceTransformer

model=SentenceTransformer('all-MiniLM-L6-v2')

with open('chunks.json','r',encoding='utf-8')as file:
    chunks=json.load(file)

texts=[chunk["text"]for chunk in chunks]
embeddings=model.encode(
    texts,
    batch_size=32,
    show_progress_bar=True)

print("total_embedding:",len(embeddings))
print("embedding_dimensions:",embeddings.shape)

for chunk,embedding in zip(chunks,embeddings):
    chunk["embedding"]=embedding.tolist()

with open("embeded_chunks.json","w",encoding="utf-8") as file :
    json.dump(chunks,file,ensure_ascii=False)

print("embedded chunks saved successfully")

