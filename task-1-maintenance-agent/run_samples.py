import json
from pathlib import Path
from dotenv import load_dotenv
from classifier import classify_complaint
from database import DEFAULT_DB_PATH, insert_complaint, list_complaints

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")
load_dotenv(BASE_DIR / ".env")


def main() -> None:
    inputs_path = BASE_DIR / "sample_inputs" / "complaints.json"
    outputs_path = BASE_DIR / "sample_outputs" / "sample_output.json"

    # Reset sample DB so re-runs produce clean sequential IDs
    if DEFAULT_DB_PATH.exists():
        DEFAULT_DB_PATH.unlink()

    complaints = json.loads(inputs_path.read_text(encoding="utf-8"))
    run_results = []

    for text in complaints:
        try:
            analysis = classify_complaint(text)
            row_id = insert_complaint(analysis)
            run_results.append(
                {
                    "input": text,
                    "status": "stored",
                    "output": {"id": row_id, **analysis.model_dump()},
                }
            )
        except Exception as exc:
            run_results.append(
                {
                    "input": text,
                    "status": "rejected",
                    "error": str(exc),
                }
            )

    payload = {
        "total_inputs": len(complaints),
        "run_results": run_results,
        "stored_database_rows": list_complaints(),
    }

    outputs_path.parent.mkdir(parents=True, exist_ok=True)
    outputs_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()