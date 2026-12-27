# CampusAI – 3-minute demo pitch

## 0:00–0:25 | Start

Good morning. I am presenting CampusAI, a small project I built to make academic PDFs easier to search.

Students often need to find one detail in a long syllabus, handbook or set of academic rules. Going through the whole document takes time. A normal chatbot can give an answer quickly, but it may not show where that answer came from. I wanted to work on that problem.

## 0:25–0:55 | What the project does

With CampusAI, a user uploads a PDF and asks a question in everyday language. The app searches the document, sends the useful passages to a small language model running on the laptop, and displays the answer with the page number and source text.

The main point is that the user can check the answer against the original document.

## 0:55–1:35 | Show the demo

[Upload the selected syllabus and show its page count.]

I will ask: “Which subjects are listed in Semester V?”

[Show the answer, then point out the page number and passage used.]

Now I will ask something the syllabus does not tell us, such as: “What was the highest placement package last year?”

[Show the actual response. Explain honestly whether it correctly says the information is not available.]

This second question is important. I do not want the assistant to guess when the document does not contain the answer.

## 1:35–2:10 | Why I looked at REDUCATE.AI and PLANTO.AI

I checked the public websites of REDUCATE.AI and PLANTO.AI to understand their work.

REDUCATE.AI describes learning and assessment tools, virtual labs and AI-based support for education. PLANTO.AI focuses on AI-enabled Centres of Excellence, where people can learn by working with AI tools and infrastructure.

I see CampusAI as a small project that could complement those areas. For example, it could be demonstrated in an AI lab or tested with approved university documents. I am not presenting it as a replacement for either company's existing platform.

## 2:10–2:40 | Why run it on the laptop?

I chose a local model because the document text does not need to be sent to a paid, hosted model API for the basic demo. This can reduce external sharing of data and avoid per-request API charges.

There is an important limitation: running a model locally does not automatically make the whole system secure. A real university deployment would still need user permissions, device security, approved documents and proper testing.

## 2:40–2:55 | How I tested it

I prepared 25 questions: 10 easy, 10 difficult and 5 that should not be answerable from the syllabus. I am comparing two retrieval settings and checking the answers against the document.

[Insert the real accuracy, response time and memory results after completing the tests. Do not read out estimates.]

## 2:55–3:00 | Finish

This is my first version of CampusAI. The next step is to improve retrieval, test it with more users and make document access safer. Thank you.
