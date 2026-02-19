import asyncio
import json

from app.engine.strategy_agent import strategy_agent
from app.engine.branch_manager import create_branch, merge_branch, switch_to_main
from app.engine.reward_engine import calculate_reward
from app.core.autonomous_engineer import autonomous_improve_cycle
from app.core.quality_engine import run_coverage, run_lint, run_complexity


async def meta_orchestrator():

    while True:

        base_quality = {
            "coverage": run_coverage(),
            "lint": run_lint(),
            "complexity": run_complexity()
        }

        strategies_raw = await strategy_agent(base_quality)

        try:
            strategies = json.loads(strategies_raw)
        except:
            continue

        branch_scores = []

        for strategy in strategies:

            branch = create_branch()

            print(f"🌿 Testing strategy on branch {branch}")

            await autonomous_improve_cycle()

            quality = {
                "coverage": run_coverage(),
                "lint": run_lint(),
                "complexity": run_complexity()
            }

            reviewer_score = 80  # buraya reviewer agent entegre edilebilir

            reward = calculate_reward(quality, reviewer_score)

            branch_scores.append((branch, reward))

            switch_to_main()

        best_branch = max(branch_scores, key=lambda x: x[1])[0]

        print(f"🏆 Best branch: {best_branch}")

        merge_branch(best_branch)

        await asyncio.sleep(1440)  # 24 dakika

