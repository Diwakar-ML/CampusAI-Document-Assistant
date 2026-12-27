# CampusAI — Three-minute product pitch

## 0:00–0:25 | Opening
Good morning. I built CampusAI, a small on-device document assistant for universities. Universities work with large amounts of academic information: curriculum documents, course regulations, policies and student handbooks. Finding one specific answer can take time, and a normal chatbot may not show the exact source behind its answer.

## 0:25–0:55 | What I built
CampusAI lets a user upload a public PDF and ask questions in normal language. It searches the document, sends only the selected passages to a small language model running locally, and displays the page references and source text used for the answer.

## 0:55–1:35 | Live demonstration
[Show the uploaded syllabus and its page count. Ask: “Which subjects are listed in Semester V?” Show the answer and open the evidence passages. Then ask an unanswerable question, such as: “What was the highest placement package last year?” Show whether the assistant correctly says that the document does not provide that information.]

## 1:35–2:10 | Why it matters to REDUCATE.AI and PLANTO.AI
REDUCATE.AI describes a broader education ecosystem with AI learning tools, virtual labs, assessments, learner progress and AI assistants. PLANTO.AI describes AI-enabled Centres of Excellence with infrastructure, tools, mentorship and hands-on learning. CampusAI is not a replacement for those products. It is a focused, testable example of a document knowledge assistant that could be demonstrated in a campus AI lab or used as a complementary module for approved academic documents.

## 2:10–2:40 | Why on-device AI
The model runs on the institution's computer through Ollama, rather than sending document text to a paid hosted model API. This can reduce external data sharing and recurring API charges. It does not automatically make a deployment secure: the institution still needs device controls, access permissions, approved documents and human review.

## 2:40–2:55 | Evaluation
I prepared 25 questions: 10 easy, 10 hard and 5 unanswerable. I measured response time and Python-process memory, and I manually reviewed answers for correctness and unsupported claims. [Insert the actual baseline and second-run measurements after completing both runs.]

## 2:55–3:00 | Closing
CampusAI is a practical starting point for private, evidence-based document assistance. Thank you.
