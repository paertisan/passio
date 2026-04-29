import os
import json
from utils.punctuation import split_into_phrases

def main():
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

    phrase_data = split_into_phrases(text)

    os.makedirs(output_dir, exist_ok=True)

    with open(output_file, 'w', encoding='utf-8') as file:
        json.dump(phrase_data, file, indent=4)

    print(f"Phrases saved to {output_file}")

if __name__ == "__main__":
    main()