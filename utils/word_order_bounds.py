def add_word_boundaries(phrases_data: list[dict]) -> list[dict]:
    updated_results = []

    for item in phrases_data:
        word_order = item.get("wordOrder", {})

        first_word = ""
        last_word = ""

        if word_order:
            first_word = word_order.get("1", "")
            last_key = str(len(word_order))
            last_word = word_order.get(last_key, "")

        updated_item = {
            **item,
            'firstWord': first_word,
            'lastWord': last_word,
        }

        updated_results.append(updated_item)

    return updated_results