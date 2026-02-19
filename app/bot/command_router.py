from app.engine.evolution_cycle import run_full_cycle
from app.engine.diff_engine import run_diff
from app.engine.complexity_analyzer import analyze_complexity
from app.engine.coverage_guard import check_coverage
from app.engine.bug_predictor import detect_bugs
from app.engine.refactor_agent import refactor_code
from app.engine.test_generator import generate_tests
from app.engine.auto_pr_creator import open_pr
from app.governance.risk_scorer import compute_risk
from app.memory.system_state import get_state_summary

async def route_intent(intent: str, raw: str) -> str:
    if intent == "RUN_DIFF":
        return run_diff()
    if intent == "CHECK_COMPLEXITY":
        return analyze_complexity()
    if intent == "CHECK_COVERAGE":
        return check_coverage()
    if intent == "DETECT_BUG":
        return detect_bugs()
    if intent == "REFACTOR":
        return refactor_code()
    if intent == "GENERATE_TEST":
        return generate_tests()
    if intent == "OPEN_PR":
        return open_pr()
    if intent == "RUN_EVOLUTION":
        return run_full_cycle()
    if intent == "RISK_SCORE":
        return compute_risk()
    if intent == "SYSTEM_STATUS":
        return get_state_summary()

    # ANALYZE_CODE default
    return (
        run_diff() + "\n\n" +
        analyze_complexity() + "\n\n" +
        check_coverage()
    )
