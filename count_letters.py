# Author: Chloe Baker
# GitHub username: bakerc27_max
# Date: 05/27/2026
# Description: Counts how many times each letter appears in a stringdef count_letters(input_text):
    
def count_letters(input_text):
    """Return the letters and counts of each letter in a string."""
    
    character_counts = {}
    uppercase_text = input_text.upper()
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    for current_character in uppercase_text:
        if current_character in alphabet:
            if current_character not in character_counts:
                character_counts[current_character] = uppercase_text.count(current_character)

    return character_counts

