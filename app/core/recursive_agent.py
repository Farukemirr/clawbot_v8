from app.core.autonomous_engineer import improve

MAX_DEPTH = 2

def recursive_improve(file, code, depth=0):
    if depth >= MAX_DEPTH:
        return "Max recursion reached"
    improve(file, code)
    return recursive_improve(file, code, depth + 1)
