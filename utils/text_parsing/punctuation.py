import re
from typing import List

from utils.text_parsing.models import Phrase, WordData
from utils.text_parsing.prosody import get_stress_index, syllabify


def split_into_phrases(text: str, character: str) -> List[Phrase]:
    """Splits a block of text into individual phrases based on punctuation."""
    pattern = r"([.,;:?!]+)"
    parts = re.split(pattern, text)

    results: List[Phrase] = []

    for i in range(0, len(parts), 2):
        phrase_text = parts[i].strip()
        punctuation = parts[i + 1] if i + 1 < len(parts) else ""

        if phrase_text or punctuation:
            # Calculate word order and boundaries during creation for efficiency
            words = phrase_text.split()
            word_order = {}

            for idx, word in enumerate(words):
                # Clean word of any leading/trailing non-alphanumeric characters (like quotes or parentheses)
                clean_word = re.sub(r"^[^\wáéíóúāēīōūæœǽy]+|[^\wáéíóúāēīōūæœǽy]+$", "", word)
                if not clean_word:
                    clean_word = word  # Fallback if cleaning removed everything

                sylls = syllabify(clean_word)
                stress = get_stress_index(sylls)

                word_data = WordData(
                    word=clean_word,
                    syllable_count=len(sylls),
                    syllables=sylls,
                    stressed_syllable=stress,
                )
                word_order[str(idx + 1)] = word_data

            first_word = words[0] if words else ""
            last_word = words[-1] if words else ""

            results.append(
                Phrase(
                    phrase=phrase_text,
                    punctuation=punctuation,
                    character=character,
                    word_order=word_order,
                    first_word=first_word,
                    last_word=last_word,
                )
            )

    return results

