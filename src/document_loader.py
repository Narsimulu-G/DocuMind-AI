
from langchain_community.document_loaders import PyPDFLoader
from pathlib import Path


def load_documents(folder):
    documents = []
    for file in Path(folder).glob("*.pdf"):
        loader = PyPDFLoader(str(file))
        pages = loader.load()
        documents.extend(pages)
    return documents
