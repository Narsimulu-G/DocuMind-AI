
import sys
from pathlib import Path

# Add project root to Python path
PROJECT_ROOT = Path(__file__).resolve().parents[1]

sys.path.insert(0, str(PROJECT_ROOT))

from langchain_core.documents import Document
from src.text_splitter import split_documents


def test_split_documents():

    documents = [
        Document(
            page_content=(
                "This is a sample company policy document. " * 200
            ),
            metadata={
                "source": "company_policy.pdf",
                "page": 0
            }
        )
    ]

    chunks = split_documents(documents)

    assert len(chunks) > 1

    assert all(chunk.page_content for chunk in chunks)


def test_document_metadata():

    documents = [
        Document(
            page_content="Employee leave policy",
            metadata={
                "source": "policy.pdf",
                "page": 2
            }
        )
    ]

    chunks = split_documents(documents)

    assert chunks[0].metadata["source"] == "policy.pdf"

    assert chunks[0].metadata["page"] == 2
