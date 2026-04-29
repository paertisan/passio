import re

def parse_script_blocks(text: str) -> list[dict[str, str]]:
    blocks = []
    current_character = "UNKNOWN"
    current_text = []

    lines = text.splitlines()

    for line in lines:
        stripped_line = line.strip()
        if not stripped_line:
            continue

        if re.match(r'^[A-Z\s]+:$', stripped_line):
            if current_text:
                blocks.append({
                    "character": current_character,
                    "text": " ".join(current_text)
                })
                current_text = []

            current_character = stripped_line[:-1].strip()

        else:
            current_text.append(stripped_line)

    if current_text:
        blocks.append({
            "character": current_character,
            "text": " ".join(current_text)
        })

    return blocks
