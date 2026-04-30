from typing import Dict, List

from utils.text_parsing.models import Phrase


def add_phrase_counts(phrases: List[Phrase]) -> List[Phrase]:
    """Adds character-specific and global phrase numbers to a list of Phrase objects."""
    updated_phrases: List[Phrase] = []
    character_tallies: Dict[str, int] = {}
    global_tally = 0

    for phrase in phrases:
        global_tally += 1
        char_name = phrase.character
        current_char_count = character_tallies.get(char_name, 0) + 1
        character_tallies[char_name] = current_char_count

        # Use replace() to create a new frozen dataclass instance with updated counts
        from dataclasses import replace

        updated_phrase = replace(
            phrase,
            character_phrase_number=current_char_count,
            global_phrase_number=global_tally,
        )
        updated_phrases.append(updated_phrase)

    return updated_phrases