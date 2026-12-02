
import json
import time

import chromadb
from sentence_transformers import SentenceTransformer

from answer_generator import generate_answer


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection(name="pdf_knowledge")


# Evaluation questions
test_questions = [
    {
        "id": "TC01",
        "question": "What is the purpose of the NIST AI Risk Management Framework?",
        "type": "single-document"
    },
    {
        "id": "TC02",
        "question": "What are the four core functions of the AI RMF?",
        "type": "single-document"
    },
    {
        "id": "TC03",
        "question": "What are the characteristics of trustworthy AI systems?",
        "type": "single-document"
    },
    {
        "id": "TC04",
        "question": "What does GitLab's Code of Business Conduct and Ethics say about conflicts of interest?",
        "type": "single-document"
    },
    {
        "id": "TC05",
        "question": "What guidance does GitLab provide about protecting confidential information?",
        "type": "single-document"
    },
    {
        "id": "TC06",
        "question": "What are the key regulatory requirements discussed in the RBI handbook?",
        "type": "single-document"
    },
    {
        "id": "TC07",
        "question": "What financial information is presented in the consolidated and standalone results?",
        "type": "single-document"
    },
    {
        "id": "TC08",
        "question": "What methodology does the research paper use to conduct its study?",
        "type": "single-document"
    },
    {
        "id": "TC09",
        "question": "How does the NIST AI Risk Management Framework address AI risks, and how does GitLab's ethics guidance address responsible workplace conduct?",
        "type": "multi-document"
    },
    {
        "id": "TC10",
        "question": "Compare the main focus of the NIST AI Risk Management Framework with the research paper's main contribution.",
        "type": "multi-document"
    },
    {
        "id": "TC11",
        "question": "Who is the current President of India?",
        "type": "unanswerable"
    },
    {
        "id": "TC12",
        "question": "What will the weather be in Pune tomorrow?",
        "type": "unanswerable"
    },
    {
        "id": "TC13",
        "question": "What is the latest price of Bitcoin?",
        "type": "unanswerable"
    }
]


evaluation_results = []

for test in test_questions:

    question = test["question"]

    print(f"\nRunning {test['id']}: {question}")

    start_time = time.perf_counter()

    # Retrieve relevant chunks
    question_embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=5
    )

    retrieved_sources = []

    for metadata in results["metadatas"][0]:
        source = {
            "document_name": metadata["document_name"],
            "page_number": metadata["page_number"]
        }

        if source not in retrieved_sources:
            retrieved_sources.append(source)

    # Generate answer
    answer = generate_answer(question)

    end_time = time.perf_counter()

    latency = round(end_time - start_time, 2)

    result = {
        "test_id": test["id"],
        "question": question,
        "type": test["type"],
        "retrieved_sources": retrieved_sources,
        "generated_answer": answer,
        "latency_seconds": latency
    }

    evaluation_results.append(result)

    print("Retrieved sources:", retrieved_sources)
    print("Generated answer:", answer)
    print("Latency:", latency, "seconds")


# Save evaluation results
with open("evaluation_results.json", "w", encoding="utf-8") as file:
    json.dump(evaluation_results, file, indent=4, ensure_ascii=False)

print("\nEvaluation completed!")
print("Results saved to evaluation_results.json")
