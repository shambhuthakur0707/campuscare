"""In-memory text similarity. Replace with Qdrant + Sentence Transformers."""
from difflib import SequenceMatcher

_seen: list[tuple[str, str, str, str]] = []  # id, location, category, text


def check_and_add(ticket_id: str, place: str, category: str, text: str):
    same = [s for s in _seen if s[1] == place and s[2] == category]
    duplicate = next((s[0] for s in same
                      if SequenceMatcher(None, s[3], text).ratio() > 0.6), None)
    _seen.append((ticket_id, place, category, text))
    return duplicate, len(same) >= 2
