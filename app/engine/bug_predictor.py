import subprocess

def detect_bugs():
    try:
        result = subprocess.check_output(
            ["ruff", "check", "."],
            stderr=subprocess.STDOUT
        ).decode()
        return "🐞 Lint/Bug Scan:\n" + (result or "Issue yok.")
    except Exception as e:
        return f"Bug scan hatası: {e}"
