# System Architecture

## Task 1 – Intelligent Maintenance Agent (Agentic AI + SQL)

```mermaid
flowchart LR
    A[User / CLI / Batch Input] --> B[Input Validation]
    B --> C[Groq LLM Classifier\nJSON Mode, temp=0]
    C --> D[Pydantic Schema Validation\n4 Categories x 3 Priorities]
    D --> E[Structured JSON Output]
    D --> F[(SQLite Database\nmaintenance_complaints)]
    F --> G[Query & Verification\n--list / sample_output.json]