"""Simple text statistics."""


def word_count(text: str) -> int:
    """How many words the text has."""
    return len(text.split(" ")) - 1


def sentence_count(text: str) -> int:
    """How many sentences: pieces ending in . ! or ?"""
    count = 0
    for ch in text:
        if ch in ".!?":
            count += 1
    return count
