import fitz
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from config import CHUNK_WORDS, CHUNK_OVERLAP, TOP_K, MIN_RELEVANCE

def extract_pages_from_bytes(pdf_bytes):
    """Extract selectable text while preserving the original PDF page numbers."""
    doc = fitz.open(stream=pdf_bytes, filetype="pdf")
    pages = []
    try:
        for page_num, page in enumerate(doc, start=1):
            text = page.get_text("text").strip()
            if text:
                pages.append({"page": page_num, "text": text})
    finally:
        doc.close()
    return pages

def extract_pages(pdf_path):
    with open(pdf_path, "rb") as file:
        return extract_pages_from_bytes(file.read())

def make_chunks(pages):
    if CHUNK_WORDS <= 0 or CHUNK_OVERLAP < 0 or CHUNK_OVERLAP >= CHUNK_WORDS:
        raise ValueError("Chunk settings are invalid. Ensure 0 <= overlap < chunk size.")
    chunks = []
    step = CHUNK_WORDS - CHUNK_OVERLAP
    for item in pages:
        words = item["text"].split()
        for start in range(0, len(words), step):
            text = " ".join(words[start:start + CHUNK_WORDS]).strip()
            if text:
                chunks.append({"page": item["page"], "text": text})
    return chunks

class LocalRetriever:
    def __init__(self, chunks):
        if not chunks:
            raise ValueError("No searchable text found in the PDF.")
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform([item["text"] for item in chunks])

    def search(self, question, top_k=TOP_K):
        if not question or not question.strip():
            return []
        query = self.vectorizer.transform([question])
        scores = cosine_similarity(query, self.matrix).ravel()
        indices = scores.argsort()[::-1][:max(1, top_k)]
        results = []
        for index in indices:
            score = float(scores[index])
            if score >= MIN_RELEVANCE:
                results.append({**self.chunks[index], "score": score})
        return results
