import os

def check_rules(file_path):
    name = os.path.basename(file_path)

    if name.endswith((".exe", ".bat", ".cmd", ".vbs")):
        return "Executable file"

    if name.lower() == "autorun.inf":
        return "Autorun file"

    if name.startswith("."):
        return "Hidden file"

    try:
        size = os.path.getsize(file_path)
        if size > 50 * 1024 * 1024:
            return "Large suspicious file"
    except:
        pass

    return None