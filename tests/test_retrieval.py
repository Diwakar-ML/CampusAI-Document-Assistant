import sys
from pathlib import Path

# Ensure the repository root is importable when pytest collects this file.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pymupdf as fitz
import pytest

from retrieval import extract_pages_from_bytes, make_chunks, LocalRetriever

def sample_pdf_bytes():
    doc = fitz.open()
    page = doc.new_page()
    page.insert_text((72, 72), "Artificial intelligence and data science curriculum includes machine learning.")
    page2 = doc.new_page()
    page2.insert_text((72, 72), "The programme includes a practical machine learning laboratory.")
    data = doc.tobytes()
    doc.close()
    return data

def test_extract_pages_preserves_original_page_numbers():
    pages = extract_pages_from_bytes(sample_pdf_bytes())
    assert [p["page"] for p in pages] == [1, 2]
    assert "artificial intelligence" in pages[0]["text"].lower()

def test_make_chunks_keeps_page_metadata():
    pages = [
        {"page": 3, "text": "one two three four five six seven eight nine ten"},
        {"page": 4, "text": "alpha beta gamma delta epsilon zeta eta theta"}
    ]
    chunks = make_chunks(pages)
    assert chunks
    assert {c["page"] for c in chunks} == {3, 4}

def test_retriever_returns_relevant_passage():
    chunks = [
        {"page": 2, "text": "Machine learning is taught with practical laboratory exercises."},
        {"page": 8, "text": "The university library has printed books and journals."}
    ]
    retriever = LocalRetriever(chunks)
    results = retriever.search("machine learning laboratory")
    assert results
    assert results[0]["page"] == 2

def test_retriever_returns_empty_for_blank_query():
    retriever = LocalRetriever([{"page": 1, "text": "Artificial intelligence course content."}])
    assert retriever.search("   ") == []

def test_retriever_rejects_empty_chunks():
    with pytest.raises(ValueError):
        LocalRetriever([])
