# Design Trade-Offs

## Task 1 – Intelligent Maintenance Agent

| Decision | Alternative Considered | Why I Chose It | Trade-Off |
| :--- | :--- | :--- | :--- |
| **LLM-based classification (Groq JSON Mode)** | Keyword-based or regex rules | Maintenance complaints can be written in different ways. Using an LLM makes it easier to understand the complaint and identify the issue, even when the wording is not straightforward. | It depends on an external API, so there may be some delay and API usage costs. |
| **Pydantic `Literal` validation** | Using the LLM's raw JSON output | I used Pydantic to make sure the category and priority always match the allowed values before saving the result to the database. | If the LLM returns an unexpected value, validation fails and the response needs to be handled. |
| **SQLite (`sqlite3`)** | PostgreSQL or MySQL | SQLite comes with Python, so there is no need to install or configure a separate database server. It also makes it easy to check the stored complaints. | It may not be the best choice for applications with many users accessing and updating the database at the same time. |
| **CLI and batch sample runner** | FastAPI with a web frontend | I chose a command-line interface to keep the project simple and focus more on classification, validation, and database operations. | Users need to run the application through the terminal instead of using a web interface. |

## Task 5 – Structured Tool Calling & Function Execution

| Decision | Alternative Considered | Why I Chose It | Trade-Off |
| :--- | :--- | :--- | :--- |
| **Direct Groq SDK tool calling** | LangChain AgentExecutor | I used the Groq SDK directly because it gives me better control over how the model selects functions, passes arguments, and handles the results. It also keeps the project lightweight. | It does not provide as many ready-made features for things like retries, memory, and complex workflows. |
| **Explicit `TOOL_REGISTRY` dictionary** | Dynamic function execution using `eval()` | I used a dictionary to keep track of the available functions. This makes it easier to control which functions can be executed and prevents unknown functions from running. | Whenever a new function is added, it also needs to be registered in the dictionary. |
| **Two-level input validation** | Depending only on LLM instructions | I used both prompt instructions and Pydantic validation. The prompt guides the model, while Pydantic checks the arguments again before a function is executed. | Each function needs its own validation schema, which adds a little extra code. |
| **Extractive `generate_summary` function** | Calling another LLM to generate summaries | I chose a simple Python-based approach because it avoids another API call and makes the result faster and more predictable. | The summary uses important parts of the original text rather than completely rewriting it in a new way. |
| **JSON file logging (`execution_logs.json`)** | ELK, CloudWatch, or a database | I used a JSON file because it is simple to maintain and makes it easy to check the function calls, results, and errors. | It is suitable for this project, but handling logs this way may become difficult when multiple processes write to the file at the same time. |