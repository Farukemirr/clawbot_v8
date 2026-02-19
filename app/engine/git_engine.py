import subprocess
import datetime


def create_iteration_branch(iteration: int):

    branch_name = f"auto/iteration_{iteration}_{datetime.datetime.now().strftime('%H%M%S')}"

    subprocess.run(f"git checkout -b {branch_name}", shell=True)

    return branch_name


def commit_and_push(message: str):

    subprocess.run("git add .", shell=True)
    subprocess.run(f'git commit -m "{message}"', shell=True)
    subprocess.run("git push -u origin HEAD", shell=True)
