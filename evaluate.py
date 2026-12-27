import argparse
import json
import os
import time
from pathlib import Path

import psutil
from retrieval import extract_pages, make_chunks, LocalRetriever
from llm import answer_question, check_ollama
from config import MODEL

def main():
    parser = argparse.ArgumentParser(description="Run the 25-question CampusAI evaluation.")
    parser.add_argument("--pdf", default="data/source.pdf")
    parser.add_argument("--questions", default="data/questions.json")
    parser.add_argument("--output", default="results/evaluation.json")
    args = parser.parse_args()

    if not Path(args.pdf).is_file():
        raise SystemExit("Missing PDF. Put your selected public 40+ page PDF at data/source.pdf.")
    questions = json.loads(Path(args.questions).read_text(encoding="utf-8"))
    if len(questions) != 25:
        raise SystemExit("The assignment requires exactly 25 questions.")
    for item in questions:
        if item.get("answerable") and not item.get("reference_answer", "").strip():
            raise SystemExit("Add a verified reference_answer for answerable question ID " + str(item.get("id")) + ".")
    status = check_ollama()
    if not status["ok"] or MODEL not in status["models"]:
        raise SystemExit("Ollama/model unavailable. Start Ollama and run: ollama pull " + MODEL)

    pages = extract_pages(args.pdf)
    if len(pages) == 0:
        raise SystemExit("No selectable PDF text found. OCR is not included.")
    retriever = LocalRetriever(make_chunks(pages))
    process = psutil.Process(os.getpid())
    rows, durations, rss_values = [], [], []

    for item in questions:
        started = time.perf_counter()
        passages = retriever.search(item["question"])
        prediction = answer_question(item["question"], passages)
        elapsed = time.perf_counter() - started
        rss_mb = process.memory_info().rss / (1024 * 1024)
        durations.append(elapsed)
        rss_values.append(rss_mb)
        row = {
            "id": item["id"],
            "difficulty": item["difficulty"],
            "question": item["question"],
            "reference_answer": item.get("reference_answer", ""),
            "model_answer": prediction,
            "response_time_seconds": round(elapsed, 3),
            "python_process_rss_mb": round(rss_mb, 1),
            "retrieved_pages": sorted(set(p["page"] for p in passages)),
            "manual_correctness": None,
            "manual_hallucination": None,
            "review_notes": ""
        }
        rows.append(row)
        print("Question " + str(item["id"]) + "/25 completed in " + str(round(elapsed, 2)) + "s")

    output = {
        "model": MODEL,
        "pdf": args.pdf,
        "pages_with_text": len(pages),
        "questions_tested": len(rows),
        "average_response_time_seconds": round(sum(durations) / len(durations), 3),
        "average_python_process_rss_mb": round(sum(rss_values) / len(rss_values), 1),
        "memory_note": "This is Python process RSS. Ollama runs separately; measure its process separately for total system memory.",
        "accuracy_note": "Manual grading is intentionally left blank. Review each answer against the PDF and fill manual_correctness with true or false.",
        "hallucination_note": "For the five unanswerable questions, set manual_hallucination to true if the answer asserts unsupported facts instead of abstaining.",
        "results": rows
    }
    target = Path(args.output)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(output, indent=2, ensure_ascii=False), encoding="utf-8")
    print("Saved results to " + str(target))
    print("Average response time: " + str(output["average_response_time_seconds"]) + " seconds")
    print("Average Python RSS: " + str(output["average_python_process_rss_mb"]) + " MB")
    print("Accuracy is not calculated until manual grading is complete.")

if __name__ == "__main__":
    main()
