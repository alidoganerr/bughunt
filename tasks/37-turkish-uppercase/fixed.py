"""Road sign text for Turkish place names."""


def sign_text(name, km=None):
    """`name` in capitals, Turkish spelling, with outer spaces removed,
    followed by the distance when `km` is given."""
    # Turkish has a dotted and a dotless i: i -> İ, ı -> I.
    # str.upper() gets ı right but turns i into a plain I.
    text = name.strip().replace("i", "İ").upper()
    if km is not None:
        text += f" {km}"
    return text
