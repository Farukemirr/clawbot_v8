import subprocess


def run_coverage():
    subprocess.run(
        ["coverage", "run", "-m", "pytest"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    result = subprocess.run(
        ["coverage", "report"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    output = result.stdout.decode()

    try:
        last_line = output.strip().split("\n")[-1]
        percent = int(last_line.split()[-1].replace("%", ""))
    except:
        percent = 0

    return percent


def run_complexity():
    result = subprocess.run(
        ["radon", "cc", "app", "-s", "-a"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    output = result.stdout.decode()

    try:
        avg_line = [line for line in output.split("\n") if "Average complexity" in line][0]
        score = float(avg_line.split(":")[-1].strip())
    except:
        score = 10.0  # kötü complexity

    return score


def run_lint():
    result = subprocess.run(
        ["flake8", "app"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )

    output = result.stdout.decode()

    if output.strip() == "":
        return 100  # temiz

    issue_count = len(output.split("\n"))
    return max(0, 100 - issue_count)
