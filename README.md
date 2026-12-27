# CampusAI — Private On-Device Document Assistant

CampusAI is a local PDF question-answering prototype for universities. It retrieves passages from an uploaded document, asks a small local language model to answer from those passages, and displays the page evidence so the user can verify the answer.

## Why this project fits the assignment

The brief asks for an assistant that runs on a laptop, uses an open-source model below 4B parameters, answers questions from a public document of at least 40 pages, and shows the page or passage behind each answer. CampusAI uses Qwen2.5 1.5B through Ollama, PyMuPDF for page-aware PDF extraction, TF-IDF for local retrieval, and Streamlit for the interface.

## Product fit: REDUCATE.AI and PLANTO.AI

This is a focused prototype, not a replacement for either company's platform.

- REDUCATE.AI describes an education ecosystem for schools, universities and corporate learning, including AI learning tools, virtual labs, assessments, progress tracking and AI assistants. A grounded campus document assistant could complement that ecosystem by making approved curriculum and policy documents easier to query. Source: https://www.reducate.ai/
- PLANTO.AI describes AI-enabled Centres of Excellence with AI-ready infrastructure, tools, mentorship and hands-on learning, including governed on-device AI. CampusAI could be a small demonstrator application in such a lab: a locally operated assistant that students can inspect, evaluate and extend. Source: https://planto.ai/centre-of-excellence/

The product opportunity is a privacy-conscious knowledge assistant for approved university documents. A realistic pilot would need institution-approved files, IT review, evaluation with staff and students, and a clear policy for document updates and access control.

## Public document for the demo

Suggested source: Osmania University B.E. CSE (Artificial Intelligence and Data Science) syllabus, hosted on Methodist College's public website:
https://methodist.edu.in/web/uploads/files/AI_DS%20%20Syllabus%20for%20Non%20Autonomous%20ALL%20SEMESTERS.pdf

The PDF text identifies it as an Osmania University AI & Data Science syllabus and contains semester-wise course structure. It is a historical syllabus (2020–2025 period); disclose this clearly and do not present it as the current curriculum. Download it yourself, verify the PDF page count is at least 40, and save it as data/source.pdf. The app warns if the document is shorter than 40 pages.

## Requirements

- Python 3.10+
- Ollama installed and running
- Qwen2.5 1.5B downloaded locally
- A public, text-based PDF with at least 40 pages

## Windows setup

1. Install Ollama from https://ollama.com/download
2. Open Command Prompt and run:

```bat
ollama pull qwen2.5:1.5b
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

3. Download the public syllabus linked above and save it as data/source.pdf.
4. Start the app:

```bat
streamlit run app.py
```

## Evaluation

The repository contains exactly 25 questions: 10 easy, 10 hard and 5 unanswerable. Reference answers are prepared from the selected syllabus. Verify each reference answer against the PDF before treating the test set as final.

Run:

```bat
python evaluate.py --pdf data/source.pdf --questions data/questions.json --output results/baseline.json
```

For the second run, change only one setting, such as TOP_K from 4 to 6 in config.py, then run:

```bat
python evaluate.py --pdf data/source.pdf --questions data/questions.json --output results/topk6.json
```

The script records response time and Python-process RSS. Ollama runs as a separate process, so its memory must be measured separately. The script intentionally leaves manual correctness and hallucination labels blank. Review each generated answer against the source document; do not report placeholder or guessed performance numbers.

## Tests

Run the unit tests:

```bat
pytest -q
```

## Limitations and next steps

- Scanned PDFs need OCR; OCR is not included.
- TF-IDF is lexical retrieval and may miss paraphrased questions.
- Small local models can make mistakes; evidence must be checked by a human.
- There is no user authentication, role-based access control or multi-user deployment.
- The prototype should not be used for confidential records without institutional security review.
- Python RSS does not include the separate Ollama process.
- The selected university syllabus is historical; use a current official document if the evaluator expects current curriculum information.

## Project files

- app.py — Streamlit interface
- retrieval.py — PDF extraction, chunking and local retrieval
- llm.py — Ollama health check and local inference
- config.py — model and retrieval settings
- evaluate.py — 25-question evaluation runner
- data/questions.json — question set and reference answers
- universities.csv — preliminary university shortlist
- REPORT_TEMPLATE.md — assignment report
- PITCH_SCRIPT.md — three-minute pitch
- PRODUCT_FIT.md — research about REDUCATE.AI and PLANTO.AI
- PART_C_SOURCE_NOTES.md — public research links

## Privacy and responsible use

CampusAI sends prompts only to the local Ollama endpoint configured on the same computer. Use only public documents that you are allowed to process. Do not commit private files, personal data, model weights, virtual environments or credentials.
