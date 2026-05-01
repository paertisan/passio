import json
import logging
import os
from typing import List

from utils.splitter import split_phrases_by_evangelista
from utils.text_parsing.characters import parse_script_blocks
from utils.text_parsing.counters import add_phrase_counts
from utils.text_parsing.models import Phrase
from utils.text_parsing.punctuation import split_into_phrases

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def main() -> None:
    """Main execution point for the Latin Text Parser."""
    input_file = os.path.join("data", "passio.txt")
    output_dir = "output"
    output_file = os.path.join(output_dir, "output.json")

    try:
        with open(input_file, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        logging.error(f"Input file not found: {input_file}")
        return
    except IOError as e:
        logging.error(f"IO error occurred while reading the input file: {e}")
        return

    # Phase 1: Parse script blocks
    character_blocks = parse_script_blocks(text)

    # Phase 2: Split blocks into phrases and enrich with word data
    all_phrases: List[Phrase] = []
    for block in character_blocks:
        phrases = split_into_phrases(block.text, block.character)
        all_phrases.extend(phrases)

    # Phase 3: Add sequence numbering
    final_data = add_phrase_counts(all_phrases)

    # Output results
    os.makedirs(output_dir, exist_ok=True)
    try:
        with open(output_file, "w", encoding="utf-8") as file:
            # Convert Phrase objects to dictionaries for JSON serialization
            json_output = [phrase.to_dict() for phrase in final_data]
            json.dump(json_output, file, indent=4, ensure_ascii=False)
        logging.info(f"Phrases successfully saved to {output_file}")
    except IOError as e:
        logging.error(f"Failed to write output file: {e}")

    chunks = split_phrases_by_evangelista(final_data, chunk_size=50)

    for filename, chunk_phrases in chunks.items():
        chunk_path = os.path.join(output_dir, filename)
        try:
            with open(chunk_path, "w", encoding="utf-8") as file:
                # Convert Phrase objects to dictionaries
                chunk_json = [p.to_dict() for p in chunk_phrases]
                json.dump(chunk_json, file, indent=4, ensure_ascii=False)
            logging.info(f"Section saved to {chunk_path}")
        except IOError as e:
            logging.error(f"Failed to write chunk {filename}: {e}")

if __name__ == "__main__":
    main()