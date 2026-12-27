# Assumptions

## Task 1 – Intelligent Maintenance Agent (Agentic AI + SQL)

- **Fixed categories and priorities:** Each maintenance complaint is classified into one of four categories: `Electrical`, `Mechanical`, `Sensor`, or `Unknown`. It is also assigned one of three priority levels: `Low`, `Medium`, or `High`.
- **Handling unclear complaints:** If a complaint does not provide enough information to identify the issue, it is classified as `Unknown` instead of making assumptions. For example, "Something is wrong with the machine."
- **Input requirements:** Users should enter their complaints in English. Empty inputs or inputs containing only spaces are rejected before sending them to the LLM.
- **Database:** SQLite is used to store maintenance complaints locally in `database/maintenance.db`. It is suitable for this project and does not require setting up a separate database server.
- **LLM configuration:** The project uses Groq's `openai/gpt-oss-120b` model. The API key is stored in the `.env` file, and the temperature is set to `0` to make the classification more consistent.

## Task 5 – Structured Tool Calling & Function Execution

- **Role of the LLM and Python:** The LLM identifies which function needs to be called and extracts the required arguments. Python handles the actual calculations and text processing.
- **Input validation:** Pydantic is used to check the inputs before executing any function. Extra fields are not allowed, numeric values must be zero or greater, and text inputs cannot be empty.
- **Handling invalid or missing inputs:** If the user does not provide all the required values or enters invalid values, the system should ask for the missing or correct information instead of making up values. The executor also validates the inputs before running a function.
- **Currency and units:** All cost-related calculations use Indian Rupees (INR), and downtime is measured in hours.
- **Execution logs:** The project records user queries, selected functions, execution results, validation errors, and cases where no function is called in `logs/execution_logs.json`. API keys and other sensitive information are not included in the logs.