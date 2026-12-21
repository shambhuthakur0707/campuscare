import re

from app.models.state_schema import ComplaintState



def classification_agent(state: ComplaintState) -> dict:
    text = state.text.lower()
    if re.search(r"\b(fire|smoke|spark\w*|shock|gas|injur\w*)\b", text):
        urgency = 5
    elif re.search(r"\b(leak\w*|flood\w*|broken|no water|exam)\b", text):
        urgency = 3
    else:
        urgency = 2
    if state.is_hotspot:
        urgency = min(5, urgency + 1)
    return {"urgency": urgency, "confidence": 0.4 if state.category == "other" else 0.85}
