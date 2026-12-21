from langgraph.types import interrupt

from app.models.state_schema import ComplaintState



def supervisor_agent(state: ComplaintState) -> dict:
    # Pauses the graph here until a supervisor resumes it.
    decision = interrupt({"ticket_id": state.ticket_id, "urgency": state.urgency})
    return {"status": "received" if decision["approved"] else "rejected",
            "supervisor_note": decision.get("note")}
