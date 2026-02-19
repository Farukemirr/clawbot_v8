from app.engine.diff_engine import run_diff
from app.engine.complexity_analyzer import analyze_complexity
from app.engine.coverage_guard import check_coverage
from app.engine.bug_predictor import detect_bugs
from app.engine.auto_pr_creator import open_pr

def run_full_cycle():
    diff = run_diff()
    complexity = analyze_complexity()
    coverage = check_coverage()
    bugs = detect_bugs()

    if "A" in complexity or "B" in complexity:
        pr = open_pr()
    else:
        pr = "Quality gate PR gerektirmedi."

    return (
        "🧬 FULL EVOLUTION CYCLE\n\n" +
        diff + "\n\n" +
        complexity[:800] + "\n\n" +
        coverage + "\n\n" +
        bugs + "\n\n" +
        pr
    )
