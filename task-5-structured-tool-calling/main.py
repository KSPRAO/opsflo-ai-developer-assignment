import argparse
import json
from pathlib import Path
from dotenv import load_dotenv
from llm_handler import run_tool_calling_query

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")
load_dotenv(BASE_DIR / ".env")


def main() -> None:
    parser = argparse.ArgumentParser(description="Structured Tool Calling & Function Execution (CLI)")
    parser.add_argument("--query", type=str, help="User query to route through LLM tool calling")
    args = parser.parse_args()

    try:
        query = args.query if args.query is not None else input("Enter your request: ")
        result = run_tool_calling_query(query)
        print(json.dumps(result, indent=2))
    except Exception as exc:
        print(json.dumps({"status": "error", "error": str(exc)}, indent=2))


if __name__ == "__main__":
    main()