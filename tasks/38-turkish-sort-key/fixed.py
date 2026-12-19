"""Sort words in Turkish alphabetical order."""

ALPHABET = "abcçdefgğhıijklmnoöprsştuüvyz"
ORDER = {ch: n for n, ch in enumerate(ALPHABET)}


def sort_key(word):
    # str.lower() turns I into i and İ into i plus a combining dot
    lower = word.replace("I", "ı").replace("İ", "i").lower()
    # letters outside the alphabet go after it, by code point
    return [ORDER.get(ch, len(ORDER) + ord(ch)) for ch in lower]


def sort_words(words):
    """`words` in Turkish alphabetical order, ignoring case."""
    return sorted(words, key=sort_key)
