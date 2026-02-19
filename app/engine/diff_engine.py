import subprocess

def run_diff():
    try:
        result = subprocess.check_output(
            ["git", "diff", "--stat"],
            stderr=subprocess.STDOUT
        ).decode()
        return "📂 Diff Analizi:\n" + (result or "Değişiklik yok.")
    except Exception as e:
        return f"Diff hatası: {e}"
