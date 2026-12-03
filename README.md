# 📚 DocuMind AI – Intelligent Document Assistant

\<p align="center">
&#x20; \<strong>AI-Powered Document Intelligence Using Retrieval-Augmented Generation (RAG)\</strong>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.12-blue?logo=python](https://img.shields.io/badge/Python-3.12-blue?logo=python)" alt="Python"/>
&#x20; \<img src="[https://img.shields.io/badge/LangChain-RAG-green](https://img.shields.io/badge/LangChain-RAG-green)" alt="LangChain"/>
&#x20; \<img src="[https://img.shields.io/badge/LLM-Google%20Gemini-orange](https://img.shields.io/badge/LLM-Google%20Gemini-orange)" alt="Google Gemini"/>
&#x20; \<img src="[https://img.shields.io/badge/Vector%20Database-FAISS-purple](https://img.shields.io/badge/Vector%20Database-FAISS-purple)" alt="FAISS"/>
&#x20; \<img src="[https://img.shields.io/badge/UI-Streamlit-red?logo=streamlit](https://img.shields.io/badge/UI-Streamlit-red?logo=streamlit)" alt="Streamlit"/>
&#x20; \<img src="[https://img.shields.io/badge/Embeddings-Hugging%20Face-yellow](https://img.shields.io/badge/Embeddings-Hugging%20Face-yellow)" alt="Hugging Face"/>
\</p>

---

## 🚀 Overview

**DocuMind AI** is an intelligent document assistant that enables users to upload PDF documents and interact with their content through natural language questions.

Built using **Python, LangChain, Retrieval-Augmented Generation (RAG), Hugging Face Embeddings, FAISS, and Google Gemini**, the application retrieves relevant information from uploaded documents and generates context-aware answers with source citations.

Instead of manually searching through hundreds of pages, users can simply ask questions and receive structured answers, document references, page numbers, and relevant extracted PDF images.

### 🎯 Problem Statement

Organizations handle large volumes of documents, including:

- Company policies and business reports.
- Annual reports and financial statements.
- Research papers and technical documentation.
- Contracts and legal documents.
- Training materials and organizational guidelines.

Manually searching through these documents is time-consuming and inefficient.

**DocuMind AI addresses this challenge** by combining semantic search, vector embeddings, and Large Language Models to make document information accessible through conversational AI.

### 💡 Example Use Cases

Users can ask questions such as:

- What is this document about?
- Summarize the important points.
- What are the advantages of Large Language Models?
- What are the eligibility criteria?
- Which page mentions the termination policy?
- Explain this technical concept in simple language.

The application retrieves relevant document content and generates answers grounded in the uploaded PDFs.

---

## ✨ Key Features

| Feature                         | Description                                                 |
| ------------------------------- | ----------------------------------------------------------- |
| 📄 Multiple PDF Upload          | Upload multiple PDF documents simultaneously                |
| 📝 Text Extraction              | Extract text from PDF pages using PyPDF                     |
| ✂️ Intelligent Chunking         | Split large documents into manageable text chunks           |
| 🧠 Semantic Embeddings          | Convert text into numerical vector representations          |
| 🔎 Similarity Search            | Retrieve relevant information using FAISS                   |
| 🤖 AI-Powered Answers           | Generate contextual answers using Google Gemini             |
| 📚 Source Citations             | Display source document names and page references           |
| 🖼️ PDF Image Extraction        | Extract and display embedded images from relevant PDF pages |
| 💬 Natural Language Interaction | Ask questions using conversational language                 |
| 📋 Structured Responses         | Display readable answers using formatted Markdown           |
| 🎨 Interactive Interface        | User-friendly Streamlit application                         |

---

## 🏗️ System Architecture

DocuMind AI follows a **Retrieval-Augmented Generation (RAG)** architecture.

The system consists of two primary workflows:

1. **Document Ingestion Pipeline:** Processes uploaded PDFs, extracts text, generates embeddings, and stores vectors in FAISS.
2. **Question Answering Pipeline:** Retrieves relevant document chunks and generates context-aware answers using Google Gemini.

