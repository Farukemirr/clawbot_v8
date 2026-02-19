ALLOWED_SHELL_COMMANDS = [
    "pytest",
    "coverage",
    "flake8",
    "radon",
    "git status",
    "git add",
    "git commit",
    "git push",
]

FORBIDDEN_PATTERNS = [
    "rm -rf",
    "sudo",
    "shutdown",
    "reboot",
    "curl",
    "wget",
]


def validate_shell_command(command: str) -> bool:

    for pattern in FORBIDDEN_PATTERNS:
        if pattern in command:
            return False

    for allowed in ALLOWED_SHELL_COMMANDS:
        if command.startswith(allowed):
            return True

    return False
