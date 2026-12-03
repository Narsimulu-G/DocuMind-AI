# 📚 DocuMind AI – Intelligent Document Assistant

<p align="center">
  <strong>Ask Questions About Your PDFs and Get AI-Powered Answers with Source Citations.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-blue?logo=python" alt="Python"/>
  <img src="https://img.shields.io/badge/Streamlit-Framework-red?logo=streamlit" alt="Streamlit"/>
  <img src="https://img.shields.io/badge/LangChain-RAG-green" alt="LangChain"/>
  <img src="https://img.shields.io/badge/Google_Gemini-AI-purple?logo=google" alt="Google Gemini"/>
  <img src="https://img.shields.io/badge/FAISS-Vector_Database-blue" alt="FAISS"/>
  <img src="https://img.shields.io/badge/Hugging_Face-Embeddings-yellow?logo=huggingface" alt="Hugging Face"/>
</p>

## 1. Project Introduction

DocuMind AI is an intelligent PDF document assistant built using Retrieval-Augmented Generation (RAG). Users can upload PDF files, ask questions in natural language, and receive context-aware answers with document names, page references, and relevant extracted images.

## 2. Business Problem

Finding specific information in lengthy PDF documents is time-consuming. Manually reading documents to locate important details makes research and information retrieval difficult.

DocuMind AI simplifies this process through semantic search and AI-powered question answering.

## 3. Project Objectives

- Upload and process multiple PDF documents.
- Extract and split document text into chunks.
- Generate embeddings for semantic search.
- Retrieve relevant information using FAISS.
- Generate document-based answers using Google Gemini.
- Display source citations and relevant PDF images.

## 4. Technology Stack

- **Language:** Python
- **Frontend:** Streamlit
- **AI Model:** Google Gemini
- **RAG Framework:** LangChain
- **Embeddings:** Hugging Face Sentence Transformers
- **Embedding Model:** `all-MiniLM-L6-v2`
- **Vector Database:** FAISS
- **PDF Processing:** PyPDF, PyMuPDF
- **Environment Management:** Python-dotenv
- **Testing:** Pytest

## 5. Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[Streamlit Interface]
    B --> C[Upload PDF Documents]
    C --> D[PyPDF Document Loader]
    D --> E[Text Extraction]
    E --> F[Text Chunking]
    F --> G[Hugging Face Embeddings]
    G --> H[FAISS Vector Store]

    B --> I[User Question]
    I --> J[Semantic Similarity Search]
    H --> J
    J --> K[Retrieve Relevant Chunks]
    K --> L[Context Preparation]
    L --> M[Google Gemini]
    M --> N[AI-Generated Answer]
    K --> O[Source Citations]
    N --> P[Streamlit Results]
    O --> P
    Q[PyMuPDF Image Extraction] --> P
```

## 6. Dataset and Source

- **Input:** User-uploaded PDF documents.
- **Supported Format:** PDF.
- **Processing:** Text extraction, chunking, and embedding generation.
- **Source:** Documents supplied by the user.

## 7. Installation Instructions

```bash
git clone https://github.com/Narsimulu-G/DocuMind-AI.git
cd DocuMind-AI

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Run the application:

```bash
streamlit run app.py
```

## 8. Implementation Details

- Multiple PDF upload through Streamlit.
- PDF text extraction using PyPDFLoader.
- Text splitting using RecursiveCharacterTextSplitter.
- Embedding generation using Hugging Face.
- Vector storage and similarity search using FAISS.
- Retrieval of the top four relevant document chunks.
- Context-based answer generation using Google Gemini.
- Source document and page references.
- PDF image extraction using PyMuPDF.
- Session-based document and chat management.

## 9. Evaluation Metrics

The project can be evaluated using:

- PDF text extraction correctness.
- Document chunking and metadata preservation.
- Retrieval relevance.
- Answer relevance to retrieved context.
- Source citation correctness.
- Application functionality and response reliability.

Run tests:

```bash
pytest -v
```

## 10. Screenshots and Demo

Add application screenshots to a `screenshots/` folder.

```markdown
![DocuMind Dashboard](screenshots/dashboard.png)
![Document Q&A](screenshots/document-qa.png)
```

- **GitHub:** [DocuMind AI Repository](https://github.com/Narsimulu-G/DocuMind-AI)
- **Live Demo:** Coming Soon

## 11. Limitations and Future Improvements

**Current Limitations**

- Supports PDF documents only.
- Requires a Google Gemini API key.
- Uses an in-session FAISS vector store.
- Answer quality depends on document content and retrieval relevance.

**Future Improvements**

- Support DOCX and TXT documents.
- Persistent vector database storage.
- Conversation history and document management.
- Advanced retrieval techniques such as MMR.
- Document summarization and comparison.
- Improved evaluation using retrieval and answer-quality metrics.

---

## Author

**Gathpa Narsimulu**

Data Analyst | Python Developer | AI/ML Enthusiast

- GitHub: https://github.com/Narsimulu-G
- LinkedIn: https://linkedin.com/in/g-narsimulu

<p align="center">
  <strong>DocuMind AI – Turn Your Documents into Knowledge.</strong>
</p>
