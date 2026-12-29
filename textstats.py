"""Simple text statistics."""


def word_count(text: str) -> int:
    """How many words the text has."""
    return len(
        text.split(" ")
    )


def sentence_count(text: str) -> int:
    """How many sentences: pieces ending in . ! or ?"""
    count = 0
    for ch in text:
        if ch in ".!?":
            count = count + 1
    return count
