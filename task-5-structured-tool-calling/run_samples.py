import json
from pathlib import Path
from dotenv import load_dotenv
from executor import execute_tool
from llm_handler import run_tool_calling_query
from logger import append_execution_log, reset_logs

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR.parent / ".env")
load_dotenv(BASE_DIR / ".env")


def main() -> None:
    inputs_path = BASE_DIR / "sample_inputs" / "test_queries.json"
    outputs_path = BASE_DIR / "sample_outputs" / "sample_output.json"

    reset_logs()
    suite = json.loads(inputs_path.read_text(encoding="utf-8"))

    llm_results = []
    for item in suite["llm_scenarios"]:
        result = run_tool_calling_query(item["query"])
        llm_results.append({"scenario": item["scenario"], **result})

    guardrail_results = []
    for item in suite["direct_executor_guardrail_tests"]:
        exec_result = execute_tool(item["tool_name"], item["arguments"])
        append_execution_log(
            user_query=f"[Direct Executor Test] {item['scenario']}",
            selected_tool=item["tool_name"],
            arguments=item["arguments"],
            status=exec_result["status"],
            final_result=exec_result,
            final_response="Blocked by executor validation layer.",
        )
        guardrail_results.append(
            {
                "scenario": item["scenario"],
                "tool_name": item["tool_name"],
                "arguments": item["arguments"],
                "execution_result": exec_result,
            }
        )

    payload = {
        "llm_scenarios": llm_results,
        "direct_executor_guardrail_tests": guardrail_results,
    }

    outputs_path.parent.mkdir(parents=True, exist_ok=True)
    outputs_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()