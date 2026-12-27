import requests
from config import MODEL, OLLAMA_URL, TEMPERATURE

def answer_question(question, passages):
    if not passages:
        return "I could not find relevant information in the uploaded document."
    context = "\n\n".join(
        f"[Page {p['page']}]\n{p['text']}" for p in passages
    )
    prompt = f"""You are CampusAI, a document question-answering assistant.
Use ONLY the source passages below.
Do not use outside knowledge. Do not invent facts, names, numbers or page references.
If the passages do not contain the answer, say:
"The document does not provide enough information to answer this question."
Write in clear, simple English.
Cite the page number(s) used in the answer.

SOURCE PASSAGES:
{context}

QUESTION: {question}

ANSWER:"""
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": TEMPERATURE}
        },
        timeout=180
    )
    response.raise_for_status()
    return response.json().get("response", "").strip()
