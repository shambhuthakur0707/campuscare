import re

from app.models.state_schema import ComplaintState
from app.services import vector_search

KEYWORDS = {
    "wifi": r"wi-?fi|internet|network|router",
    "lab_equipment": r"lab|microscope|oscilloscope|projector|computer",
    "hostel": r"hostel|water|leak\w*|toilet|fan|geyser|door",
    "transport": r"bus|shuttle|transport",
}


def complaint_agent(state: ComplaintState) -> dict:
    text = state.text.lower()
    category = next((c for c, p in KEYWORDS.items() if re.search(rf"\b({p})\b", text)), "other")
    duplicate, hotspot = vector_search.check_and_add(
        state.ticket_id, state.location.lower(), category, text)
    return {"category": category, "duplicate_of": duplicate, "is_hotspot": hotspot}
