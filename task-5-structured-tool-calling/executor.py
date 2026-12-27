from typing import Any, Callable, Dict, Tuple, Type
from pydantic import BaseModel, ValidationError
from functions import calculate_downtime, estimate_repair_cost, generate_summary
from schemas import DowntimeInput, RepairCostInput, SummaryInput

TOOL_REGISTRY: Dict[str, Tuple[Callable[..., Dict[str, Any]], Type[BaseModel]]] = {
    "calculate_downtime": (calculate_downtime, DowntimeInput),
    "estimate_repair_cost": (estimate_repair_cost, RepairCostInput),
    "generate_summary": (generate_summary, SummaryInput),
}


def execute_tool(tool_name: str, arguments: Any) -> Dict[str, Any]:
    if tool_name not in TOOL_REGISTRY:
        return {
            "tool_name": tool_name,
            "status": "error",
            "error_type": "unknown_tool",
            "error": f"Tool '{tool_name}' is not registered. Allowed tools: {list(TOOL_REGISTRY.keys())}",
        }

    if not isinstance(arguments, dict):
        return {
            "tool_name": tool_name,
            "status": "error",
            "error_type": "invalid_arguments",
            "error": "Tool arguments must be a JSON object.",
        }

    func, schema = TOOL_REGISTRY[tool_name]

    try:
        validated = schema.model_validate(arguments)
    except ValidationError as exc:
        errors = [
            {"field": ".".join(str(loc) for loc in err["loc"]), "message": err["msg"]}
            for err in exc.errors()
        ]
        return {
            "tool_name": tool_name,
            "status": "validation_error",
            "error_type": "schema_validation_failed",
            "errors": errors,
        }

    result = func(**validated.model_dump())
    return {
        "tool_name": tool_name,
        "status": "success",
        "validated_arguments": validated.model_dump(),
        "result": result,
    }