import re
from typing import Any, Dict


def calculate_downtime(hours: float, cost_per_hour: float) -> Dict[str, Any]:
    total_cost = round(hours * cost_per_hour, 2)
    return {
        "hours": hours,
        "cost_per_hour": cost_per_hour,
        "total_cost": total_cost,
        "currency": "INR",
    }


def estimate_repair_cost(parts_cost: float, labor_cost: float) -> Dict[str, Any]:
    total_repair_cost = round(parts_cost + labor_cost, 2)
    return {
        "parts_cost": parts_cost,
        "labor_cost": labor_cost,
        "total_repair_cost": total_repair_cost,
        "currency": "INR",
    }


def generate_summary(report_text: str, max_sentences: int = 2) -> Dict[str, Any]:
    cleaned = re.sub(r"\s+", " ", report_text).strip()
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", cleaned) if s.strip()]

    if len(sentences) <= max_sentences:
        summary = " ".join(sentences)
    else:
        keywords = (
            "failed", "failure", "overheating", "replaced", "repaired",
            "hazard", "stopped", "downtime", "cost", "recommended", "inspect",
        )
        scored = []
        for idx, sentence in enumerate(sentences):
            lower = sentence.lower()
            score = sum(1 for kw in keywords if kw in lower)
            if idx == 0:
                score += 1  # prioritize opening context sentence
            scored.append((score, idx, sentence))

        top = sorted(scored, key=lambda item: (-item[0], item[1]))[:max_sentences]
        top_ordered = sorted(top, key=lambda item: item[1])
        summary = " ".join(item[2] for item in top_ordered)

    return {
        "summary": summary,
        "original_word_count": len(cleaned.split()),
        "summary_word_count": len(summary.split()),
    }