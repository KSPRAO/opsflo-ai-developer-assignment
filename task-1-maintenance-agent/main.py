import argparse
import json
from pathlib import Path
from dotenv import load_dotenv
from classifier import classify_complaint
from database import insert_complaint, list_complaints

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")
load_dotenv(BASE_DIR / ".env")


def process_complaint(complaint: str) -> dict:
    analysis = classify_complaint(complaint)
    row_id = insert_complaint(analysis)
    return {"id": row_id, **analysis.model_dump()}


def main() -> None:
    parser = argparse.ArgumentParser(description="Intelligent Maintenance Agent (CLI)")
    parser.add_argument("--complaint", type=str, help="Single maintenance complaint to classify and store")
    parser.add_argument("--list", action="store_true", help="Display all complaints stored in SQLite")
    args = parser.parse_args()

    if args.list:
        print(json.dumps(list_complaints(), indent=2))
        return

    try:
        complaint = args.complaint if args.complaint is not None else input("Enter maintenance complaint: ")
        output = process_complaint(complaint)
        print(json.dumps(output, indent=2))
    except Exception as exc:
        error_payload = {"status": "error", "error": str(exc)}
        print(json.dumps(error_payload, indent=2))


if __name__ == "__main__":
    main()