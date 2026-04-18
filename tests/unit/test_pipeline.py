import pytest
from src.graph.pipeline import decision, build_graph

def test_decision_microservices():
    state = {"input": "I want to build a microservices application"}
    assert decision(state) == "reviewer"

def test_decision_other():
    state = {"input": "I want to build a simple web app"}
    assert decision(state) == "estimator"

def test_build_graph():
    # Test that the graph builds successfully without throwing errors
    graph = build_graph()
    assert graph is not None
    # We can check that the nodes we expect are in the compiled graph's nodes mapping
    assert "planner" in graph.nodes
    assert "reviewer" in graph.nodes
    assert "estimator" in graph.nodes
    assert "synthesizer" in graph.nodes
