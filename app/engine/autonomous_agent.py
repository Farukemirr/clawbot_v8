import asyncio
import json
import subprocess
import datetime
from typing import Dict, Any

from app.engine.autonomous_engineer import autonomous_improve_cycle
from app.core.chat_engine import respond
from app.core.test_engine import run_tests
from app.core.quality_engine import run_coverage, run_lint, run_complexity
from app.engine.policy_engine import validate_shell_command


# --------------------------------------------------
# CONFIG
# --------------------------------------------------

MAX_FAILURES = 5
SLEEP_INTERVAL = 3

QUALITY_THRESHOLD = {
    "coverage": 75,
    "lint": 8,
    "complexity": 15
}


# --------------------------------------------------
# SAFE SHELL EXECUTION
# --------------------------------------------------

def exec_shell(command: str):

    if not command:
        return {"success": False, "error": "Empty command"}

    if not validate_shell_command(command):
        return {"success": False, "error": "Policy violation"}

    try:
        result = subprocess.run(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=20
        )

        return {
            "success": result.returncode == 0,
            "stdout": result.stdout.decode(),
            "stderr": result.stderr.decode()
        }

    except Exception as e:
        return {"success": False, "error": str(e)}


def git_commit(message: str):
    subprocess.run("git add .", shell=True)
    return exec_shell(f'git commit -m "{message}"')


def git_create_branch(iteration: int):
    branch = f"auto/iter_{iteration}_{datetime.datetime.now().strftime('%H%M%S')}"
    subprocess.run(f"git checkout -b {branch}", shell=True)
    return {"success": True, "branch": branch}


def trigger_workflow():
    return exec_shell("git push -u origin HEAD")


# --------------------------------------------------
# TOOL MAP
# --------------------------------------------------

AVAILABLE_TOOLS = {
    "run_tests": lambda args: run_tests(),
    "run_coverage": lambda args: run_coverage(),
    "run_lint": lambda args: run_lint(),
    "run_complexity": lambda args: run_complexity(),
    "exec_shell": lambda args: exec_shell(args.get("command", "")),
    "git_commit": lambda args: git_commit(args.get("message", "auto commit")),
    "git_create_branch": lambda args: git_create_branch(args.get("iteration", 0)),
    "trigger_workflow": lambda args: trigger_workflow(),
}


# --------------------------------------------------
# QUALITY GATE
# --------------------------------------------------

def quality_gate(quality: Dict[str, Any]) -> bool:

    if quality["coverage"] < QUALITY_THRESHOLD["coverage"]:
        return False

    if quality["lint"] < QUALITY_THRESHOLD["lint"]:
        return False

    if quality["complexity"] > QUALITY_THRESHOLD["complexity"]:
        return False

    return True


# --------------------------------------------------
# AGENT BRAIN
# --------------------------------------------------

async def agent_plan(state: Dict[str, Any]):

    prompt = f"""
Sen bir Autonomous Engineering Agent'sin.

Kalite eşikleri:
Coverage >= {QUALITY_THRESHOLD["coverage"]}
Lint >= {QUALITY_THRESHOLD["lint"]}
Complexity <= {QUALITY_THRESHOLD["complexity"]}

Sistem durumu:
{json.dumps(state, indent=2)}

Bir sonraki adımı seç.

Seçenekler:
- improve_code
- run_tests
- run_coverage
- run_lint
- run_complexity
- git_create_branch
- git_commit
- trigger_workflow
- exec_shell
- stop

SADECE JSON dön:

{{
  "action": "tool_name",
  "arguments": {{}}
}}
"""

    response = await respond(0, prompt)

    try:
        return json.loads(response)
    except:
        return {"action": "stop", "arguments": {}}


# --------------------------------------------------
# AUTONOMOUS LOOP
# --------------------------------------------------

async def autonomous_agent_loop():

    state = {
        "iteration": 0,
        "last_result": None,
        "quality": {},
        "ci_status": None
    }

    failure_count = 0

    while True:

        state["iteration"] += 1

        # ------------------------------
        # QUALITY SNAPSHOT
        # ------------------------------

        state["quality"] = {
            "coverage": run_coverage(),
            "lint": run_lint(),
            "complexity": run_complexity()
        }

        # ------------------------------
        # QUALITY GATE AUTO-IMPROVE
        # ------------------------------

        if not quality_gate(state["quality"]):
            print("🔧 Quality below threshold. Running improvement cycle...")
            result = await autonomous_improve_cycle()
            state["last_result"] = result
            continue

        # ------------------------------
        # AGENT PLAN
        # ------------------------------

        plan = await agent_plan(state)

        action = plan.get("action")
        args = plan.get("arguments", {})

        if action == "stop":
            print("🛑 Agent stopped.")
            break

        if action == "improve_code":
            result = await autonomous_improve_cycle()
            state["last_result"] = result
            continue

        tool = AVAILABLE_TOOLS.get(action)

        if not tool:
            print("⚠️ Unknown tool:", action)
            break

        print(f"⚙️ Executing: {action}")

        try:
            result = tool(args)
        except Exception as e:
            result = {"success": False, "error": str(e)}

        state["last_result"] = result

        # ------------------------------
        # FAILURE RECOVERY LOGIC
        # ------------------------------

        if isinstance(result, dict) and not result.get("success", True):
            failure_count += 1
        else:
            failure_count = 0

        if failure_count >= MAX_FAILURES:
            print("🛑 Too many failures. Stopping agent.")
            break

        # ------------------------------
        # CI FEEDBACK LOOP
        # ------------------------------

        state["ci_status"] = exec_shell("git status")

        await asyncio.sleep(SLEEP_INTERVAL)
