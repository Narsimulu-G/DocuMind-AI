# 📚 DocuMind AI – Intelligent Document Assistant

\<p align="center">   \<strong>AI-Powered PDF Question Answering Using Retrieval-Augmented Generation (RAG)\</strong> \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.12-blue?logo=python](https://img.shields.io/badge/Python-3.12-blue?logo=python)" />   \<img src="[https://img.shields.io/badge/LangChain-RAG-green](https://img.shields.io/badge/LangChain-RAG-green)" />   \<img src="[https://img.shields.io/badge/LLM-Google%20Gemini-orange](https://img.shields.io/badge/LLM-Google%20Gemini-orange)" />   \<img src="[https://img.shields.io/badge/Vector%20Database-FAISS-purple](https://img.shields.io/badge/Vector%20Database-FAISS-purple)" />   \<img src="[https://img.shields.io/badge/UI-Streamlit-red?logo=streamlit](https://img.shields.io/badge/UI-Streamlit-red?logo=streamlit)" /> \</p>

---

## 🚀 Project Overview

**DocuMind AI** is an AI-powered document intelligence application that allows users to upload PDF documents and interact with their content using natural language.

The application uses **Retrieval-Augmented Generation (RAG)** to understand documents, retrieve relevant information, and generate context-aware answers using Large Language Models (LLMs).

Instead of manually reading hundreds of pages, users can ask questions and receive relevant answers with document names and page references.

### 🎯 Problem Statement

Organizations work with large volumes of documents, including:

- Company policies
- Annual reports
- Research papers
- Business documents
- Technical documentation
- Contracts and reports

Finding specific information manually is time-consuming.

DocuMind solves this problem by combining document processing, semantic search, vector embeddings, and LLM-based answer generation.

### 💡 Example Questions

Users can ask:

- What is this document about?
- Summarize the key points of this document.
- What are the advantages of Large Language Models?
- What are the eligibility criteria?
- Which page mentions the termination policy?
- Explain the important concepts in simple language.

The system retrieves relevant document content and generates answers with source citations.

---

## ✨ Key Features

| Feature                       | Description                                                     |
| ----------------------------- | --------------------------------------------------------------- |
| 📄 PDF Upload                 | Upload multiple PDF documents                                   |
| 📝 Text Extraction            | Extract text from PDF pages using PyPDF                         |
| ✂️ Text Chunking              | Split large documents into manageable chunks                    |
| 🧠 Embeddings                 | Convert document chunks into vector representations             |
| 🔎 Semantic Search            | Retrieve relevant content using FAISS                           |
| 🤖 AI Answer Generation       | Generate answers using Google Gemini                            |
| 📚 Source Citations           | Display document names and page references                      |
| 🖼️ PDF Image Extraction      | Extract and display embedded images from retrieved source pages |
| 💬 Natural Language Questions | Ask questions in conversational language                        |
| 🎨 Streamlit Interface        | Interactive web application                                     |

---

## 🏗️ System Architecture

DocuMind follows a Retrieval-Augmented Generation architecture.

The system contains two primary workflows:

1. **Document Ingestion:** Extracts, processes, embeds, and indexes PDF content.
2. **Question Answering:** Retrieves relevant document chunks and uses an LLM to generate answers.

### High-Level Architecture

```mermaid
flowchart TB
    USER([User])

    subgraph UI["Presentation Layer"]
        STREAMLIT["Streamlit Application"]
        UPLOAD["PDF Upload"]
        QUESTION["Natural Language Question"]
        ANSWER["Formatted AI Answer"]
        CITATION["Source Citations"]
        IMAGES["Extracted PDF Images"]
    end

    subgraph INGESTION["Document Ingestion Pipeline"]
        PDF["PDF Documents"]
        LOADER["PyPDF Document Loader"]
        SPLITTER["Recursive Character Text Splitter"]
        EMBEDDING["Hugging Face Embeddings"]
        FAISS["FAISS Vector Database"]
    end

    subgraph RETRIEVAL["RAG Question Answering Pipeline"]
        QUERY["Question Embedding"]
        SEARCH["FAISS Similarity Search"]
        CONTEXT["Relevant Context"]
        GEMINI["Google Gemini LLM"]
    end

    USER --> STREAMLIT
    STREAMLIT --> UPLOAD
    STREAMLIT --> QUESTION

    UPLOAD --> PDF
    PDF --> LOADER
    LOADER --> SPLITTER
    SPLITTER --> EMBEDDING
    EMBEDDING --> FAISS

    QUESTION --> QUERY
    QUERY --> SEARCH
    FAISS --> SEARCH
    SEARCH --> CONTEXT
    CONTEXT --> GEMINI

    GEMINI --> ANSWER
    SEARCH --> CITATION
    CITATION --> IMAGES

    ANSWER --> STREAMLIT
    CITATION --> STREAMLIT
    IMAGES --> STREAMLIT
```

### Architecture Explanation

| Component     | Responsibility                                  |
| ------------- | ----------------------------------------------- |
| Streamlit     | Provides the application interface              |
| PyPDF         | Extracts PDF text and page metadata             |
| Text Splitter | Divides documents into smaller chunks           |
| Hugging Face  | Generates vector embeddings                     |
| FAISS         | Stores and searches vector representations      |
| LangChain     | Connects document processing and LLM components |
| Google Gemini | Generates context-based answers                 |
| PyMuPDF       | Extracts embedded PDF images                    |
| Python        | Handles application logic                       |

---

## 🔄 How the RAG Pipeline Works

Retrieval-Augmented Generation combines information retrieval with Large Language Models.

DocuMind follows the workflow below.

### 1. Document Ingestion Pipeline

```mermaid
flowchart TD
    A([Upload PDF Documents])
    B["Read PDF Files"]
    C["Extract Text Page by Page"]
    D["Split Text into Chunks"]
    E["Generate Embeddings"]
    F["Store Vectors in FAISS"]
    G([Documents Ready for Questions])

    A --> B --> C --> D --> E --> F --> G
```

**Step-by-step explanation:**

1. User uploads one or more PDF documents.
2. PyPDFLoader extracts text from each PDF page.
3. Each page retains metadata such as source filename and page number.
4. RecursiveCharacterTextSplitter divides text into smaller chunks.
5. Hugging Face converts chunks into numerical embeddings.
6. FAISS stores the embeddings for semantic retrieval.

### 2. Question Answering Pipeline

```mermaid
flowchart TD
    A([User Asks a Question])
    B["Convert Question into Embedding"]
    C["Search FAISS Vector Database"]
    D["Retrieve Top 4 Relevant Chunks"]
    E["Prepare Context with Source Metadata"]
    F["Send Context and Question to Gemini"]
    G["Generate Context-Aware Answer"]
    H["Extract Clean Response Text"]
    I["Display Formatted Markdown Answer"]
    J["Display Source Citations"]

    A --> B --> C --> D --> E --> F --> G --> H
    H --> I
    D --> J
```

**Step-by-step explanation:**

1. User enters a question.
2. The question is converted into an embedding using the same embedding model.
3. FAISS searches for semantically similar document chunks.
4. The system retrieves the four most relevant chunks.
5. Retrieved content is combined into a context.
6. Context and the user's question are sent to Google Gemini.
7. Gemini generates an answer using the retrieved context.
8. The application extracts the text from the model response.
9. Streamlit displays the formatted answer.
10. Source documents and page references are displayed.

### 3. PDF Image Extraction Pipeline

```mermaid
flowchart TD
    A([Uploaded PDF])
    B["Open PDF Using PyMuPDF"]
    C["Load Each PDF Page"]
    D["Find Embedded Images"]
    E["Extract Image Bytes"]
    F["Associate Image with Filename and Page"]
    G["Match Retrieved Source Pages"]
    H["Display Images in Streamlit"]

    A --> B --> C --> D --> E --> F --> G --> H
```

The application uses PyMuPDF to extract embedded images from uploaded PDFs.

Images are associated with their original document and page number. When a retrieved source page contains extracted images, they can be displayed alongside the AI-generated answer.

---

## 🛠️ Technology Stack

| Technology            | Purpose                               |
| --------------------- | ------------------------------------- |
| Python 3.12           | Core programming language             |
| LangChain             | RAG orchestration                     |
| Google Gemini API     | LLM-based answer generation           |
| Hugging Face          | Text embedding models                 |
| Sentence Transformers | Embedding model                       |
| FAISS                 | Vector database and similarity search |
| PyPDF                 | PDF text extraction                   |
| PyMuPDF               | PDF image extraction                  |
| Streamlit             | Frontend and user interface           |
| Python-dotenv         | Environment variable management       |
| Pytest                | Unit testing                          |

### Embedding Model

The project uses:

`sentence-transformers/all-MiniLM-L6-v2`

This model converts text into numerical vector representations for semantic similarity search.

### Language Model

The project uses Google's Gemini API through LangChain.

Configured model:

`gemini-3.5-flash-lite`

The LLM receives retrieved document context and generates answers based on that context.

---

## 📂 Project Structure

```text
DocuMind-AI/
│
├── app.py
│
├── requirements.txt
│
├── .env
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
└── README.md
```

### File Descriptions

| File                 | Description                                                                  |
| -------------------- | ---------------------------------------------------------------------------- |
| `app.py`             | Main Streamlit application, PDF uploads, image extraction and answer display |
| `document_loader.py` | Loads PDF documents using PyPDFLoader                                        |
| `text_splitter.py`   | Splits extracted text into smaller chunks                                    |
| `embeddings.py`      | Handles Hugging Face embedding generation                                    |
| `vector_store.py`    | Creates the FAISS vector database                                            |
| `rag_pipeline.py`    | Retrieves relevant chunks and generates answers using Gemini                 |
| `test_rag.py`        | Tests document splitting and metadata preservation                           |
| `requirements.txt`   | Contains project dependencies                                                |
| `.env.example`       | Example environment variable configuration                                   |
| `.gitignore`         | Excludes secrets and unnecessary files                                       |

---

## ⚙️ Installation and Setup

Follow these steps to run DocuMind locally using Visual Studio Code.

### Prerequisites

Install the following:

- Python 3.12
- Visual Studio Code
- Git
- Google Gemini API Key

### Step 1: Clone the Repository

```bash
git clone https://github.com/Narsimulu-G/DocuMind-AI.git

cd DocuMind-AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure Environment Variables

Create a `.env` file in the project root directory.

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Get your API key from:

[https://aistudio.google.com/apikey](https://aistudio.google.com/apikey)

Optional Hugging Face authentication can be configured using:

```env
HF_TOKEN=your_huggingface_token
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

Default local address:

```text
http://localhost:8501
```

---

## 🖥️ Application Workflow

### Step 1: Upload Documents

Upload one or multiple PDF files using the Streamlit sidebar.

### Step 2: Process Documents

Click the **Process Documents** button.

The system extracts text, creates chunks, generates embeddings, and builds the FAISS vector index.

### Step 3: Ask Questions

Enter a natural language question about your uploaded documents.

### Step 4: Generate Answers

Click **Generate Answer**.

The system retrieves relevant content and generates an answer using Gemini.

### Step 5: View Citations and Images

The application displays:

- Formatted AI-generated answers.
- Source document names.
- Original PDF page numbers.
- Embedded images extracted from retrieved source pages.

---

## 📸 Application Screenshots

The following screenshots can be added to showcase the working application.

Create this directory:

```text
docs/
└── images/
    ├── app-interface.png
    ├── document-upload.png
    ├── ai-answer.png
    ├── source-citations.png
    └── pdf-images.png
```

Add screenshots captured from your running Streamlit application.

### 1. Application Interface



### 2. PDF Document Upload



### 3. AI-Generated Answer



### 4. Source Citations



### 5. Extracted PDF Images



---

## 🧪 Testing

The project uses Pytest for unit testing.

Run the tests:

```bash
pytest -v
```

Or:

```bash
python -m pytest -v
```

### Testing Scenarios

| Test Case             | Expected Result                                       |
| --------------------- | ----------------------------------------------------- |
| Document splitting    | Large documents are split into smaller chunks         |
| Metadata preservation | Source and page metadata are retained                 |
| Relevant question     | Relevant information is retrieved                     |
| Summary request       | A readable document summary is generated              |
| Missing information   | Application indicates that information is unavailable |
| Source citations      | Relevant document names and pages are displayed       |

---

## 🔐 Security

- Store API keys in `.env`.
- Never commit `.env` to GitHub.
- Use `.env.example` to document required environment variables.
- Exclude virtual environments and Python cache files from version control.
- Avoid uploading confidential business documents to untrusted environments.

---

## ⚠️ Current Limitations

- The application currently focuses on PDF documents.
- Retrieval uses the top four similarity-search results.
- Answer quality depends on PDF extraction, retrieval relevance, and LLM output.
- Scanned PDFs without an extractable text layer require OCR.
- Embedded raster images are extracted; vector diagrams may require page rendering.
- PDF images are displayed for retrieved source pages rather than automatically for every page.
- The current FAISS index is created during document processing and is not yet configured for persistent storage across application restarts.
- API usage is subject to Google Gemini rate limits and availability.

---

## 🔮 Future Enhancements

The following improvements are planned for future versions:

- [ ] Persistent FAISS vector database storage.
- [ ] Support for DOCX, TXT and additional document formats.
- [ ] OCR support for scanned PDF documents.
- [ ] Extract tables, charts and vector diagrams.
- [ ] Advanced document summarization.
- [ ] Multi-document comparison.
- [ ] Conversational chat history.
- [ ] Improved retrieval using MMR and reranking.
- [ ] Retrieval evaluation and answer faithfulness metrics.
- [ ] PDF page preview with clickable source citations.
- [ ] Cloud deployment using Streamlit Community Cloud.
- [ ] User authentication and document management.

---

## 🚀 Deployment

DocuMind can be deployed using Streamlit Community Cloud.

Deployment steps:

1. Push the project to GitHub.
2. Open [https://share.streamlit.io/](https://share.streamlit.io/)
3. Connect your GitHub account.
4. Select the `DocuMind-AI` repository.
5. Select `app.py` as the main application file.
6. Add `GOOGLE_API_KEY` under application secrets.
7. Deploy the application.

---

## 👨‍💻 Author

**Gathpa Narsimulu**

AI/ML Enthusiast | Python Developer | Data Analyst

- GitHub: [https://github.com/Narsimulu-G](https://github.com/Narsimulu-G)
- LinkedIn: [https://linkedin.com/in/g-narsimulu](https://linkedin.com/in/g-narsimulu)
- Portfolio: [https://portfolio-pi-peach-84.vercel.app](https://portfolio-pi-peach-84.vercel.app)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a star ⭐.

Your feedback and suggestions are welcome!

---

\<p align="center">
&#x20; \<strong>DocuMind AI – Making Document Intelligence Smarter with RAG and LLMs.\</strong>
\</p>
