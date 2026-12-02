# Strict-Citation Knowledge Assistant

## 1. Overview

The **Strict-Citation Knowledge Assistant** is a Retrieval-Augmented Generation (RAG) application that answers questions based on information available in a collection of PDF documents.

It uses semantic search to retrieve relevant document content and a Large Language Model (LLM) to generate answers using the retrieved information.

The application aims to provide:
- Document-grounded answers.
- Citations containing document names and page numbers.
- Answers based only on the provided PDF documents.
- Refusal responses when sufficient supporting information is unavailable.

## 2. Objectives

- Extract text from multiple PDF documents.
- Divide extracted text into smaller overlapping chunks.
- Generate numerical embeddings for document chunks.
- Store embeddings in a vector database.
- Retrieve relevant content based on user questions.
- Generate answers using the Groq API.
- Display answers through a Streamlit interface.
- Evaluate the RAG pipeline using predefined questions.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Core programming language |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector storage and retrieval |
| Groq API | LLM-based answer generation |
| Streamlit | Web application interface |
| python-dotenv | Environment variable management |

## 4. Source Documents

The knowledge base contains five PDF documents:

1. `RBI-HandbookofRegulations.pdf`
2. `nist.ai.100-1.pdf`
3. `GitLab-Code-of-Business-Conduct-Ethics.pdf`
4. `Consolidated and Standalone.pdf`
5. `2611.32391v1.pdf`

The documents cover regulatory guidelines, AI risk management, business ethics, financial information, and research content.

## 5. RAG Architecture

The application follows a basic Retrieval-Augmented Generation workflow.

### A. Document Processing Pipeline

**Step 1: PDF Text Extraction**

- PyMuPDF opens the PDF documents.
- Text is extracted page by page.
- Document names and page numbers are retained.
- Extracted content is saved in `extracted_pages.json`.

**Step 2: Text Chunking**

- Extracted text is divided into smaller chunks.
- Overlapping content is maintained to preserve context between chunks.

Current configuration:

| Parameter | Value |
|---|---:|
| Chunk size | 1000 characters |
| Chunk overlap | 200 characters |
| Total chunks | 606 |

The generated chunks are stored in `chunks.json`.

**Step 3: Embedding Generation**

- The `all-MiniLM-L6-v2` model converts each text chunk into a numerical vector.
- Each embedding contains 384 dimensions.
- Generated embeddings are saved in `embedded_chunks.json`.

**Step 4: Vector Database Storage**

- ChromaDB stores the generated embeddings.
- Original chunk text and metadata are stored along with the embeddings.
- A persistent collection named `pdf_knowledge` is used.

### B. Question Answering Pipeline

**Step 5: User Question**

The user enters a question through the Streamlit interface.

**Step 6: Question Embedding**

The same Sentence Transformers model converts the question into an embedding.

**Step 7: Semantic Retrieval**

ChromaDB performs similarity search and retrieves relevant document chunks.

**Step 8: Prompt Construction**

The prompt builder combines the retrieved content with instructions for the LLM.

The instructions require the model to:
- Use only the supplied document context.
- Avoid external knowledge.
- Include citations for factual claims.
- Refuse questions that cannot be answered using the retrieved content.

**Step 9: Answer Generation**

The Groq API generates an answer based on the constructed prompt.

The required refusal message is:

> I don't have sufficient information in the provided documents to answer this question.

**Step 10: Display Answer**

Streamlit displays the generated answer to the user.

## 6. Project Structure

```text
strict-citation-assistant/
│
├── __pycache__/
├── .venv/
├── chroma_db/
├── data/
│   └── document/
│       ├── RBI-HandbookofRegulations.pdf
│       ├── nist.ai.100-1.pdf
│       ├── GitLab-Code-of-Business-Conduct-Ethics.pdf
│       ├── Consolidated and Standalone.pdf
│       └── 2611.32391v1.pdf
│
├── .env
├── .gitignore
├── requirements.txt
│
├── pdf_reader.py
├── chunker.py
├── embedder.py
├── vector_store.py
├── retriever.py
├── prompt_builder.py
├── answer_generator.py
├── app.py
├── eval.py
│
├── extracted_pages.json
├── chunks.json
├── embedded_chunks.json
├── evaluation_results.json
│
└── research_page_3.png
```

