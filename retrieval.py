import fitz
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from config import CHUNK_WORDS, CHUNK_OVERLAP, TOP_K

def extract_pages(pdf_path):
    doc = fitz.open(pdf_path)
    pages = []
    for page_num, page in enumerate(doc, start=1):
        text = page.get_text("text").strip()
        if text:
            pages.append({"page": page_num, "text": text})
    return pages

def make_chunks(pages):
    chunks = []
    step = max(1, CHUNK_WORDS - CHUNK_OVERLAP)
    for item in pages:
        words = item["text"].split()
        for start in range(0, len(words), step):
            part = " ".join(words[start:start + CHUNK_WORDS]).strip()
            if part:
                chunks.append({"page": item["page"], "text": part})
    return chunks

class LocalRetriever:
    def __init__(self, chunks):
        if not chunks:
            raise ValueError("No searchable text found in the PDF.")
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform([c["text"] for c in chunks])

    def search(self, question, top_k=TOP_K):
        query = self.vectorizer.transform([question])
        scores = cosine_similarity(query, self.matrix).ravel()
        indices = scores.argsort()[::-1][:top_k]
        return [
            {**self.chunks[i], "score": float(scores[i])}
            for i in indices if scores[i] > 0
        ]
