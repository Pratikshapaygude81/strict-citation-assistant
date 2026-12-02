import os
import chromadb
from groq import Groq
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from prompt_builder import build_prompt
load_dotenv()

client=Groq(api_key=os.getenv("GROQ_API_KEY"))
embedding_model=SentenceTransformer("all-MiniLM-L6-v2")

db_client=chromadb.PersistentClient(path="chroma_db")
collection=db_client.get_collection(name="pdf_knowledge")

def generate_answer(question):
    question_embedding=embedding_model.encode(question).tolist()

    results=collection.query(
        query_embeddings=[question_embedding],
        n_results=10
        
    )
        
    retrieved_chunks=[]

    for i in range(len(results["documents"][0])):
        retrieved_chunks.append({
            "text":results["documents"][0][i],
            "document_name":results["metadatas"][0][i]["document_name"],
            "page_number":results["metadatas"][0][i]["page_number"]
        })

    prompt=build_prompt(question,retrieved_chunks)

    response=client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],
        temperature=0.1,
        max_completion_tokens=1024
    )
    return response.choices[0].message.content

if __name__=="__main__":
    question=input("enter your question:")
    answer=generate_answer(question)

    print("\nAnswer:")
    print(answer)

