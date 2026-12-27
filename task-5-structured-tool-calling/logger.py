import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

DEFAULT_LOG_PATH = Path(__file__).resolve().parent / "logs" / "execution_logs.json"


def reset_logs(log_path: Path = DEFAULT_LOG_PATH) -> None:
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text("[]", encoding="utf-8")


def append_execution_log(
    user_query: str,
    selected_tool: Optional[str],
    arguments: Optional[Dict[str, Any]],
    status: str,
    final_result: Any,
    final_response: Optional[str] = None,
    log_path: Path = DEFAULT_LOG_PATH,
) -> Dict[str, Any]:
    log_path.parent.mkdir(parents=True, exist_ok=True)

    existing: List[Dict[str, Any]] = []
    if log_path.exists():
        try:
            content = log_path.read_text(encoding="utf-8").strip()
            if content:
                existing = json.loads(content)
        except json.JSONDecodeError:
            existing = []

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "user_query": user_query,
        "selected_tool": selected_tool,
        "arguments": arguments,
        "status": status,
        "final_result": final_result,
        "final_response": final_response,
    }

    existing.append(entry)
    log_path.write_text(json.dumps(existing, indent=2), encoding="utf-8")
    return entry