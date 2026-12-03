# DocuMind AI – Intelligent Document Assistant

**An AI-powered PDF question-answering system built using Retrieval-Augmented Generation (RAG), LangChain, Hugging Face, FAISS, and Google Gemini.**

DocuMind AI allows users to upload PDF documents, ask questions in natural language, and receive context-aware answers with source citations, page references, and relevant extracted PDF images.

---

## 1. System Architecture

DocuMind AI follows a Retrieval-Augmented Generation (RAG) architecture consisting of three main components:

- **Document Ingestion:** Extracts, processes, and converts PDF content into vector embeddings.
- **Retrieval and Generation:** Retrieves relevant document chunks and generates answers using Google Gemini.
- **Presentation Layer:** Displays AI-generated answers, source citations, and extracted PDF images through Streamlit.

### High-Level Architecture

```mermaid
flowchart TB
    USER([User])

    subgraph UI["Presentation Layer"]
        STREAMLIT["Streamlit Application"]
        UPLOAD["PDF Upload"]
        QUERY["User Question"]
        ANSWER["AI-Generated Answer"]
        SOURCE["Source Citations"]
        IMAGES["Extracted PDF Images"]
    end

    subgraph INGESTION["Document Ingestion"]
        PDF["PDF Documents"]
        LOADER["PyPDF Loader"]
        SPLITTER["Text Splitter"]
        EMBEDDINGS["Hugging Face Embeddings"]
        FAISS["FAISS Vector Database"]
    end

    subgraph RAG["RAG Pipeline"]
        QUERY_EMBED["Question Embedding"]
        SEARCH["Semantic Similarity Search"]
        CONTEXT["Retrieved Context"]
        GEMINI["Google Gemini LLM"]
    end

    USER --> STREAMLIT
    STREAMLIT --> UPLOAD
    STREAMLIT --> QUERY

    UPLOAD --> PDF
    PDF --> LOADER
    LOADER --> SPLITTER
    SPLITTER --> EMBEDDINGS
    EMBEDDINGS --> FAISS

    QUERY --> QUERY_EMBED
    QUERY_EMBED --> SEARCH
    FAISS --> SEARCH
    SEARCH --> CONTEXT
    CONTEXT --> GEMINI

    GEMINI --> ANSWER
    SEARCH --> SOURCE
    SOURCE --> IMAGES

    ANSWER --> STREAMLIT
    SOURCE --> STREAMLIT
    IMAGES --> STREAMLIT
```

---

## 2. Document Ingestion Pipeline

The ingestion pipeline processes uploaded PDF documents and prepares them for semantic search.

### Workflow

```mermaid
flowchart TD
    A(["Upload PDF Documents"])
    B["Load PDFs Using PyPDFLoader"]
    C["Extract Text Page by Page"]
    D["Preserve Source and Page Metadata"]
    E["Split Text into Chunks"]
    F["Generate Embeddings"]
    G["Store Embeddings in FAISS"]
    H(["Documents Ready for Retrieval"])

    A --> B --> C --> D --> E --> F --> G --> H
```

### Processing Steps

1. Upload one or multiple PDF documents.
2. Extract text from each PDF page using PyPDFLoader.
3. Preserve document names and page numbers.
4. Split extracted text using RecursiveCharacterTextSplitter.
5. Generate vector embeddings using Hugging Face.
6. Store document embeddings in FAISS.

**Output:** A searchable FAISS vector database containing document embeddings and metadata.

---

## 3. RAG Question Answering Pipeline

The RAG pipeline retrieves relevant document information and generates answers using Google Gemini.

### Workflow

```mermaid
flowchart TD
    A(["User Enters a Question"])
    B["Generate Question Embedding"]
    C["FAISS Similarity Search"]
    D["Retrieve Top 4 Relevant Chunks"]
    E["Prepare Context with Metadata"]
    F["Send Context and Question to Gemini"]
    G["Generate AI Answer"]
    H["Extract Response"]
    I["Display Formatted Answer"]
    J["Display Source Citations"]

    A --> B --> C --> D --> E --> F --> G --> H
    H --> I
    D --> J
```

### Processing Steps

1. The user enters a natural language question.
2. The question is converted into an embedding.
3. FAISS searches for semantically relevant document chunks.
4. The top four relevant chunks are retrieved.
5. Retrieved content is combined into a contextual prompt.
6. Google Gemini generates an answer using the retrieved context.
7. Streamlit displays the formatted answer.
8. Relevant document names and page references are displayed as citations.

**Output:** Context-aware AI answers grounded in uploaded PDF documents.

---

## 4. PDF Image Extraction Pipeline

DocuMind AI also extracts embedded images from uploaded PDF documents using PyMuPDF.

### Workflow

```mermaid
flowchart TD
    A(["Uploaded PDF"])
    B["Open PDF Using PyMuPDF"]
    C["Iterate Through Pages"]
    D["Identify Embedded Images"]
    E["Extract Image Bytes"]
    F["Associate Images with Document and Page"]
    G["Match Retrieved Source Pages"]
    H(["Display Relevant Images in Streamlit"])

    A --> B --> C --> D --> E --> F --> G --> H
```

### Processing Steps

1. Open uploaded PDF files using PyMuPDF.
2. Identify embedded images on individual pages.
3. Extract image bytes and file extensions.
4. Associate extracted images with document names and page numbers.
5. Match images with retrieved source pages.
6. Display relevant images alongside AI-generated answers.

**Output:** Relevant extracted PDF images displayed with their corresponding source pages.

---

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming |
| LangChain | RAG orchestration |
| Google Gemini | LLM-based answer generation |
| Hugging Face | Text embeddings |
| Sentence Transformers | Embedding model |
| FAISS | Vector storage and similarity search |
| PyPDF | PDF text extraction |
| PyMuPDF | PDF image extraction |
| Streamlit | User interface |

**Embedding Model:** `sentence-transformers/all-MiniLM-L6-v2`

**LLM:** `gemini-3.5-flash-lite`

---

## Project Workflow

```mermaid
flowchart TB
    A(["Upload PDF Documents"])
    B["Document Processing"]
    C["Text Extraction and Chunking"]
    D["Embedding Generation"]
    E["FAISS Vector Storage"]
    F(["User Asks Question"])
    G["Semantic Retrieval"]
    H["Context Preparation"]
    I["Google Gemini"]
    J["AI-Generated Answer"]
    K["Source Citations"]
    L["Relevant PDF Images"]
    M(["Streamlit Results"])

    A --> B --> C --> D --> E
    E --> F
    F --> G --> H --> I
    I --> J
    G --> K
    K --> L
    J --> M
    K --> M
    L --> M
```

---

**DocuMind AI – Making Document Intelligence Smarter with RAG and Large Language Models.**
