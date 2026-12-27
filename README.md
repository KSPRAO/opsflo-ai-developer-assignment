#### 6. `README.md` (Root)

```markdown
# OpsFlo AI Developer Intern – Technical Assessment

## Overview
This repository contains my implementation of the **OpsFlo AI Developer Intern Technical Assessment**, completing one task from Group 1 and one task from Group 2 with modular Python code, strict Pydantic validation, reproducible sample runs, and architecture/engineering documentation.

## Selected Tasks
- **Group 1 – Task 1:** Intelligent Maintenance Agent (Agentic AI + SQL) (`task-1-maintenance-agent/`)
- **Group 2 – Task 5:** Structured Tool Calling & Function Execution (`task-5-structured-tool-calling/`)

## Technologies Used
- **Language:** Python 3.9+
- **LLM API:** Groq Python SDK (`openai/gpt-oss-120b`)
- **Validation:** Pydantic v2
- **Database:** SQLite (`sqlite3`)
- **Configuration:** `python-dotenv`

## Project Structure
```text
opsflo-ai-developer-assignment/
├── task-1-maintenance-agent/
│   ├── main.py
│   ├── classifier.py
│   ├── database.py
│   ├── prompt.py
│   ├── models.py
│   ├── run_samples.py
│   ├── requirements.txt
│   ├── sample_inputs/complaints.json
│   ├── sample_outputs/sample_output.json
│   └── README.md
├── task-5-structured-tool-calling/
│   ├── main.py
│   ├── functions.py
│   ├── schemas.py
│   ├── executor.py
│   ├── llm_handler.py
│   ├── logger.py
│   ├── run_samples.py
│   ├── requirements.txt
│   ├── logs/execution_logs.json
│   ├── sample_inputs/test_queries.json
│   ├── sample_outputs/sample_output.json
│   └── README.md
├── documentation/
│   ├── architecture.md
│   ├── assumptions.md
│   ├── tradeoffs.md
│   └── production_improvements.md
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md