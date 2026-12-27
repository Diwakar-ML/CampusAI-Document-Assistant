# CampusAI – a local assistant for university documents

CampusAI is a small project I built to make long academic PDFs easier to search. Instead of scrolling through a syllabus to find one detail, a user can upload the PDF, ask a question and see the passage and page number used for the answer.

The main idea is simple: keep the model on the laptop and show the source behind each response. That way, the user can check whether the answer actually matches the document.

## What the assignment asked me to build

The brief asked for a laptop-based assistant using an open-source language model with fewer than four billion parameters. It also asked for answers from a public document of at least 40 pages, with the relevant page or passage shown each time.

For this prototype, I chose:

- **Qwen2.5 1.5B** as the small language model.
- **Ollama** to run the model locally.
- **PyMuPDF** to read PDF text and keep page numbers.
- **TF-IDF** to find passages related to a question.
- **Streamlit** for the user interface.

I chose this setup because it is relatively simple to run and makes each part of the process easy to explain. It is a prototype, so there are still things I would improve before using it in a real university.

## How the assistant works

1. The user uploads a PDF.
2. CampusAI extracts the text page by page.
3. The retrieval step looks for passages related to the question.
4. Those passages are sent to the local model as context.
5. The answer is shown with the source passage and page number.

The source display is important. A fluent answer is not necessarily a correct answer, so I want users to be able to check the document rather than simply trust the model.

## Why I chose this idea

Students often have to search through syllabi, handbooks and academic rules to find small pieces of information. A document assistant could make that quicker, especially when the answer is spread across a long PDF.

I am keeping the first version focused on one task: answering questions from a document. I would rather test that properly than add lots of features before knowing whether the answers are reliable.

## How it could fit REDUCATE.AI and PLANTO.AI

I looked at the public websites of both organisations before deciding how to position the project.

- **REDUCATE.AI** presents an education platform with learning tools, assessments, virtual labs and AI-based support. CampusAI could complement that kind of platform by helping users find information in approved academic documents. It is not a replacement for an LMS or the wider platform. Website: https://www.reducate.ai/
- **PLANTO.AI** presents AI-enabled Centres of Excellence with infrastructure, tools, mentorship and practical learning. CampusAI could work as a small lab project that students can run, inspect and improve. Website: https://planto.ai/centre-of-excellence/

A sensible first pilot would use one public or institution-approved handbook, a small group of users and a fixed set of test questions. The university could then decide whether the answers are useful enough to justify further work.

## Document for the demonstration

I have shortlisted this public Osmania University B.E. CSE (Artificial Intelligence and Data Science) syllabus, hosted on the Methodist College website:

https://methodist.edu.in/web/uploads/files/AI_DS%20%20Syllabus%20for%20Non%20Autonomous%20ALL%20SEMESTERS.pdf

The document appears to cover older academic periods (2020–2025), so I would describe it as a historical syllabus, not the current curriculum. Before using it for the final evaluation, download it, check that it has at least 40 pages and save it as `data/source.pdf`. The app also checks the page count.

## What you need

- Python 3.10 or later
- Ollama installed and running
- Qwen2.5 1.5B downloaded on the same laptop
- A text-based PDF with at least 40 pages

## Run it on Windows

1. Install Ollama: https://ollama.com/download
2. Open Command Prompt in the project folder and run:

```bat
ollama pull qwen2.5:1.5b
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

3. Save the selected PDF as `data/source.pdf`.
4. Start the application:

```bat
streamlit run app.py
```

## Testing the assistant

I prepared 25 questions for the evaluation: 10 easy, 10 hard and 5 that should not be answerable from the document. The reference answers still need to be checked against the exact PDF used in the run.

First, run the baseline:

```bat
python evaluate.py --pdf data/source.pdf --questions data/questions.json --output results/baseline.json
```

Then change only one setting. For example, change `TOP_K` from 4 to 6 in `config.py` and run the same questions again:

```bat
python evaluate.py --pdf data/source.pdf --questions data/questions.json --output results/topk6.json
```

The script records response time and the Python process's memory use. Ollama runs separately, so its memory needs to be checked separately as well. I have left the manual correctness and hallucination fields blank on purpose. They should only be filled after checking the model's answers against the PDF.

Please do not add estimated results to the report. Use the measurements from the laptop where the tests are actually run.

## Run the tests

```bat
pytest -q
```

## Current limitations

There are a few things this first version does not handle yet:

- Scanned PDFs need OCR, which is not included.
- TF-IDF can miss a relevant passage when a question uses very different wording.
- A small language model can still give an incorrect answer.
- The current app does not have user accounts or role-based document permissions.
- It is a single-user prototype, not a production university system.
- Python memory figures do not include the separate Ollama process.
- The suggested syllabus is historical, not a current curriculum.

## Files in this repository

- `app.py` – the Streamlit app
- `retrieval.py` – PDF extraction, chunking and search
- `llm.py` – local model connection and inference
- `config.py` – model and retrieval settings
- `evaluate.py` – evaluation runner
- `data/questions.json` – the 25 test questions
- `universities.csv` – preliminary university comparison
- `REPORT_TEMPLATE.md` – assignment report
- `PITCH_SCRIPT.md` – demo pitch
- `PRODUCT_FIT.md` – notes on the two organisations
- `PART_C_SOURCE_NOTES.md` – public research links

## Privacy

The app sends the selected passages to the Ollama service running on the configured computer. It does not need a paid cloud model API. That reduces the need to send document text to an external AI provider, but it does not make every use automatically secure. Use documents you are allowed to process, keep private files and credentials out of GitHub, and get an institutional security review before using confidential records.
