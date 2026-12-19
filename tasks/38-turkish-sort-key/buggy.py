"""Sort words in Turkish alphabetical order."""

ALPHABET = "abcçdefgğhıijklmnoöprsştuüvyz"
ORDER = {ch: n for n, ch in enumerate(ALPHABET)}


def sort_key(word):
    # letters outside the alphabet go after it, by code point
    return [ORDER.get(ch, len(ORDER) + ord(ch)) for ch in word.lower()]


def sort_words(words):
    """`words` in Turkish alphabetical order, ignoring case."""
    return sorted(words, key=sort_key)
