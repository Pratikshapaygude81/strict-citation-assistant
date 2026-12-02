import chromadb
from sentence_transformers import SentenceTransformer

model=SentenceTransformer("all-MiniLM-L6-v2")
client=chromadb.PersistentClient(path="chroma_db")

collection=client.get_collection(name="pdf_knowledge")

question="what is the purpose of nist risk management framework"

question_embedding=model.encode(question).tolist()

results=collection.query(
    query_embeddings=[question_embedding],
    n_results=3
)
for i in range(len(results["documents"][0])):
    print("\nResult:", i + 1)
    print("Document:", results["metadatas"][0][i]["document_name"])
    print("Page:", results["metadatas"][0][i]["page_number"])
    print("Text:", results["documents"][0][i])
    print("Distance:", results["distances"][0][i])
