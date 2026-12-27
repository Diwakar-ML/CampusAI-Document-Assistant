# Internship Assignment — CampusAI

## Part A: Build (on-device AI)

CampusAI is a local PDF question-answering prototype. It uses Qwen2.5 1.5B through Ollama, which keeps the model under the assignment's four-billion-parameter limit. PyMuPDF extracts text while preserving PDF page numbers. TF-IDF retrieves relevant passages, and the local model answers using those passages. The interface displays the answer and source passages so the user can check the evidence.

**Suggested public source document:** Osmania University B.E. CSE (Artificial Intelligence and Data Science) syllabus, hosted by Methodist College:
https://methodist.edu.in/web/uploads/files/AI_DS%20%20Syllabus%20for%20Non%20Autonomous%20ALL%20SEMESTERS.pdf

The source document identifies the Osmania University AI and Data Science programme and contains semester-wise subjects. It describes academic periods 2020–2024 / 2021–2025, so it is historical rather than a current curriculum. Download the PDF, confirm it contains at least 40 pages, and save it as data/source.pdf. Do not claim it is current.

## Part B: Measure

The repository contains 25 questions: 10 easy, 10 hard and 5 unanswerable. Reference answers are based on the syllabus and should be checked against the downloaded PDF before the run.

Run the baseline:
```bash
python evaluate.py --pdf data/source.pdf --questions data/questions.json --output results/baseline.json
```

Change only TOP_K from 4 to 6 in config.py, then run the second experiment:
```bash
python evaluate.py --pdf data/source.pdf --questions data/questions.json --output results/topk6.json
```

The script records average response time and Python-process RSS. Ollama runs separately, so its memory must be measured separately to report total memory use. The script intentionally leaves manual correctness and hallucination labels blank. Review all 25 outputs against the source PDF, fill the labels, then calculate accuracy and the number of unsupported answers. Do not insert invented results.

| Metric | Baseline | After one change |
|---|---:|---:|
| Manually reviewed accuracy | [fill from reviewed results] | [fill from reviewed results] |
| Average response time | [actual seconds] | [actual seconds] |
| Python process RSS | [actual MB] | [actual MB] |
| Ollama process memory | [actual MB] | [actual MB] |
| Unsupported answers among 5 unanswerable questions | [actual count] | [actual count] |

### Three worst failures
1. [Question ID, model response, source evidence, planned fix]
2. [Question ID, model response, source evidence, planned fix]
3. [Question ID, model response, source evidence, planned fix]

## Part C: Data — 25 private universities

See universities.csv and PART_C_SOURCE_NOTES.md. The current spreadsheet is a preliminary screening list. Some entries have stronger public evidence than others, so its scores must be treated as provisional. The scoring dimensions are:

- AI and Data Science programmes: 30 points
- AI labs, compute and research infrastructure: 25 points
- Industry collaboration and applied projects: 20 points
- Digital learning and campus technology: 15 points
- Public evidence and transparency: 10 points

Before submitting, verify each university's current programme and facilities from its official pages, record the access date, and document the evidence supporting every score. Do not present a provisional score as an audited national ranking.

### Why the top five scored highest in this evidence-based first pass

1. **Mahindra University (85/100):** It publishes a dedicated Centre for AI and Supercomputing, NVIDIA high-performance compute, and a collaboration with UC San Diego. This gives it evidence across AI education, compute and collaboration.
2. **Karunya Institute of Technology and Sciences (85/100):** It lists a B.Tech in AI and Data Science and dedicated Microsoft and NVIDIA centres for AI/data science.
3. **Graphic Era (85/100):** It publishes an AI and High-Performance Computing Centre built with NVIDIA, including DGX B200 infrastructure, and AI/Data Science specialisations.
4. **SRM University-AP (80/100):** It has a dedicated AI Technology Institute with AI degree pathways and research, and a university brochure describes collaboration with Carnegie Mellon University.
5. **Chitkara University (75/100):** It publishes an AI Centre of Excellence laboratory and describes Microsoft Azure support for AI-related work. Chandigarh University also scores 75; its Intel India/IndiaAI Data Lab announcement is another strong public signal.

**Scoring limitation:** The scores are provisional evidence scores, not a definitive ranking of university quality. Digital-campus technology received zero wherever a specific, verifiable public source was not collected in this pass. A zero therefore means “not evidenced in this research pass”, not “the university has no such capability”. The list must be checked and refined before submission.

## Part D: Pitch

The three-minute pitch is in PITCH_SCRIPT.md. It is tailored to the public positioning of REDUCATE.AI and PLANTO.AI:

- REDUCATE.AI describes a broader education ecosystem for schools, universities and corporate learning, including AI assistants, assessments, virtual labs and learner progress tools.
- PLANTO.AI describes AI-enabled Centres of Excellence combining infrastructure, tools, mentorship and hands-on AI learning.

CampusAI is positioned as a small complementary demonstrator: a local, source-grounded assistant for approved academic documents. It is not described as a replacement for either company's platform. See PRODUCT_FIT.md for the research and possible pilot.

## Tools used

Python, Streamlit, Ollama, Qwen2.5 1.5B, PyMuPDF, scikit-learn, Requests, psutil and pytest.

## Week-one plan

1. Improve retrieval and add OCR for scanned PDFs.
2. Add document access controls and an approved document library.
3. Run a supervised pilot with a small set of non-sensitive academic documents.
4. Add a review dashboard for correctness, response time, abstention and user feedback.

## Final checks

- [ ] Confirm the PDF has at least 40 pages.
- [ ] Verify all 20 answerable reference answers against the PDF.
- [ ] Run both experiments on the same laptop and same question set.
- [ ] Manually review all 25 model responses.
- [ ] Document the three worst failures.
- [ ] Verify all 25 university entries and their evidence.
- [ ] Record the three-minute demo video.
- [ ] Add the video link and final measured results.
