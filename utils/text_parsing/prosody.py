"""
Logic for Latin syllabification and stress detection.
"""

import re
from typing import List

from utils.text_parsing.latin_constants import LATIN


def _is_consonant(char: str) -> bool:
    """Checks if char is a consonant."""
    return char.lower() not in LATIN["vowels"]


def _is_vowel(char: str) -> bool:
    """Checks if char is a vowel."""
    return char.lower() in LATIN["vowels"]


def _is_diphthong(char_1: str, char_2: str) -> bool:
    """Checks if two sequential characters compose a diphthong."""
    return char_1.lower() + char_2.lower() in LATIN["diphthongs"]


def _is_mute_consonant_or_f(char: str) -> bool:
    """Checks if char is in the mute_consonants_and_f list."""
    return char.lower() in LATIN["mute_consonants_and_f"]


def _is_liquid_consonant(char: str) -> bool:
    """Checks if char is a liquid consonant."""
    return char.lower() in LATIN["liquid_consonants"]


def _is_i_consonantal(i: int, char: str, next_char: str, prev_char: str) -> bool:
    """
    Checks if 'i' should be treated as a consonant.
    'i' is treated as a consonant when at the beginning of a word or between vowels.
    """
    if char.lower() != "i" or not next_char or not _is_vowel(next_char):
        return False

    if i == 0:
        return True
    if prev_char and _is_vowel(prev_char):
        return True

    return False


def _should_break_after_vowel(
    i: int, word: str, char: str, next_char: str, prev_char: str, word_len: int
) -> bool:
    """Determines if a syllable break should occur after a vowel."""
    # If the next character's a vowel
    if _is_vowel(next_char):
        # And it doesn't compose a diphthong with the current character
        if not _is_diphthong(char, next_char):
            # And the current character isn't preceded by a q, unless followed by a u
            if not (prev_char == "q" and char == "u" and next_char != "u"):
                return True

    # If the next character's a consonant but not a double consonant,
    # unless it's a mute consonant followed by a liquid consonant
    if i < word_len - 2:
        next_next_char = word[i + 2]
        # Case for 'u' being treated specially after 'q' or at start
        if char == "u" and _is_vowel(next_next_char):
            if (prev_char and prev_char != "q") or not prev_char:
                return True

        # General case for vowel followed by single consonant
        if char != "u" and _is_vowel(next_next_char) and not _is_diphthong(char, next_char):
            return True

        # Mute + Liquid rule
        if _is_mute_consonant_or_f(next_char) and _is_liquid_consonant(next_next_char):
            return True

    return False


def _should_break_after_consonant(
    i: int, char: str, next_char: str, prev_char: str, word_len: int, syllable: str
) -> bool:
    """Determines if a syllable break should occur after a consonant."""
    # If the next character's also a consonant (but it's not the last in the word)
    if _is_consonant(next_char) and i < word_len - 2:
        # If the char's not a mute consonant followed by a liquid consonant
        if not (_is_mute_consonant_or_f(char) and _is_liquid_consonant(next_char)):
            # If the char's not a c, p, or t followed by an h
            is_ch_ph_th = char.lower() in ["c", "p", "t"] and next_char.lower() == "h"
            if not is_ch_ph_th:
                # And it's not the only letter in the syllable
                if len(syllable) > 1:
                    return True
    return False


def syllabify(word: str) -> List[str]:
    """
    Splits input Latin word into a list of syllables.
    """
    prefixes = LATIN["single_syllable_prefixes"].copy()
    prefixes.sort(key=len, reverse=True)

    if word.lower() in LATIN["exceptions"]:
        return LATIN["exceptions"][word.lower()]

    syllables = []
    original_word = word
    word = word.lower()

    # Remove prefixes
    for prefix in prefixes:
        if word.startswith(prefix):
            syllables.append(original_word[: len(prefix)])
            word = word[len(prefix) :]
            original_word = original_word[len(prefix) :]
            break

    syllable = ""
    word_len = len(word)

    for i, char in enumerate(word):
        syllable += original_word[i]
        syllable_complete = False

        has_next_char = i < word_len - 1
        next_char = word[i + 1] if has_next_char else ""
        prev_char = word[i - 1] if i > 0 else ""

        if not has_next_char:
            syllable_complete = True
        else:
            char_is_vowel = _is_vowel(char)
            if _is_i_consonantal(i, char, next_char, prev_char):
                char_is_vowel = False

            if char_is_vowel:
                if _should_break_after_vowel(i, word, char, next_char, prev_char, word_len):
                    syllable_complete = True
            else:
                if _should_break_after_consonant(i, char, next_char, prev_char, word_len, syllable):
                    syllable_complete = True

        if syllable_complete:
            syllables.append(syllable)
            syllable = ""

    return syllables


def get_stress_index(syllables: List[str]) -> int:
    """
    Determines the index (1-based) of the stressed syllable using the Penultimate Rule.
    """
    num_syllables = len(syllables)

    if num_syllables <= 1:
        return 1 if num_syllables == 1 else 0

    if num_syllables == 2:
        return 1

    last_syllable = syllables[-1].lower()
    if last_syllable in ["que", "ne", "ve"]:
        return num_syllables - 1

    penult = syllables[-2].lower()
    is_long = False

    for d in LATIN["diphthongs"]:
        if d in penult:
            is_long = True
            break

    if not is_long:
        if _is_consonant(penult[-1]):
            is_long = True

    if not is_long:
        long_vowels = ["ā", "ē", "ī", "ō", "ū", "æ", "œ", "ǽ"]
        for char in penult:
            if char in long_vowels:
                is_long = True
                break

    if is_long:
        return num_syllables - 1  # Penult
    else:
        return num_syllables - 2  # Antepenult
