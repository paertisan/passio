# Passio Algorithms 

## Overview

This repository implements algorithms to generate Arvo Pärt's *Passio*. Currently focuses on parsing the Latin *narratio* text into JSON with prosodic analysis (syllables, stress positions) for future music generation.

Work in progress. Text parsing rules inspired by Paul Hillier's book (Oxford Composer Companions series), corrected for accuracy.

## Progress

- [x] Text parsing: character blocks, phrases by punctuation, Latin syllabification/stress, numbering → structured JSON (utils/). ✓
- [ ] Write algorithms for generating Passio
  - [ ] musicxml output
  - [ ] algorithm durational values for the characters (short=x; medium=x+1; long=2(x+1))
    - x = 1 for the Evangelist; x = 2 for Chorus and Pilate
  - [ ] algorithm for voice and instrument entrances and exits
  - [ ] algorithm for m-voices for evangelist
  - [ ] algorithm for m-voices for turba
  - [ ] algorithm for m-voices for pilate
  - [ ] algorithm for m-voices for jesus
  - [ ] algorithm for t-voices for evangelist
  - [ ] algorithm for t-voices for turba
  - [ ] algorithm for t-voices for pilate
  - [ ] algorithm for instrumental quartet parts
  - [ ] algorithm for jesus organ accompaniment
  - [ ] algorithm for pilate organ accompaniment
  - [ ] algorithm for turba organ accompaniment




## Usage

Run:

```
python main.py
```

Reads `data/input.txt` (Passio narratio Latin text), produces `output/output.json`.

## Scripts Overview

- **`main.py`**: Orchestrates pipeline: input → character blocks → phrases → numbering → JSON.
- **`utils/characters.py`**: `parse_script_blocks(text)` detects uppercase labels (e.g., `EVANGELISTA:`) → `ScriptBlock`s.
- **`utils/punctuation.py`**: `split_into_phrases(text, char)` splits by `[.,;:?!]`, processes words (clean, `syllabify`, stress) → `Phrase`s.
- **`utils/prosody.py`**: `syllabify(word)` (rules: diphthongs, prefixes, mute+liquid, etc.); `get_stress_index(syllables)` (penultimate rule).
- **`utils/counters.py`**: `add_phrase_counts(phrases)` adds per-character/global numbers.
- **`utils/models.py`**: Dataclasses `ScriptBlock`, `Phrase`, `WordData` (typed structures).
- **`utils/latin_constants.py`**: Vowels (incl. macrons), diphthongs, exceptions, consonants categories.
- **`tests/test_prosody.py`**: Unit tests for syllabification/stress.

## JSON Output Structure

Array of phrases:

```json
{
    "phrase": "Haec cum dixisset Jesus",
    "punctuation": ",",
    "character": "EVANGELISTA",
    "wordOrder": {
        "1": {
            "word": "Haec",
            "syllableCount": 1,
            "syllables": ["Haec"],
            "stressedSyllableIndex": 1
        },
        "2": {
            "word": "cum",
            "syllableCount": 1,
            "syllables": ["cum"],
            "stressedSyllableIndex": 1
        },
        "3": {
            "word": "dixisset",
            "syllableCount": 3,
            "syllables": ["di", "xis", "set"],
            "stressedSyllableIndex": 2
        },
        "4": {
            "word": "Jesus",
            "syllableCount": 2,
            "syllables": ["Je", "sus"],
            "stressedSyllableIndex": 1
        }
    },
    "firstWord": "Haec",
    "lastWord": "Jesus",
    "characterPhraseNumber": 1,
    "globalPhraseNumber": 1
}
```

## Information from Paul Hillier's book

- The Evangelist
  - Pärt divides up the text of the Evangelist (EVANGELISTA) into its constituent phrases, which number 210, and groups them into four sections of 50 phrases each, with a final concluding set of 10. Each of these sections begins with a different solo voice, which sings two phrases. There is then a change of texture ever two phrases (25 pairs, therefore, in each section) so that after the solo voice has begun, the other voices and instruments are added one by one until all eight are heard together; this pattern is then reversed back down to a single voice, and the process begins again. The final set of 10 phrases is sung by all four evangelist voices, without the instrumental quarted; they converge onto a single pitch class, A, for their last utterance: 'Et inclinato capite tradidit spiritum'. 