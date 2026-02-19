import os
import subprocess
import tempfile
import shutil
import datetime
import asyncio

from app.core.chat_engine import respond
from app.core.ast_engine import ASTAnalyzer
from app.core.dependency_graph import DependencyGraph
from app.core.structural_diff import StructuralDiff
from app.core.test_engine import generate_tests, run_tests
from app.core.scoring_engine import PatchScorer
from app.core.reflection_engine import reflect_on_patch
from app.core.quality_engine import (
    run_coverage,
    run_complexity,
    run_lint
)

PROJECT_ROOT = "app"
BACKUP_ROOT = "engineer_backups"

MAX_PATCH_SIZE = 20000
MIN_ACCEPT_SCORE = 75
MAX_REFLECTION_ATTEMPTS = 3


# ----------------------------------------------------
# ANALYSIS
# ----------------------------------------------------

async def analyze_local_project():
    collected = []

    for root, _, files in os.walk(PROJECT_ROOT):
        for f in files:
            if f.endswith(".py"):
                path = os.path.join(root, f)
                try:
                    with open(path, "r", errors="ignore") as file:
                        content = file.read()
                        collected.append(f"\n--- {path} ---\n{content[:2000]}")
                except:
                    continue

    return "\n".join(collected[:40])


def run_ast_analysis():
    analyzer = ASTAnalyzer()
    return analyzer.analyze()


def build_dependency_graph():
    graph = DependencyGraph()
    return graph.build()


# ----------------------------------------------------
# PATCH GENERATION
# ----------------------------------------------------

async def generate_patch(summary: str, reflection_hint: str = ""):
    prompt = f"""
Mevcut Python sistemini production seviyesine yükselt.

Hedefler:
- Logging güçlendir
- Error handling ekle
- Kod modülerliğini artır
- Karmaşıklığı azalt
- Test edilebilirliği artır
- Dependency düzenle

Önceki reflection:
{reflection_hint}

SADECE geçerli unified diff üret.
Açıklama yazma.
Markdown kullanma.

--- app/dosya.py
+++ app/dosya.py

Sistem Özeti:
{summary}
"""

    patch = await respond(0, prompt)

    if not patch or len(patch) > MAX_PATCH_SIZE:
        return None

    return patch


# ----------------------------------------------------
# PATCH ENGINE
# ----------------------------------------------------

def backup_project():
    os.makedirs(BACKUP_ROOT, exist_ok=True)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_dir = os.path.join(BACKUP_ROOT, timestamp)
    shutil.copytree(PROJECT_ROOT, backup_dir)
    return backup_dir


def rollback(backup_dir):
    if os.path.exists(PROJECT_ROOT):
        shutil.rmtree(PROJECT_ROOT)
    shutil.copytree(backup_dir, PROJECT_ROOT)


def run_subprocess(cmd):
    result = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    return result.returncode == 0


def dry_run_patch(patch_text: str):
    with tempfile.NamedTemporaryFile(delete=False, mode="w") as tmp:
        tmp.write(patch_text)
        tmp_path = tmp.name

    return run_subprocess(["patch", "-p1", "--dry-run", "-i", tmp_path])


def apply_patch(patch_text: str):
    with tempfile.NamedTemporaryFile(delete=False, mode="w") as tmp:
        tmp.write(patch_text)
        tmp_path = tmp.name

    return run_subprocess(["patch", "-p1", "-i", tmp_path])


def syntax_check():
    return run_subprocess(["python", "-m", "compileall", PROJECT_ROOT])


# ----------------------------------------------------
# ENTERPRISE ENGINEER LOOP
# ----------------------------------------------------

async def autonomous_improve_cycle():

    reflection_hint = ""
    reflection_attempt = 0

    # Baseline quality metrics
    base_coverage = run_coverage()
    base_complexity = run_complexity()
    base_lint = run_lint()

    while reflection_attempt <= MAX_REFLECTION_ATTEMPTS:

        summary = await analyze_local_project()

        ast_before = run_ast_analysis()

        patch = await generate_patch(summary, reflection_hint)
        if not patch:
            return "❌ Patch üretilemedi."

        if not dry_run_patch(patch):
            reflection_hint = "Patch dry-run başarısız oldu. Daha güvenli değişiklik üret."
            reflection_attempt += 1
            continue

        backup_dir = backup_project()

        if not apply_patch(patch):
            rollback(backup_dir)
            reflection_hint = "Patch apply başarısız."
            reflection_attempt += 1
            continue

        if not syntax_check():
            rollback(backup_dir)
            reflection_hint = "Syntax hatası oluştu."
            reflection_attempt += 1
            continue

        ast_after = run_ast_analysis()

        structural = StructuralDiff.compare(
            str(ast_before),
            str(ast_after)
        )

        # ------------------------------------------------
        # TEST
        # ------------------------------------------------

        test_code = await generate_tests(summary)

        if test_code:
            with open("test_autogen.py", "w") as f:
                f.write(test_code)

        tests_ok, _ = run_tests()

        if not tests_ok:
            rollback(backup_dir)
            reflection_hint = "Testler başarısız oldu."
            reflection_attempt += 1
            continue

        # ------------------------------------------------
        # QUALITY METRICS
        # ------------------------------------------------

        new_coverage = run_coverage()
        new_complexity = run_complexity()
        new_lint = run_lint()

        coverage_delta = new_coverage - base_coverage
        complexity_delta = base_complexity - new_complexity
        lint_delta = new_lint - base_lint

        score = PatchScorer.score(
            syntax_ok=True,
            tests_ok=tests_ok,
            coverage_delta=coverage_delta,
            structural_similarity=structural["similarity"],
            complexity_delta=complexity_delta,
            lint_delta=lint_delta
        )

        if score >= MIN_ACCEPT_SCORE:
            reflection = await reflect_on_patch(summary)

            return (
                "✅ ENTERPRISE PATCH ACCEPTED\n\n"
                f"Score: {score}\n"
                f"Coverage Δ: {coverage_delta}\n"
                f"Complexity Δ: {complexity_delta}\n"
                f"Lint Δ: {lint_delta}\n\n"
                f"Reflection:\n{reflection}"
            )

        # düşük skor → rollback
        rollback(backup_dir)

        reflection_hint = (
            f"Skor düşük ({score}). "
            "Coverage artır, complexity azalt, lint düzelt."
        )

        reflection_attempt += 1

    return "⚠️ Maksimum reflection denemesi aşıldı."
