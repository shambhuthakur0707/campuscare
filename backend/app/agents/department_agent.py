from app.models.state_schema import ComplaintState


DEPARTMENTS = {
    "wifi": ("IT Services", 100), "lab_equipment": ("Lab Support", 800),
    "hostel": ("Hostel Maintenance", 200), "transport": ("Transport Office", 400),
    "other": ("Campus Helpdesk", 100),
}

def department_agent(state: ComplaintState) -> dict:
    return {"department": DEPARTMENTS[state.category][0]}
