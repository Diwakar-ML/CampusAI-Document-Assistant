# Internship Assignment — CampusAI

## Part A: Build
I built CampusAI, a document question-answering assistant that runs on my laptop. I selected Qwen2.5 1.5B Instruct because it is below the four-billion-parameter limit and can be run locally through Ollama. The app uses Streamlit for the interface, PyMuPDF to read the PDF, and TF-IDF to find relevant passages.

The user uploads one public document of at least 40 pages. The app extracts text page by page, divides it into smaller passages, retrieves relevant passages for each question, and sends those passages to the local model. The answer includes page references and the evidence passages.

**Document used:** [Write exact title, publisher, URL, page count and access date after selecting the PDF.]

## Part B: Measure
I wrote 25 questions: 10 easy, 10 hard and 5 questions whose answers are not in the document. I used the same document and question set for both runs.

**Important:** Fill this section only after running `evaluate.py` twice. Do not use estimated or made-up values.

| Metric | Baseline | After one change |
|---|---:|---:|
| Accuracy | [actual %] | [actual %] |
| Average response time | [actual seconds] | [actual seconds] |
| Average process memory | [actual MB] | [actual MB] |
| Unsupported-question failures | [actual count / 5] | [actual count / 5] |

**One change made:** [Example: changed TOP_K from 4 to 6. Change only this one setting.]

**Three worst failures**
1. [Question ID, what went wrong, evidence]
2. [Question ID, what went wrong, evidence]
3. [Question ID, what went wrong, evidence]

**Next improvements:** improve PDF table extraction, test a semantic retriever, and add a stricter answer-verification step.

## Part C: Data
See `universities.csv`. The shortlist is a desk-research screening list, not an official ranking. Scores should be updated only after checking the official university pages and recording the source and access date. The criteria are:
- AI and data science programmes (30 points)
- AI labs, compute and research infrastructure (25 points)
- Industry collaboration and applied projects (20 points)
- Digital learning and campus technology (15 points)
- Public evidence and transparency (10 points)

### Why these five are at the top of the initial shortlist

1. **Dayananda Sagar University:** Its official AI Factory page describes an NVIDIA-powered setup, an AI Maker Space, AI and robotics facilities, and other specialist centres.
2. **Mahindra University:** Its Centre for AI and Supercomputing describes NVIDIA high-performance computing, research and teaching access, and work across trustworthy AI, data science and applied research.
3. **Amrita Vishwa Vidyapeetham:** It lists a dedicated B.Tech in AI and Data Science across several campuses. Its research pages also describe GPU-enabled computing and an AI/edge-computing lab.
4. **Bennett University:** It has a dedicated School of Artificial Intelligence and lists AI programmes, advanced computing facilities and industry-linked learning.
5. **Chandigarh University:** A June 2026 announcement describes an IndiaAI Data Lab established with Intel, with a focus on AI, data science, student projects and industry-oriented learning.

These are evidence-based reasons for an initial shortlist, not proof that the universities have the five best campuses in India. The scores are screening estimates, not official rankings. Before final submission, open each university's official pages, verify that facilities are currently operational, record the date checked, and update the score sheet. For universities marked “Needs deeper verification”, do not treat the current score as final.

## Part D: Pitch
See `PITCH_SCRIPT.md`.

## Tools and time spent
- Python, Streamlit, Ollama, Qwen2.5 1.5B, PyMuPDF, scikit-learn, psutil.
- Time spent: [enter actual hours].
- Week-one plan: improve retrieval, add scanned-PDF OCR, build a small admin document library, and add an evaluation dashboard.
