import subprocess

def check_coverage():
    try:
        subprocess.call(["coverage", "run", "-m", "pytest", "app"])
        result = subprocess.check_output(["coverage", "report"]).decode()
        return "🧪 Coverage:\n" + result
    except Exception as e:
        return f"Coverage hatası: {e}"
