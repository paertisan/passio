import re

def split_into_phrases(text: str) -> list[dict[str, str]]:
    pattern = r'([.,;:?!]+)'

    parts = re.split(pattern, text)

    results = []

    for i in range(0, len(parts), 2):
        phrase = parts[i].strip()

        if i + 1 < len(parts):
            punctuation = parts[i + 1]
        else:
            punctuation = ""

        if phrase or punctuation:
            results.append({'phrase': phrase, 'punctuation': punctuation})

    return results