### High-Level Architecture

```mermaid
flowchart TB
    USER([User])

    subgraph PRESENTATION["Presentation Layer"]
        UI["Streamlit Application"]
        UPLOAD["PDF Upload"]
        QUESTION["Natural Language Query"]
        RESPONSE["Formatted AI Response"]
        CITATIONS["Source Citations"]
        PDF_IMAGES["Relevant PDF Images"]
    end

    subgraph INGESTION["Document Ingestion Pipeline"]
        PDF["PDF Documents"]
        LOADER["PyPDF Document Loader"]
        SPLITTER["Recursive Character Text Splitter"]
        EMBEDDING["Hugging Face Embeddings"]
        VECTOR["FAISS Vector Database"]
    end

    subgraph RAG["Retrieval and Generation Pipeline"]
        QUERY["Question Embedding"]
        SEARCH["Semantic Similarity Search"]
        CONTEXT["Retrieved Document Context"]
        LLM["Google Gemini LLM"]
    end

    USER --> UI
    UI --> UPLOAD
    UI --> QUESTION

    UPLOAD --> PDF
    PDF --> LOADER
    LOADER --> SPLITTER
    SPLITTER --> EMBEDDING
    EMBEDDING --> VECTOR

    QUESTION --> QUERY
    QUERY --> SEARCH
    VECTOR --> SEARCH
    SEARCH --> CONTEXT
    CONTEXT --> LLM

    LLM --> RESPONSE
    SEARCH --> CITATIONS
    CITATIONS --> PDF_IMAGES

    RESPONSE --> UI
    CITATIONS --> UI
    PDF_IMAGES --> UI
```

### Architecture Components

| Component                         | Responsibility                                              |
| --------------------------------- | ----------------------------------------------------------- |
| Streamlit                         | User interface and application interaction                  |
| PyPDFLoader                       | Extracts PDF text and page metadata                         |
| Recursive Character Text Splitter | Divides documents into smaller chunks                       |
| Hugging Face                      | Generates text embeddings                                   |
| FAISS                             | Stores and retrieves vector representations                 |
| LangChain                         | Connects document processing, retrieval, and LLM components |
| Google Gemini                     | Generates context-aware responses                           |
| PyMuPDF                           | Extracts embedded images from PDF pages                     |
| Python                            | Application logic and pipeline integration                  |

---

## 🔄 RAG Pipeline – How It Works

Retrieval-Augmented Generation combines information retrieval with Large Language Models to generate answers using external knowledge sources.

DocuMind AI implements the following workflow.

### 1. Document Ingestion Pipeline

```mermaid
flowchart TD
    A([Upload PDF Documents])
    B["Load PDF Files"]
    C["Extract Text Page by Page"]
    D["Split Text into Chunks"]
    E["Generate Vector Embeddings"]
    F["Store Embeddings in FAISS"]
    G([Documents Ready for Retrieval])

    A --> B --> C --> D --> E --> F --> G
```

**Process explanation:**

1. Users upload one or multiple PDF documents.
2. PyPDFLoader reads the uploaded PDF files.
3. Text is extracted page by page.
4. Document metadata, including source filename and page number, is preserved.
5. RecursiveCharacterTextSplitter divides the extracted content into smaller chunks.
6. Hugging Face generates numerical embeddings for each chunk.
7. FAISS stores the embeddings for efficient semantic search.

### 2. Question Answering Pipeline

```mermaid
flowchart TD
    A([User Enters a Question])
    B["Generate Question Embedding"]
    C["Search FAISS Vector Database"]
    D["Retrieve Top 4 Relevant Chunks"]
    E["Prepare Context with Source Metadata"]
    F["Send Context and Question to Gemini"]
    G["Generate Context-Aware Answer"]
    H["Extract Response Text"]
    I["Display Formatted Answer"]
    J["Display Source Citations"]

    A --> B --> C --> D --> E --> F --> G --> H
    H --> I
    D --> J
```

**Process explanation:**

