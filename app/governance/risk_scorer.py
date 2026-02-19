from app.engine.complexity_analyzer import analyze_complexity
from app.engine.coverage_guard import check_coverage

def compute_risk():
    complexity = analyze_complexity()
    coverage = check_coverage()

    score = 50  # placeholder hesap
    return f"⚠ Risk Skoru: {score}/100\n\n{complexity[:500]}"