### Main Python Files

| File | Responsibility |
|---|---|
| `pdf_reader.py` | Extracts text from PDF documents |
| `chunker.py` | Divides extracted text into overlapping chunks |
| `embedder.py` | Generates vector embeddings |
| `vector_store.py` | Stores embeddings and metadata in ChromaDB |
| `retriever.py` | Retrieves relevant document chunks |
| `prompt_builder.py` | Constructs the context-based prompt |
| `answer_generator.py` | Generates answers using the Groq API |
| `app.py` | Runs the Streamlit application |
| `eval.py` | Executes predefined evaluation questions |

## 7. Installation and Configuration

### Prerequisites

- Python 3.13
- pip
- Groq API key

### Step 1: Clone the Repository

```bash
git clone <repository-url>
cd strict-citation-assistant
```

### Step 2: Create a Virtual Environment

```bash
py -3.13 -m venv .venv
```

Activate the environment in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. Never commit the `.env` file to a public repository.

## 8. Running the Project

### Step 1: Prepare the Knowledge Base

Run the scripts in the following order:

```bash
python pdf_reader.py
python chunker.py
python embedder.py
python vector_store.py
```

This generates the extracted text, chunks, embeddings, and ChromaDB collection.

These steps are required when creating or rebuilding the knowledge base.

### Step 2: Start the Streamlit Application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal.

Enter a question in the input field and click Submit to receive an answer.

## 9. Evaluation

The project includes an automated evaluation script, `eval.py`.

Run the evaluation using:

```bash
python eval.py
```

The script executes predefined questions against the RAG pipeline.

The evaluation results include:

- Test case and question.
- Retrieved document sources.
- Generated answer.
- Execution latency.

The results are saved in:

`evaluation_results.json`

The test set includes:
- Single-document questions.
- Multi-document questions.
- Unanswerable questions.

**Current evaluation status:**

The latest recorded execution completed all 13 configured test cases. However, some generated answers were blank, and retrieval did not consistently include all required documents for multi-document questions.

The evaluation is still being reviewed and improved.

## 10. Current Limitations

- The current extraction pipeline primarily handles text-based PDF content.
- Four RBI PDF pages did not contain extractable text during the extraction run.
- Complex PDF layouts, tables, mathematical formulas, charts, and diagrams may not be preserved accurately.
- Visual content is not yet integrated into the retrieval pipeline.
- Multi-document retrieval needs improvement.
- Some LLM responses have returned blank content during batch evaluation.
- Automated evaluation currently records results but does not fully assess answer correctness and citation accuracy.

## 11. Future Improvements

- Implement OCR for scanned PDF pages.
- Improve extraction and retrieval of tables and numerical information.
- Support charts, diagrams, and other visual PDF content.
- Improve retrieval for multi-document questions.
- Add API error handling and retry mechanisms.
- Add automated answer and citation quality checks.
- Deploy the application for online access.

## 12. Security Considerations

- Store API credentials in environment variables.
- Exclude `.env` and virtual environment directories from version control.
- Do not expose API keys in source code.
- Configure deployment secrets securely.

## 13. Conclusion

The Strict-Citation Knowledge Assistant implements a basic RAG pipeline that combines PDF text extraction, chunking, embedding generation, vector storage, semantic retrieval, and LLM-based answer generation.

The application focuses on generating answers grounded in the supplied documents and providing page-level citations, with a refusal mechanism for unsupported questions.

Further improvements will focus on retrieval quality, visual PDF content processing, evaluation reliability, and deployment.