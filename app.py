
import streamlit as st
import tempfile
import os
import fitz
import pymupdf

from pathlib import Path

from src.document_loader import load_documents
from src.text_splitter import split_documents
from src.vector_store import create_vector_store
from src.rag_pipeline import answer_question


# ==========================================
# 1. PDF IMAGE EXTRACTION FUNCTION
# ==========================================


def extract_pdf_images(uploaded_files):

    pdf_images = {}

    for uploaded_file in uploaded_files:

        pdf_document = pymupdf.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        try:

            document_name = uploaded_file.name

            for page_index in range(len(pdf_document)):

                # Explicitly load the PDF page
                page = pdf_document.load_page(page_index)

                # Extract images from the page
                images = page.get_images(full=True)

                extracted_images = []

                seen_xrefs = set()

                for image_info in images:

                    xref = image_info[0]

                    if xref in seen_xrefs:
                        continue

                    seen_xrefs.add(xref)

                    base_image = pdf_document.extract_image(xref)

                    image_bytes = base_image["image"]

                    image_extension = base_image["ext"]

                    extracted_images.append({

                        "bytes": image_bytes,

                        "extension": image_extension

                    })

                if extracted_images:

                    pdf_images[
                        (document_name, page_index + 1)
                    ] = extracted_images

        finally:

            pdf_document.close()

    return pdf_images


# ==========================================
# 2. STREAMLIT PAGE CONFIGURATION
# ==========================================

st.set_page_config(

    page_title="DocuMind AI",

    page_icon="📚",

    layout="wide"

)


# ==========================================
# 3. APPLICATION HEADER
# ==========================================

st.title("📚 DocuMind - AI Document Intelligence")

st.subheader(
    "Your intelligent PDF document assistant"
)

st.write(
    "Upload PDF documents and ask questions "
    "to get AI-powered answers with source citations "
    "and extracted images."
)


# ==========================================
# 4. SESSION STATE
# ==========================================

if "vector_db" not in st.session_state:

    st.session_state.vector_db = None


if "chat_history" not in st.session_state:

    st.session_state.chat_history = []


if "document_names" not in st.session_state:

    st.session_state.document_names = []


if "pdf_images" not in st.session_state:

    st.session_state.pdf_images = {}


# ==========================================
# 5. SIDEBAR
# ==========================================

with st.sidebar:

    st.header("📂 Upload Documents")

    uploaded_files = st.file_uploader(

        "Upload your PDF files",

        type=["pdf"],

        accept_multiple_files=True

    )

    process_button = st.button(

        "Process Documents",

        use_container_width=True

    )

    clear_button = st.button(

        "Clear Documents",

        use_container_width=True

    )


# ==========================================
# 6. CLEAR DOCUMENTS
# ==========================================

if clear_button:

    st.session_state.vector_db = None

    st.session_state.chat_history = []

    st.session_state.document_names = []

    st.session_state.pdf_images = {}

    st.rerun()


# ==========================================
# 7. DOCUMENT INGESTION
# ==========================================

if process_button:

    if not uploaded_files:

        st.warning(
            "Please upload PDF documents first."
        )

    else:

        try:

            with st.spinner(
                "Processing PDF documents..."
            ):

                # ----------------------------------
                # Step 1: Extract PDF images
                # ----------------------------------

                pdf_images = extract_pdf_images(
                    uploaded_files
                )

                # ----------------------------------
                # Step 2: Create temporary directory
                # ----------------------------------

                with tempfile.TemporaryDirectory() as temp_dir:

                    for uploaded_file in uploaded_files:

                        file_path = os.path.join(

                            temp_dir,

                            Path(uploaded_file.name).name

                        )

                        with open(file_path, "wb") as f:

                            f.write(
                                uploaded_file.getbuffer()
                            )

                    # ----------------------------------
                    # Step 3: Load PDF documents
                    # ----------------------------------

                    documents = load_documents(temp_dir)

                    if not documents:

                        st.error(
                            "No readable PDF content found."
                        )

                        st.stop()

                    # ----------------------------------
                    # Step 4: Split documents
                    # ----------------------------------

                    chunks = split_documents(documents)

                    # ----------------------------------
                    # Step 5: Create FAISS database
                    # ----------------------------------

                    vector_db = create_vector_store(chunks)

                    # ----------------------------------
                    # Step 6: Save application state
                    # ----------------------------------

                    st.session_state.vector_db = vector_db

                    st.session_state.pdf_images = pdf_images

                    st.session_state.chat_history = []

                    st.session_state.document_names = [

                        file.name for file in uploaded_files

                    ]

            st.success(
                "Documents processed successfully!"
            )

            st.info(
                f"Documents: {len(uploaded_files)} | "
                f"Pages: {len(documents)} | "
                f"Text chunks: {len(chunks)} | "
                f"Pages containing extracted images: "
                f"{len(pdf_images)}"
            )

        except Exception as e:

            st.error(
                f"Document processing failed: {str(e)}"
            )


