# Production Improvements

## Task 1 – Intelligent Maintenance Agent
- **Database upgrade:** Migrate from SQLite to PostgreSQL with connection pooling, schema migrations (Alembic), and indexed queries on `category`, `priority`, and `created_at`.
- **Service API & authentication:** Expose the triage pipeline behind FastAPI with JWT/OAuth2 authentication, role-based access control, and rate limiting.
- **Resilience & fallbacks:** Add exponential-backoff retries for transient LLM errors, structured schema-repair retries if validation fails, and a deterministic keyword fallback during API outages.
- **Human-in-the-loop escalation:** Route `High` priority complaints (safety hazards, stopped equipment) directly to plant supervisors via Slack/PagerDuty/email while flagging `Unknown` tickets for manual triage.
- **Observability & evaluation:** Track latency, token usage, and classification drift against a labeled golden dataset of historical plant tickets.

## Task 5 – Structured Tool Calling & Function Execution
- **Multi-tool & multi-turn support:** Loop over all `tool_calls` in a single LLM turn and enforce a maximum iteration cap to support compound requests (e.g., downtime + repair cost in one query).
- **Automated retry with validation feedback:** When Pydantic rejects arguments returned by the model, feed the structured validation error back to the LLM for one controlled self-correction pass before failing.
- **Centralized structured logging:** Replace local JSON file writes with append-only JSONL or a centralized logging/tracing backend (OpenTelemetry + Datadog/ELK) with PII scrubbing.
- **Permissions & sandboxing:** Enforce per-tool authorization policies, execution timeouts, and audit trails before adding write-capable tools (e.g., creating maintenance work orders).
- **Automated testing & CI:** Add `pytest` unit and mocked-LLM integration tests in GitHub Actions to validate every schema, edge case, and error path on every pull request.