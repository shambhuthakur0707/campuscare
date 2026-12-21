from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from app.agents.classification_agent import classification_agent
from app.agents.complaint_agent import complaint_agent
from app.agents.department_agent import department_agent
from app.agents.monitoring_agent import monitoring_agent
from app.agents.resolution_agent import resolution_agent
from app.agents.supervisor_agent import supervisor_agent
from app.models.state_schema import ComplaintState


AGENTS = {f.__name__: f for f in (
    complaint_agent, classification_agent, department_agent,
    resolution_agent, supervisor_agent, monitoring_agent)}


def route_approval(state: ComplaintState) -> str:
    return "supervisor_agent" if state.status == "pending_approval" else "monitoring_agent"


def build_graph():
    g = StateGraph(ComplaintState)
    order = ["complaint_agent", "classification_agent", "department_agent", "resolution_agent"]
    for name in order + ["supervisor_agent", "monitoring_agent"]:
        g.add_node(name, AGENTS[name])
    g.add_edge(START, order[0])
    for a, b in zip(order, order[1:]):
        g.add_edge(a, b)
    g.add_conditional_edges("resolution_agent", route_approval,
                            ["supervisor_agent", "monitoring_agent"])
    g.add_edge("supervisor_agent", "monitoring_agent")
    g.add_edge("monitoring_agent", END)
    # In memory: state is lost on restart. Use a Postgres checkpointer in production.
    return g.compile(checkpointer=InMemorySaver())


graph = build_graph()