1. The user enters a natural language question.
2. The question is converted into a vector embedding.
3. FAISS performs semantic similarity search.
4. The system retrieves the four most relevant document chunks.
5. Retrieved content is combined into a contextual prompt.
6. The context and question are sent to Google Gemini.
7. Gemini generates an answer based on the retrieved information.
8. The application extracts the generated response text.
9. Streamlit displays the answer in a readable format.
10. Relevant document names and page references are displayed as citations.

### 3. PDF Image Extraction Pipeline

```mermaid
flowchart TD
    A([Uploaded PDF Documents])
    B["Open PDF Using PyMuPDF"]
    C["Iterate Through PDF Pages"]
    D["Identify Embedded Images"]
    E["Extract Image Bytes"]
    F["Associate Images with Document and Page"]
    G["Match Retrieved Source Pages"]
    H["Display Relevant Images in Streamlit"]

    A --> B --> C --> D --> E --> F --> G --> H
```

**Process explanation:**

1. Uploaded PDF documents are opened using PyMuPDF.
2. The application iterates through individual pages.
3. Embedded images are identified.
4. Image data is extracted from the PDF.
5. Each image is associated with its document name and page number.
6. Extracted images are matched with retrieved source pages.
7. Relevant images are displayed alongside the generated answer.

---

## 🛠️ Technology Stack

| Technology            | Purpose                               |
| --------------------- | ------------------------------------- |
| Python 3.12           | Core programming language             |
| LangChain             | RAG orchestration and LLM integration |
| Google Gemini API     | AI-powered answer generation          |
| Hugging Face          | Embedding model integration           |
| Sentence Transformers | Text embedding generation             |
| FAISS                 | Vector storage and similarity search  |
| PyPDF                 | PDF text extraction                   |
| PyMuPDF               | PDF image extraction                  |
| Streamlit             | Interactive web application           |
| Python-dotenv         | Environment variable management       |
| Pytest                | Unit testing                          |

### Embedding Model

**Model:** `sentence-transformers/all-MiniLM-L6-v2`

Used to convert document chunks and user questions into numerical vector representations.

These embeddings enable semantic similarity search, allowing the application to retrieve relevant content based on meaning rather than exact keyword matching.

### Language Model

**Provider:** Google Gemini

**Configured Model:** `gemini-3.5-flash-lite`

Integrated through LangChain to generate answers using the context retrieved from the FAISS vector database.

---

## 📂 Project Structure

```text
DocuMind-AI/
│
├── app.py
│
├── requirements.txt
├── .env.example
├── .gitignore
│
├── data/
│   └── sample_documents/
│
├── src/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── text_splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   └── rag_pipeline.py
│
├── tests/
│   └── test_rag.py
│
├── docs/
│   └── images/
│       ├── app-interface.png
│       ├── document-upload.png
│       ├── ai-answer.png
│       ├── source-citations.png
│       └── pdf-images.png
│
└── README.md
```

### Core Module Descriptions

| File                 | Responsibility                                                                    |
| -------------------- | --------------------------------------------------------------------------------- |
| `app.py`             | Main Streamlit application, document uploads, answer rendering, and image display |
| `document_loader.py` | Loads PDF documents using PyPDFLoader                                             |
| `text_splitter.py`   | Splits extracted text into manageable chunks                                      |
| `embeddings.py`      | Generates embeddings using Hugging Face                                           |
| `vector_store.py`    | Creates and manages the FAISS vector database                                     |
| `rag_pipeline.py`    | Retrieves relevant chunks and generates answers using Gemini                      |
| `test_rag.py`        | Tests document processing and RAG-related functionality                           |
| `requirements.txt`   | Project dependency definitions                                                    |
| `.env.example`       | Example environment variable configuration                                        |
| `.gitignore`         | Excludes sensitive and unnecessary files                                          |

---

## ⚙️ Installation and Setup

Follow these instructions to run DocuMind AI locally using Visual Studio Code.

### Prerequisites

- Python 3.12
- Visual Studio Code
- Git
- Google Gemini API Key

### 1. Clone the Repository

