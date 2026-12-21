from app.agents.department_agent import DEPARTMENTS
from app.core.config import settings
from app.models.state_schema import ComplaintState, WorkOrder


def resolution_agent(state: ComplaintState) -> dict:
    order = WorkOrder(
        title=f"{state.category} issue at {state.location}",
        steps=["Inspect the reported location", "Confirm the fault", "Fix and verify with student"],
        estimated_cost=DEPARTMENTS[state.category][1],
    )
    needs_approval = (state.urgency >= 4
                      or order.estimated_cost > settings.hitl_cost_threshold
                      or state.confidence < settings.hitl_min_confidence)
    return {"work_order": order, "status": "pending_approval" if needs_approval else "received"}
