
from langgraph.graph import StateGraph
from agents.planner_agent import planner_agent
from agents.reviewer_agent import reviewer_agent
from agents.estimator_agent import estimator_agent
from agents.synthesizer_agent import synthesizer_agent

def decision(state):
    if "microservices" in state["input"].lower():
        return "reviewer"
    return "estimator"

def build_graph():
    graph = StateGraph(dict)

    graph.add_node("planner", planner_agent)
    graph.add_node("reviewer", reviewer_agent)
    graph.add_node("estimator", estimator_agent)
    graph.add_node("synthesizer", synthesizer_agent)

    graph.set_entry_point("planner")
    
    graph.add_conditional_edges("planner", decision)
    graph.add_edge("reviewer", "estimator")
    graph.add_edge("estimator", "synthesizer")
    graph.add_edge("synthesizer", "__end__")

    return graph.compile()
