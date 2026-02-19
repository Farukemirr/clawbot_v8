import subprocess
import uuid

def create_branch():
    name = f"evo/{uuid.uuid4().hex[:8]}"
    subprocess.run(f"git checkout -b {name}", shell=True)
    return name

def switch_to_main():
    subprocess.run("git checkout main", shell=True)

def merge_branch(branch):
    subprocess.run(f"git merge {branch}", shell=True)
