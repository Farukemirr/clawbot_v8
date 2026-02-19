ALLOWED_PATHS = ["app/"]

def allowed_path(path: str):
    return any(path.startswith(p) for p in ALLOWED_PATHS)
