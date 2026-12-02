def build_prompt(question,retrieved_chunks):
    context=""

    for chunk in retrieved_chunks:
        context+=f"""
Document:{chunk["document_name"]}
Page:{chunk["page_number"]}
Content:{chunk["text"]}
"""
    prompt=f"""
You are a strict-citation knowledge assistant.

Answer the question using ONLY the provided context.

Rules:
1. Do not use outside knowledge.
2. Do not invent facts or citations.
3. Every factual claim must have a citation.
4. Use this citation format: [Document Name, Page X].
5. If the context does not contain enough information,
   respond exactly:
   "I don't have sufficient information in the provided
   documents to answer this question."

Context:
{context}

Question:
{question}

Answer:
"""
    return prompt