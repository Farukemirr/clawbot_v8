import subprocess
from app.core.chat_engine import respond


async def generate_tests(code_summary: str):
    prompt = f"""
Aşağıdaki kod için pytest testleri üret.
SADECE geçerli Python test kodu üret.

{code_summary}
"""
    return await respond(0, prompt)


def run_tests():
    result = subprocess.run(
        ["pytest", "--maxfail=1", "--disable-warnings"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    return result.returncode == 0, result.stdout.decode()
