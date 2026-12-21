from app.agents.graph_builder import graph
from app.models.state_schema import ComplaintState
from app.services.notification_service import broadcast

tickets: dict[str, dict] = {}


async def run(ticket_id: str, payload) -> dict:
    config = {"configurable": {"thread_id": ticket_id}}
    graph.invoke(payload, config)
    state = ComplaintState.model_validate(graph.get_state(config).values)
    tickets[ticket_id] = data = state.model_dump(mode="json")
    await broadcast(ticket_id, data)
    return data
