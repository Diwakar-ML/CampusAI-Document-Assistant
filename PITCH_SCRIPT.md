# 3-minute CampusAI pitch

**0:00–0:25 — Opening**

Good morning. I am presenting CampusAI, a private document assistant designed for universities. Students and staff often need quick answers from large documents such as academic regulations, curriculum books, examination rules and policy files. Finding one small detail can take a lot of time.

**0:25–0:55 — The problem**

A normal chatbot may send information to an external service, and it may give an answer without showing where that answer came from. For universities, this creates concerns about privacy, control and trust. CampusAI takes a different approach.

**0:55–1:35 — The solution and demo**

CampusAI runs on the user's own laptop using a small open-source language model. I upload a public university PDF, ask a question, and the system searches the document before generating an answer. It also displays the page number and the passage used. If the document does not contain the answer, it is instructed to say that the information is not available.

[DEMO: upload the PDF, ask one simple question, show the answer and its page evidence, then ask one question that is not covered.]

**1:35–2:10 — Why on-device AI matters**

On-device AI means the document can stay on the university's computer instead of being sent to a paid cloud AI service. This can reduce data exposure, give the institution more control, and avoid per-question API charges. It can also work without a continuous internet connection after the model is installed. The trade-off is that a small local model may be slower or less capable than a large cloud model, so it must be tested carefully.

**2:10–2:40 — Measurement**

I prepared 25 test questions: 10 easy, 10 difficult and 5 questions that cannot be answered from the document. I measured response time, process memory and answer correctness. I also changed one retrieval setting and ran the same test again. [Insert actual measured results from the evaluation files. Do not read placeholder values.]

**2:40–3:00 — Closing**

CampusAI is a starting point for a university-controlled knowledge assistant. My next step would be to improve document parsing, add more robust evaluation, and test it with approved university documents. Thank you.
