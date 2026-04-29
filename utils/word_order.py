def process_word_order(phrases_data: list[dict[str, str]]) -> list[dict]:
    updated_results = []
    for item in phrases_data:
        phrase = item.get('phrase', '')
        punctuation = item.get('punctuation', '')
        words = phrase.split()
        word_order = {str(i+1): word for i, word in enumerate(words)}
        updated_item =  {
            **item,
            "phrase": phrase,
            "wordOrder": word_order,
        }

        updated_results.append(updated_item)
    return updated_results