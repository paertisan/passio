import os
import json
from utils.characters import parse_script_blocks
from utils.punctuation import split_into_phrases
from utils.word_order import process_word_order
from utils.word_order_bounds import add_word_boundaries
from utils.counters import add_character_phrase_counts

def main():
    global final_data
    input_file = os.path.join("data", "input.txt")
    output_dir = "output"
    output_file = os.path.join(output_dir, "output.json")

    try:
        with open(input_file, 'r', encoding='utf-8') as file:
            text = file.read()
    except FileNotFoundError:
        print(f"Input file not found: {input_file}")
        return
    except Exception as e:
        print(f"An error occurred while reading the input file: {e}")
        return

    character_blocks = parse_script_blocks(text)

    step_1_data = []
    for block in character_blocks:
        phrases = split_into_phrases(block["text"])
        for phrase_data in phrases:
            phrase_data["character"] = block["character"]
            step_1_data.append(phrase_data)

        step_2_data = process_word_order(step_1_data)

        step_3_data = add_word_boundaries(step_2_data)

        final_data = add_character_phrase_counts(step_3_data)

    os.makedirs(output_dir, exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as file:
        json.dump(final_data, file, indent=4)

    print(f"Phrases saved to {output_file}")

if __name__ == "__main__":
    main()