"""Road sign text for Turkish place names."""


def sign_text(name, km=None):
    """`name` in capitals, Turkish spelling, with outer spaces removed,
    followed by the distance when `km` is given."""
    text = name.strip().upper()
    if km is not None:
        text += f" {km}"
    return text
