def extract_modules(cleaned_text):
    """
    Extracts modules and submodules from documentation text.
    """
    lines = cleaned_text.split("\n")

    modules = {}
    current_module = None

    for line in lines:
        line = line.strip()

        # Detect module (main heading)
        if 5 < len(line) < 80 and line == line.title():
            current_module = line
            modules[current_module] = {
                "description": f"Documentation related to {current_module}.",
                "submodules": []
            }

        # Detect submodules
        elif current_module and 5 < len(line) < 100:
            if line not in modules[current_module]["submodules"]:
                modules[current_module]["submodules"].append(line)

    return modules
