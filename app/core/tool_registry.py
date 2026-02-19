from app.core.executor import run_command
from app.core.github_tool import analyze_github_repo


def execute_tool(tool_name: str, tool_input: str = "") -> str:

    if tool_name == "python_version":
        return run_command("python --version")

    if tool_name == "memory_usage":
        return run_command("free -h")

    if tool_name == "github_analyze":
        return analyze_github_repo(tool_input)

    return "❌ Bu tool'a izin verilmiyor."
