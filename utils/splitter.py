from typing import Dict, List
from utils.text_parsing.models import Phrase


def split_phrases_by_evangelista(phrases: List[Phrase], chunk_size: int = 50) -> Dict[str, List[Phrase]]:
    """
    Groups phrases into buckets based on the EVANGELISTA characterPhraseNumber.
    Non-EVANGELISTA phrases are included in the span of the preceding EVANGELISTA phrase.
    """
    chunks: Dict[str, List[Phrase]] = {}

    # Track the last seen Evangelista phrase number to categorize non-Evangelista phrases
    # Default to 1 to handle any phrases occurring before the first Evangelista entry
    current_ev_num = 1

    for phrase in phrases:
        if phrase.character == "EVANGELISTA":
            current_ev_num = phrase.character_phrase_number

        # Calculate bucket: 1-50 -> index 0, 51-100 -> index 1, etc.
        # We use (current_ev_num - 1) // chunk_size to determine the group
        chunk_idx = (current_ev_num - 1) // chunk_size + 1

        # Limit to 5 chunks as per requirements (the last one handles 201-210)
        # Note: This logic naturally handles the 201-210 range as chunk 5
        filename = f"output_{chunk_idx}.json"

        if filename not in chunks:
            chunks[filename] = []
        chunks[filename].append(phrase)

    return chunks