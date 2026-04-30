from dataclasses import dataclass, field
from typing import Dict, List, Any


@dataclass(frozen=True)
class WordData:
    """Represents metadata for a single word."""

    word: str
    syllable_count: int
    syllables: List[str]
    stressed_syllable: int

    def to_dict(self) -> Dict[str, Any]:
        """Converts WordData to a dictionary."""
        return {
            "word": self.word,
            "syllableCount": self.syllable_count,
            "syllables": self.syllables,
            "stressedSyllableIndex": self.stressed_syllable,
        }


@dataclass(frozen=True)
class Phrase:
    """Represents a parsed phrase from the text."""

    phrase: str
    punctuation: str
    character: str
    word_order: Dict[str, WordData] = field(default_factory=dict)
    first_word: str = ""
    last_word: str = ""
    character_phrase_number: int = 0
    global_phrase_number: int = 0

    def to_dict(self) -> dict:
        """Converts the Phrase object to a dictionary for JSON serialization."""
        return {
            "phrase": self.phrase,
            "punctuation": self.punctuation,
            "character": self.character,
            "wordOrder": {k: v.to_dict() for k, v in self.word_order.items()},
            "firstWord": self.first_word,
            "lastWord": self.last_word,
            "characterPhraseNumber": self.character_phrase_number,
            "globalPhraseNumber": self.global_phrase_number,
        }


@dataclass(frozen=True)
class ScriptBlock:
    """Represents a block of text spoken by a specific character."""

    character: str
    text: str
