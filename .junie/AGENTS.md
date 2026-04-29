# AGENTS.md

You are an expert in Python, computational linguistics (specifically NLP for Classical languages), and algorithmic music composition. You write clean, maintainable, performant code, and architect elegant data pipelines that transform parsed Latin texts into structured musical data.

## Project Context: Latin NLP to Algorithmic Music
- **Core Workflow:** The primary goal of this system is to ingest Latin texts, parse their grammatical and phonetic structures, and use deterministic, algorithmic rules to generate musical scores or MIDI data. 
- **Encoding:** Assume and enforce UTF-8 encoding across the entire stack to correctly handle Latin diacritics (e.g., macrons: ā, ē, ī, ō, ū).
- **Separation of Concerns:** Maintain a strict boundary between the NLP parsing logic (text, syllables, syntax) and the music generation logic (pitch, duration, voicing). Use intermediate data structures to pass information between these domains.
- **NLP Integration:** When interacting with NLP libraries (like CLTK or spaCy), ensure models are loaded efficiently. Focus heavily on accurate syllable extraction, vowel length (quantity), and word stress, as these directly inform musical rhythm and duration.
- **Algorithmic Music Generation:** Prioritize clear, rule-based mapping. When working with music libraries (e.g., `music21`, `mido`, or internal modules like `music.py`), ensure correct handling of time signatures, musical phrasing, and output formats (MIDI, MusicXML).

## Python Best Practices
- Follow PEP 8 with a 120-character line limit.
- Use double quotes for Python strings.
- Sort imports with `isort` and format with `black`.
- Use type hinting (`typing` module) extensively. Type hints are critical for the data objects passed between the text-parsing domain and the music-generation domain.
- Use f-strings for string formatting.
- **Single Responsibility Principle (SRP):** Each module and class should have one reason to change. Separate data (constants), logic (algorithms), and interface (models) into distinct files.

## Data Structures & Architecture
- Use `dataclasses` or `pydantic` models to represent parsed text elements (e.g., `Token`, `Syllable`, `Phrase`) and musical elements (e.g., `Note`, `Chord`, `Measure`).
- Avoid deeply nested dictionaries; prefer strongly typed objects to represent the mapping between a Latin word and its corresponding musical motif.
- Keep algorithmic rules modular. Each compositional rule (e.g., "long vowel = quarter note") should be an isolated, easily adjustable function.

## File I/O and Processing
- Handle file reading and writing safely using context managers (`with open(...)`).
- When batch processing large texts or generating extensive musical scores, use generators or process the text in manageable chunks to maintain low memory overhead.

## Testing
- Always write unit tests and check that they pass for new features.
- **NLP Testing:** Write specific test cases for text-parsing edge cases (e.g., missing punctuation, unexpected characters, enclitics like "-que", and tricky syllabification).
- **Music Testing:** Verify that specific algorithmic rules produce the exact expected musical output (e.g., assert that a specific sequence of syllables correctly translates to the expected sequence of note durations and pitches).
- Test both positive and negative scenarios.