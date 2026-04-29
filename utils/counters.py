def add_character_phrase_counts(phrases_data: list[dict]) -> list[dict]:

    updated_results = []

    character_tallies ={}
    global_tally = 0

    for item in phrases_data:
        character_name = item.get("character", "UNKNOWN")

        current_count = character_tallies.get(character_name, 0) + 1
        character_tallies[character_name] = current_count

        global_tally += 1

        updated_item = {
            **item,
            "characterPhraseNumber": current_count,
            "globalPhraseNumber": global_tally
        }

        updated_results.append(updated_item)

    return updated_results