```bash
git clone https://github.com/Narsimulu-G/DocuMind-AI.git

cd DocuMind-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory.

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Get your Google Gemini API key:

[Google AI Studio – API Keys](https://aistudio.google.com/apikey)

Optional Hugging Face authentication:

```env
HF_TOKEN=your_huggingface_token
```

**Security:** Never upload your actual `.env` file or API keys to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

---

## 🖥️ Application Screenshots

The following screenshots demonstrate the main application features.

### 1. Application Interface



### 2. PDF Document Upload



### 3. AI-Generated Answer



### 4. Source Citations



### 5. Extracted PDF Images



---

## 🧪 Testing and Evaluation

The project uses **Pytest** to validate document processing and application functionality.

Run the test suite:

```bash
pytest -v
```

Alternatively:

```bash
python -m pytest -v
```

### Testing Scenarios

| Test Case             | Expected Behaviour                                        |
| --------------------- | --------------------------------------------------------- |
| Document splitting    | Large documents are divided into smaller chunks           |
| Metadata preservation | Source and page metadata are retained                     |
| Relevant questions    | Relevant document content is retrieved                    |
| Summary requests      | A concise summary is generated                            |
| Missing information   | The application indicates when information is unavailable |
| Source citations      | Relevant document names and page numbers are displayed    |
| Irrelevant questions  | The application avoids unsupported answers                |

### Evaluation Metrics

The system can be evaluated using:

- **Retrieval Relevance:** Whether retrieved chunks contain useful information.
- **Answer Correctness:** Whether generated answers match the source documents.
- **Citation Accuracy:** Whether cited documents and page numbers support the answer.
- **Response Latency:** Time taken to retrieve context and generate a response.
- **Answer Faithfulness:** Whether the generated answer stays grounded in retrieved content.

---

## 🔐 Security and Best Practices

- Store API keys in environment variables.
- Never commit `.env` files to GitHub.
- Use `.env.example` to document required configuration.
- Exclude virtual environments and Python cache files from version control.
- Avoid uploading confidential business documents to untrusted services.
- Keep API credentials private and rotate any accidentally exposed keys.

---

## ⚠️ Current Limitations

- The application currently supports PDF documents.
- Retrieval uses the top four similarity-search results.
- Answer quality depends on document extraction, retrieval relevance, and LLM output.
- Scanned PDFs without an extractable text layer require OCR.
- Embedded raster images are extracted; vector diagrams may require page rendering.
- Images are displayed for retrieved source pages rather than automatically for every page.
- The FAISS index is created during document processing and is not currently configured for persistent storage across application restarts.
- Gemini API usage is subject to model availability, quotas, and rate limits.

---

## 🔮 Future Enhancements

- [ ] Persistent FAISS vector database storage.
- [ ] Support for DOCX, TXT, and additional document formats.
- [ ] OCR support for scanned PDF documents.
- [ ] Advanced table and chart extraction.
- [ ] Improved document summarization.
- [ ] Multi-document comparison.
- [ ] Conversational chat history.
- [ ] Advanced retrieval using MMR and reranking.
- [ ] Retrieval recall and answer faithfulness evaluation.
- [ ] PDF page previews with clickable source citations.
- [ ] User authentication and document management.
- [ ] Improved document analytics and visualization.

---

## 👨‍💻 Author

**Gathpa Narsimulu**

AI/ML Enthusiast | Python Developer | Data Analyst

\<p>   \<a href="[https://github.com/Narsimulu-G](https://github.com/Narsimulu-G)">GitHub\</a> •   \<a href="[https://linkedin.com/in/g-narsimulu](https://linkedin.com/in/g-narsimulu)">LinkedIn\</a> •   \<a href="[https://portfolio-pi-peach-84.vercel.app](https://portfolio-pi-peach-84.vercel.app)">Portfolio\</a> \</p>

---

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ star.

Feedback, suggestions, and contributions are welcome!

\<p align="center">
&#x20; \<strong>DocuMind AI\</strong>
&#x20; \<br/>
&#x20; Making Document Intelligence Smarter with RAG and Large Language Models.
\</p>
