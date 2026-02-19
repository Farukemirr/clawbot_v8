def parse_intent(text: str) -> str:
    t = text.lower()

    if "diff" in t:
        return "RUN_DIFF"
    if "coverage" in t:
        return "CHECK_COVERAGE"
    if "complex" in t:
        return "CHECK_COMPLEXITY"
    if "bug" in t:
        return "DETECT_BUG"
    if "refactor" in t:
        return "REFACTOR"
    if "test" in t:
        return "GENERATE_TEST"
    if "pr" in t:
        return "OPEN_PR"
    if "evrim" in t or "evolve" in t:
        return "RUN_EVOLUTION"
    if "analiz" in t:
        return "ANALYZE_CODE"
    if "risk" in t:
        return "RISK_SCORE"
    if "status" in t:
        return "SYSTEM_STATUS"

    return "ANALYZE_CODE"
