import json
import os
from typing import Any, Dict, List
from groq import Groq
from executor import execute_tool
from logger import append_execution_log
from schemas import TOOL_DEFINITIONS

SYSTEM_PROMPT = """You are an industrial maintenance assistant with access to structured tools.

Rules:
1. Call a tool ONLY when the user's request directly matches one of the available tools.
2. If required numeric arguments are missing from the user's request, do NOT invent values—ask the user for the missing information instead of calling the tool.
3. If the user's question is unrelated to downtime calculation, repair cost estimation, or maintenance report summarization, answer directly without calling any tool.
4. Never fabricate calculation results; rely on tool outputs."""


def run_tool_calling_query(user_query: str) -> Dict[str, Any]:
    cleaned_query = user_query.strip()
    if not cleaned_query:
        result = {"status": "error", "error": "User query cannot be empty."}
        append_execution_log(
            user_query=user_query,
            selected_tool=None,
            arguments=None,
            status="rejected",
            final_result=result,
            final_response="Please provide a non-empty query.",
        )
        return result

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is missing. Set it in your .env file.")

    model = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")
    client = Groq(api_key=api_key)

    messages: List[Dict[str, Any]] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": cleaned_query},
    ]

    first_response = client.chat.completions.create(
        model=model,
        temperature=0,
        reasoning_effort="low",
        max_completion_tokens=1024,
        tools=TOOL_DEFINITIONS,
        tool_choice="auto",
        messages=messages,
    )

    assistant_msg = first_response.choices[0].message
    tool_calls = assistant_msg.tool_calls or []

    # Case 1: LLM chose not to call a tool (unrelated query or missing info)
    if not tool_calls:
        direct_text = (assistant_msg.content or "").strip()
        output = {
            "user_query": cleaned_query,
            "selected_tool": None,
            "arguments": None,
            "status": "no_tool_called",
            "tool_execution": None,
            "final_response": direct_text,
        }
        append_execution_log(
            user_query=cleaned_query,
            selected_tool=None,
            arguments=None,
            status="no_tool_called",
            final_result=None,
            final_response=direct_text,
        )
        return output

    # Case 2: LLM selected one (or more) tool calls — process the primary call
    tool_call = tool_calls[0]
    tool_name = tool_call.function.name
    raw_args = tool_call.function.arguments or "{}"

    try:
        parsed_args = json.loads(raw_args)
    except json.JSONDecodeError as exc:
        exec_result = {
            "tool_name": tool_name,
            "status": "error",
            "error_type": "invalid_json_arguments",
            "error": str(exc),
        }
        append_execution_log(
            user_query=cleaned_query,
            selected_tool=tool_name,
            arguments={"raw": raw_args},
            status="error",
            final_result=exec_result,
            final_response="Failed to parse tool arguments returned by the model.",
        )
        return {
            "user_query": cleaned_query,
            "selected_tool": tool_name,
            "arguments": raw_args,
            "status": "error",
            "tool_execution": exec_result,
            "final_response": "Failed to parse tool arguments returned by the model.",
        }

    exec_result = execute_tool(tool_name, parsed_args)

    # Complete the tool-calling cycle so the LLM produces a clear user-facing response
    messages.append(
        {
            "role": "assistant",
            "content": assistant_msg.content or "",
            "tool_calls": [
                {
                    "id": tool_call.id,
                    "type": "function",
                    "function": {
                        "name": tool_name,
                        "arguments": raw_args,
                    },
                }
            ],
        }
    )
    messages.append(
        {
            "role": "tool",
            "tool_call_id": tool_call.id,
            "name": tool_name,
            "content": json.dumps(exec_result),
        }
    )

    second_response = client.chat.completions.create(
        model=model,
        temperature=0,
        reasoning_effort="low",
        max_completion_tokens=1024,
        messages=messages,
    )
    final_response = (second_response.choices[0].message.content or "").strip()

    append_execution_log(
        user_query=cleaned_query,
        selected_tool=tool_name,
        arguments=parsed_args,
        status=exec_result["status"],
        final_result=exec_result,
        final_response=final_response,
    )

    return {
        "user_query": cleaned_query,
        "selected_tool": tool_name,
        "arguments": parsed_args,
        "status": exec_result["status"],
        "tool_execution": exec_result,
        "final_response": final_response,
    }