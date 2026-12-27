# My Internship Assignment – CampusAI

## Part A: Building the assistant

For this assignment, I built CampusAI, a small assistant that answers questions from a PDF stored on the laptop. I wanted to try a practical use case rather than make a general chatbot.

I used Qwen2.5 1.5B with Ollama so the language model can run locally. PyMuPDF extracts the text and keeps the original page numbers. TF-IDF searches for passages that match the question, and the model uses those passages to prepare an answer. The app then shows the answer along with the source text and page number.

I chose to show the source because I do not want users to accept an answer just because it sounds confident. They should be able to open the cited page and check it themselves.

**Document selected for the demonstration:** Osmania University B.E. CSE (Artificial Intelligence and Data Science) syllabus, hosted on the Methodist College website:

https://methodist.edu.in/web/uploads/files/AI_DS%20%20Syllabus%20for%20Non%20Autonomous%20ALL%20SEMESTERS.pdf

This is an older syllabus covering academic periods around 2020–2025. I will not describe it as the current curriculum. Before the final run, I need to download the PDF, confirm that it has at least 40 pages and save it as `data/source.pdf`.

## Part B: Checking how well it works

I prepared 25 questions for testing: 10 easy questions, 10 harder questions and 5 questions whose answers should not be present in the document. The last group matters because the assistant should be able to say when it cannot find an answer instead of making one up.

I will run the same questions twice. The first run is the baseline. For the second run, I will change only `TOP_K` from 4 to 6 in `config.py`. This will help me see whether retrieving more passages improves the answers or just adds unnecessary context.

**Baseline command:**

```bash
python evaluate.py --pdf data/source.pdf --questions data/questions.json --output results/baseline.json
```

**Second run, after changing TOP_K:**

```bash
python evaluate.py --pdf data/source.pdf --questions data/questions.json --output results/topk6.json
```

The script records response time and memory used by the Python process. Since Ollama runs as a separate process, I also need to measure its memory if I want to report the full memory usage.

I have not filled in the accuracy or hallucination figures because those need a manual check. I will compare every answer with the actual PDF before adding a score.

| What I will measure | Baseline | After changing TOP_K |
|---|---:|---:|
| Correct answers after manual checking | [enter result] | [enter result] |
| Average response time | [enter seconds] | [enter seconds] |
| Python process memory | [enter MB] | [enter MB] |
| Ollama process memory | [enter MB] | [enter MB] |
| Unsupported answers in the 5 unanswerable tests | [enter count] | [enter count] |

### Three failures I need to discuss

I will choose these after reviewing the actual output. I do not want to invent examples before the tests are complete.

1. **Failure 1:** [Question ID, what the assistant answered, what the PDF actually says, and what I would change.]
2. **Failure 2:** [Question ID, what the assistant answered, what the PDF actually says, and what I would change.]
3. **Failure 3:** [Question ID, what the assistant answered, what the PDF actually says, and what I would change.]

## Part C: Comparing 25 private universities

I created a preliminary comparison in `universities.csv`. I used five areas because having an AI course alone does not tell us whether a university is ready to support practical AI work.

| Area | Maximum marks |
|---|---:|
| AI and Data Science programmes | 30 |
| AI labs, computing facilities and research | 25 |
| Industry work and applied projects | 20 |
| Digital learning and campus technology | 15 |
| Public information available to verify the claims | 10 |
| **Total** | **100** |

In this first round of research, Mahindra University, Karunya Institute of Technology and Sciences and Graphic Era received high provisional scores because their public websites describe dedicated AI or high-performance computing facilities. SRM University-AP has a dedicated AI institute, while Chitkara University publishes information about its AI laboratory and Azure support. Chandigarh University is also worth noting because of the publicly announced IndiaAI Data Lab initiative with Intel India.

These scores are a starting point, not a final national ranking. I could not verify every category for every university in this research round. For example, a zero for digital campus technology means I did not find enough evidence to award marks; it does not mean that the university has no such system.

Before submission, I need to revisit the official pages, check that each programme and facility is still active, and add the date on which I checked each source.

## Part D: Pitching the idea

I have prepared a three-minute pitch in `PITCH_SCRIPT.md`. I looked at the public websites of REDUCATE.AI and PLANTO.AI before deciding where CampusAI might fit.

REDUCATE.AI describes education tools such as AI assistants, assessments, virtual labs and learner progress features. PLANTO.AI focuses on AI-enabled Centres of Excellence, with infrastructure, tools and practical learning. I would present CampusAI as a small document-assistant demonstration that could complement this work, not as a replacement for either company's products.

The demo will show a user uploading a syllabus, asking a question and checking the page used for the answer. I will also ask something that the syllabus does not cover, to show how the assistant handles missing information.

## Tools and libraries used

Python, Streamlit, Ollama, Qwen2.5 1.5B, PyMuPDF, scikit-learn, Requests, psutil and pytest.

## What I would work on next

If I had another week, I would focus on these improvements:

1. Add OCR so scanned PDFs can also be searched.
2. Improve retrieval so questions phrased in different ways still find the right passage.
3. Add document permissions before considering use with internal university files.
4. Test the app with a small group and use their feedback to improve the answers.

## Final checklist

- [ ] Download the syllabus and confirm it has at least 40 pages.
- [ ] Check all 20 answerable reference answers against the PDF.
- [ ] Run both tests on the same laptop with the same questions.
- [ ] Review all 25 generated answers.
- [ ] Add actual response-time and memory measurements.
- [ ] Describe the three weakest answers and possible fixes.
- [ ] Recheck the university information and scoring.
- [ ] Record the three-minute demo.
- [ ] Add the demo link and final results.
