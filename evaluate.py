import argparse, json, time, os
from pathlib import Path
import psutil
from retrieval import extract_pages, make_chunks, LocalRetriever
from llm import answer_question

def simple_match(prediction, reference):
    # Transparent lightweight metric: reference keywords found in model answer.
    words = [w.lower().strip(".,:;!?()[]{}") for w in reference.split()]
    words = [w for w in words if len(w) > 3 and w not in {"with", "from", "that", "this", "does", "provide"}]
    if not words:
        return False
    return sum(w in prediction.lower() for w in words) / len(words) >= 0.5

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf", default="data/source.pdf")
    parser.add_argument("--questions", default="data/questions.json")
    parser.add_argument("--output", default="results/evaluation.json")
    args = parser.parse_args()
    if not Path(args.pdf).exists():
        raise SystemExit("Missing data/source.pdf. Add the selected 40+ page public PDF first.")
    questions = json.loads(Path(args.questions).read_text(encoding="utf-8"))
    pages = extract_pages(args.pdf)
    retriever = LocalRetriever(make_chunks(pages))
    process = psutil.Process(os.getpid())
    rows, times, memory = [], [], []
    for q in questions:
        start = time.perf_counter()
        passages = retriever.search(q["question"])
        prediction = answer_question(q["question"], passages)
        elapsed = time.perf_counter() - start
        times.append(elapsed)
        memory.append(process.memory_info().rss / (1024 * 1024))
        if q["answerable"]:
            correct = simple_match(prediction, q["reference_answer"])
        else:
            correct = ("does not provide enough information" in prediction.lower()
                       or "could not find" in prediction.lower())
        rows.append({
            "id": q["id"], "difficulty": q["difficulty"],
            "question": q["question"], "prediction": prediction,
            "reference_answer": q["reference_answer"],
            "correct_by_keyword_check": bool(correct),
            "response_time_seconds": round(elapsed, 3),
            "retrieved_pages": sorted(set(p["page"] for p in passages))
        })
        print(f"{q['id']:02d}/25 {elapsed:.1f}s correct={correct}")
    result = {
        "model": "qwen2.5:1.5b",
        "questions_tested": len(rows),
        "accuracy_percent": round(100 * sum(r["correct_by_keyword_check"] for r in rows) / max(1, len(rows)), 2),
        "average_response_time_seconds": round(sum(times) / max(1, len(times)), 3),
        "average_process_memory_mb": round(sum(memory) / max(1, len(memory)), 1),
        "memory_note": "Python process RSS only; Ollama model memory may run in a separate process and is not included.",
        "hallucination_proxy_count": sum(
            1 for r, q in zip(rows, questions)
            if not q["answerable"] and r["correct_by_keyword_check"] is False
        ),
        "metric_note": "Keyword-based correctness is only a rough proxy. Manually review all 25 answers and label unsupported claims.",
        "results": rows
    }
    out = Path(args.output); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k != "results"}, indent=2))
    print(f"Saved: {out}")

if __name__ == "__main__":
    main()
