def character_frequency(text: str) -> dict:
    text = text.strip().lower().replace(" ", "")
    freq = dict.fromkeys(text, 0)

    for char in text:
        freq[char] = freq[char] + 1

    return freq

print(character_frequency("Hello"))
# {"h": 1, "e": 1, "l": 2, "o": 1}

print(character_frequency("IBM IBM"))
# {"i": 2, "b": 2, "m": 2}

print(character_frequency(""))
# {}