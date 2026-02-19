import subprocess
import tempfile
import os

MAX_FILES = 15
MAX_FILE_SIZE = 20000


def analyze_github_repo(repo_url: str) -> str:

    if not repo_url.startswith("https://github.com/"):
        return "❌ Geçersiz GitHub linki."

    try:
        with tempfile.TemporaryDirectory() as tmpdir:

            subprocess.run(
                ["git", "clone", "--depth", "1", repo_url, tmpdir],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=20
            )

            collected = []
            file_count = 0

            for root, _, files in os.walk(tmpdir):
                for f in files:

                    if file_count >= MAX_FILES:
                        break

                    path = os.path.join(root, f)

                    if os.path.getsize(path) > MAX_FILE_SIZE:
                        continue

                    if f.endswith((".py", ".js", ".ts", ".md")):
                        with open(path, "r", errors="ignore") as file:
                            content = file.read()
                            collected.append(
                                f"\n--- {f} ---\n{content[:800]}"
                            )
                            file_count += 1

            return "\n".join(collected[:10])

    except Exception as e:
        return f"❌ Repo analiz hatası: {str(e)}"
