# Task 5 – Structured Tool Calling & Function Execution

## Overview
A structured LLM tool-calling pipeline where Groq selects among three industrial maintenance Python functions (`calculate_downtime`, `estimate_repair_cost`, `generate_summary`), arguments are strictly validated with Pydantic before execution, results are returned cleanly to the LLM for final synthesis, and every decision and execution is logged to JSON.

## Architecture
User Query -> Groq Tool Calling (`tool_choice="auto"`) -> Argument Extraction -> Pydantic Schema Validation -> Safe Registry Executor -> Structured Output + Final LLM Response -> JSON Execution Log

## Tools Implemented
1. `calculate_downtime(hours, cost_per_hour)` – Computes total downtime cost (`hours >= 0`, `cost_per_hour >= 0`).
2. `estimate_repair_cost(parts_cost, labor_cost)` – Computes total repair cost (`parts_cost >= 0`, `labor_cost >= 0`).
3. `generate_summary(report_text, max_sentences=2)` – Extractive summary of maintenance reports (`min_length=10`).

## Setup & Run
1. Activate the virtual environment and install dependencies:
   ```bash
   pip install -r requirements.txt