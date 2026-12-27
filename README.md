# CampusAI — Private On-Device Document Assistant

CampusAI is a lightweight question-answering assistant for university PDFs. It runs a small open-source language model locally through Ollama, retrieves relevant passages from a document, and displays page references as evidence.

## Features
- Local Qwen2.5 1.5B Instruct model (under 4 billion parameters)
- No paid API and no cloud model calls
- PDF text extraction with page numbers
- TF-IDF passage retrieval
- Answers grounded in retrieved passages, with evidence shown in the UI
- 25-question evaluation template and measurement script
- Preliminary shortlist of 25 private universities in India

## Requirements
- Python 3.10+
- Ollama installed and running
- Qwen2.5 1.5B pulled locally
- A public, text-based PDF of at least 40 pages

## Setup
```bash
ollama pull qwen2.5:1.5b
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Place your public PDF at `data/source.pdf`, then run:
```bash
streamlit run app.py
```

## Evaluation
1. Edit `data/questions.json` so all answerable reference answers match your chosen PDF.
2. Run `python evaluate.py --questions data/questions.json --output results/baseline.json`.
3. Change exactly one setting in `config.py` (for example, TOP_K from 4 to 6).
4. Run the evaluation again with a different output filename.
5. Manually review all answers and report actual measured results. Do not invent accuracy, latency or memory numbers.

## Limitations
- Scanned PDFs need OCR; OCR is not included.
- TF-IDF is lexical retrieval and can miss paraphrased questions.
- The evaluation's keyword metric is only a rough proxy; manual review is required.
- Python process memory does not include the separate Ollama model process.
- The university scores are preliminary desk-research estimates, not an official ranking. Verify sources and update the scoring before submission.

## Project files
- `app.py`: Streamlit interface
- `retrieval.py`: PDF extraction, chunking and retrieval
- `llm.py`: local Ollama inference
- `evaluate.py`: 25-question evaluation
- `data/questions.json`: question set template
- `universities.csv`: university shortlist and evidence notes
- `REPORT_TEMPLATE.md`: assignment report template
- `PITCH_SCRIPT.md`: three-minute pitch
- `PART_C_SOURCE_NOTES.md`: public research links

## Data and privacy
Use only public documents that you are allowed to download and process. Do not commit confidential university documents, personal data, model weights, virtual environments or API keys.