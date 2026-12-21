from app.models.state_schema import ComplaintState



def monitoring_agent(state: ComplaintState) -> dict:
    return {} if state.status == "rejected" else {"status": "assigned"}
