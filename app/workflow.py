# app/workflow.py
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt
from app.state import PipelineState
from app.agents import SDLCAgents

agents = SDLCAgents()

def human_gatekeeper_node(state: PipelineState) -> PipelineState:
    """Pauses execution right after Agent 2 completes."""
    print("\n====================================================")
    print("[HITL Checkpoint] Pipeline paused for design review.")
    print("====================================================")
    
    # Pause graph execution state framework
    review_input = interrupt({
        "message": "Please review the design documents.",
        "design_docs": state.get("design_docs", "")
    })
    
    # Merges the state directly out of the interrupt channel
    return {
        "approved_by_human": review_input.get("decision", "reject").strip().lower() == "approve"
    }

def route_after_review(state: PipelineState):
    """
    Evaluates the state fields to route the graph execution tracks.
    """
    if state.get("approved_by_human") is True:
        print("[Router] Design approved! Proceeding to Agent 3 (Coding Stage)...")
        return "agent_lead_engineer"
    else:
        print("[Router] Design rejected! Routing back to Agent 2...")
        return "agent_system_architect"


workflow = StateGraph(PipelineState)
workflow.add_node("agent_product_owner", agents.product_owner_node)
workflow.add_node("agent_system_architect", agents.system_architect_node)
workflow.add_node("human_review_gate", human_gatekeeper_node)
workflow.add_node("agent_lead_engineer", agents.lead_engineer_node)
workflow.add_node("agent_qa_engineer", agents.qa_engineer_node)
workflow.add_node("agent_devops", agents.devops_node)

workflow.add_edge(START, "agent_product_owner")
workflow.add_edge("agent_product_owner", "agent_system_architect")
workflow.add_edge("agent_system_architect", "human_review_gate")

workflow.add_conditional_edges(
    "human_review_gate",
    route_after_review,
    {
        "agent_lead_engineer": "agent_lead_engineer",
        "agent_system_architect": "agent_system_architect"
    }
)
workflow.add_edge("agent_lead_engineer", "agent_qa_engineer")
workflow.add_edge("agent_qa_engineer", "agent_devops")
workflow.add_edge("agent_devops", END)

memory = MemorySaver()
compiled_app = workflow.compile(checkpointer=memory)
