def parse(text):
    return [line.split("=", 1) for line in text.splitlines() if "=" in line]