# ==========================================
# 8. DISPLAY PROCESSED DOCUMENTS
# ==========================================

if st.session_state.document_names:

    st.subheader("📄 Processed Documents")

    for name in st.session_state.document_names:

        st.write(f"✅ {name}")


# ==========================================
# 9. QUESTION INPUT
# ==========================================

st.divider()

st.header("💬 Ask Questions About Your Documents")

question = st.text_input(

    "Enter your question",

    placeholder=(
        "Example: What are the advantages of LLMs?"
    )

)


# ==========================================
# 10. GENERATE ANSWER
# ==========================================

if st.button(
    "Generate Answer",
    type="primary"
):

    if st.session_state.vector_db is None:

        st.warning(
            "Please upload and process documents first."
        )

    elif not question.strip():

        st.warning(
            "Please enter a question."
        )

    else:

        try:

            with st.spinner(
                "Searching documents and generating answer..."
            ):

                answer, source_docs = answer_question(

                    st.session_state.vector_db,

                    question

                )

            # Save answer in chat history

            st.session_state.chat_history.append({

                "question": question,

                "answer": answer,

                "sources": source_docs

            })

        except Exception as e:

            st.error(
                f"Error generating answer: {str(e)}"
            )


# ==========================================
# 11. DISPLAY ANSWERS
# ==========================================

for chat in reversed(st.session_state.chat_history):

    st.divider()

    # ----------------------------------
    # User Question
    # ----------------------------------

    st.markdown("### 🧑 Your Question")

    st.write(chat["question"])

    # ----------------------------------
    # AI Answer
    # ----------------------------------

    st.markdown("### 🤖 DocuMind Answer")

    st.markdown(
        chat["answer"],
        unsafe_allow_html=False
    )

    # ----------------------------------
    # Source Citations
    # ----------------------------------

    st.markdown("### 📚 Source Citations")

    seen_sources = set()

    for doc in chat["sources"]:

        source = Path(

            doc.metadata.get(
                "source",
                "Unknown Document"
            )

        ).name

        page = doc.metadata.get(
            "page",
            0
        ) + 1

        source_key = (source, page)

        if source_key not in seen_sources:

            st.write(

                f"📄 **Document:** {source} | "
                f"**Page:** {page}"

            )

            seen_sources.add(source_key)

    # ----------------------------------
    # Display PDF Images
    # ----------------------------------

    st.markdown("### 🖼️ Images from Source Documents")

    images_found = False

    for source, page in seen_sources:

        images = st.session_state.pdf_images.get(

            (source, page),

            []

        )

        for image_number, image_data in enumerate(images):

            images_found = True

            st.image(

                image_data["bytes"],

                caption=(
                    f"{source} | Page {page} | "
                    f"Image {image_number + 1}"
                ),

                use_container_width=True

            )

    if not images_found:

        st.info(
            "No embedded images found on the retrieved source pages."
        )


# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.caption(

    "DocuMind AI | Built with Python, LangChain, "
    "Hugging Face, FAISS, Gemini and Streamlit"

)
