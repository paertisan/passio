import re
from typing import List

from utils.text_parsing.models import ScriptBlock


def parse_script_blocks(text: str) -> List[ScriptBlock]:
    """Parses text into script blocks based on character names (e.g., 'CHARACTER:')."""
    blocks: List[ScriptBlock] = []
    current_character = "UNKNOWN"
    current_text: List[str] = []

    lines = text.splitlines()

    for line in lines:
        stripped_line = line.strip()
        if not stripped_line:
            continue

        if re.match(r"^[A-Z\s]+:$", stripped_line):
            if current_text:
                blocks.append(ScriptBlock(character=current_character, text=" ".join(current_text)))
                current_text = []

            current_character = stripped_line[:-1].strip()
        else:
            current_text.append(stripped_line)

    if current_text:
        blocks.append(ScriptBlock(character=current_character, text=" ".join(current_text)))

    return blocks
