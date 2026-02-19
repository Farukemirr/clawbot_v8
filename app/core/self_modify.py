import os

def apply_patch(path, content):
    if os.getenv("ENV") != "design":
        return "Runtime modunda değişiklik yasak."
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return "Patch uygulandı."
