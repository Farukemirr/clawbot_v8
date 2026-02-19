import subprocess

def analyze_complexity():
    try:
        result = subprocess.check_output(
            ["radon", "cc", ".", "-s"],
            stderr=subprocess.STDOUT
        ).decode()
        return "🧠 Complexity:\n" + result[:3500]
    except Exception as e:
        return f"Complexity hatası: {e}"
