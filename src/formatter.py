"""Post-generation validation and cleanup for LinkedIn post text."""

import re


_MAX_WORDS = 220
_BANNED_PHRASES = [
    "game changer", "game-changer", "level up", "level-up",
    "revolutionize", "disruptive", "synergy", "leverage",
    "seamlessly", "robust solution",
]


def validate_and_clean(post: str) -> tuple[str, list[str]]:
    """Return (cleaned_post, list_of_warnings)."""
    warnings: list[str] = []
    text = post.strip()

    if "—" in text or " -- " in text:
        warnings.append("Contains em-dash; stripped.")
        text = text.replace("—", ",").replace(" -- ", ", ")

    if "#" in text:
        warnings.append("Contains hashtags; stripped.")
        text = re.sub(r"#\w+", "", text)

    for phrase in _BANNED_PHRASES:
        if phrase.lower() in text.lower():
            warnings.append(f"Banned phrase detected: '{phrase}'")

    words = text.split()
    if len(words) > _MAX_WORDS:
        warnings.append(f"Post is {len(words)} words (max {_MAX_WORDS}); truncating.")
        text = " ".join(words[:_MAX_WORDS])

    text = re.sub(r" {2,}", " ", text).strip()

    return text, warnings
