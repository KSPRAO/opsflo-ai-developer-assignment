from typing import Any, Dict, List
from pydantic import BaseModel, ConfigDict, Field


class DowntimeInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    hours: float = Field(..., ge=0, description="Total equipment downtime in hours (must be >= 0)")
    cost_per_hour: float = Field(..., ge=0, description="Downtime cost per hour in INR (must be >= 0)")


class RepairCostInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    parts_cost: float = Field(..., ge=0, description="Cost of replacement parts in INR (must be >= 0)")
    labor_cost: float = Field(..., ge=0, description="Technician labor cost in INR (must be >= 0)")


class SummaryInput(BaseModel):
    model_config = ConfigDict(extra="forbid")
    report_text: str = Field(..., min_length=10, description="Maintenance report text to summarize")
    max_sentences: int = Field(default=2, ge=1, le=5, description="Maximum sentences in summary (1 to 5)")


TOOL_DEFINITIONS: List[Dict[str, Any]] = [
    {
        "type": "function",
        "function": {
            "name": "calculate_downtime",
            "description": "Calculate total equipment downtime cost given downtime hours and hourly cost.",
            "parameters": {
                "type": "object",
                "properties": {
                    "hours": {
                        "type": "number",
                        "description": "Number of downtime hours.",
                    },
                    "cost_per_hour": {
                        "type": "number",
                        "description": "Cost per hour of downtime in INR.",
                    },
                },
                "required": ["hours", "cost_per_hour"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "estimate_repair_cost",
            "description": "Estimate total maintenance repair cost by summing parts cost and labor cost.",
            "parameters": {
                "type": "object",
                "properties": {
                    "parts_cost": {
                        "type": "number",
                        "description": "Cost of replacement parts in INR.",
                    },
                    "labor_cost": {
                        "type": "number",
                        "description": "Cost of labor in INR.",
                    },
                },
                "required": ["parts_cost", "labor_cost"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "generate_summary",
            "description": "Generate a concise summary of a maintenance report.",
            "parameters": {
                "type": "object",
                "properties": {
                    "report_text": {
                        "type": "string",
                        "description": "Full text of the maintenance report.",
                    },
                    "max_sentences": {
                        "type": "integer",
                        "description": "Maximum number of sentences to include in the summary (1-5).",
                    },
                },
                "required": ["report_text"],
            },
        },
    },
]