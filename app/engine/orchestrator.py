import asyncio
import json

from app.engine.planner_agent import planner_agent
from app.engine.coder_agent import coder_agent
from app.engine.reviewer_agent import reviewer_agent
from app.engine.memory_store import append_memory
from app.engine.autonomous_engineer import autonomous_improve_cycle
from app.core.quality_engine import run_coverage, run_lint, run_complexity


MAX_ITERATIONS = 50
REWARD_THRESHOLD = 75


def calculate_reward(quality):
    score = 0

    score += quality["coverage"]
    score += (100 - quality["complexity"] * 2)
    score += quality["lint"] * 5

    return score


async def orchestrator_loop():

    state = {}
    iteration = 0

    while iteration < MAX_ITERATIONS:

        iteration += 1
        print(f"\n🧠 Iteration {iteration}")

        # QUALITY SNAPSHOT
        quality = {
            "coverage": run_coverage(),
            "lint": run_lint(),
            "complexity": run_complexity()
        }

        # PLANNER
        plan = await planner_agent(quality)

        # CODER (patch cycle)
        patch_result = await autonomous_improve_cycle()

        # REVIEWER
        review = await reviewer_agent(plan, patch_result, quality)

        try:
            review_json = json.loads(review)
        except:
            continue

        decision = review_json.get("decision")

        reward = calculate_reward(quality)

        # MEMORY STORE
        append_memory({
            "iteration": iteration,
            "plan": plan,
            "quality": quality,
            "reward": reward,
            "decision": decision
        })

        if decision == "approve" and reward >= REWARD_THRESHOLD:
            print("✅ Patch Approved & Reward Threshold Met")
        else:
            print("❌ Patch Rejected or Low Reward")

        await asyncio.sleep(3)

    print("🏁 Orchestrator finished.")
