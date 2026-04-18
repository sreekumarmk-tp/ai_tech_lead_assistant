import pytest
from unittest.mock import patch
from src.agents.planner_agent import planner_agent
from src.agents.reviewer_agent import reviewer_agent
from src.agents.estimator_agent import estimator_agent
from src.agents.synthesizer_agent import synthesizer_agent

@patch('src.agents.planner_agent.call_llm')
@patch('src.agents.planner_agent.memory.add')
def test_planner_agent(mock_memory_add, mock_call_llm):
    mock_call_llm.return_value = '{"architecture": "test"}'
    state = {"input": "test request"}
    
    result_state = planner_agent(state)
    
    assert mock_call_llm.called
    assert mock_memory_add.called
    assert result_state["plan"] == '{"architecture": "test"}'

@patch('src.agents.reviewer_agent.call_llm')
def test_reviewer_agent(mock_call_llm):
    mock_call_llm.return_value = '{"review": "good"}'
    state = {"input": "test", "plan": '{"plan": "test"}'}
    
    result_state = reviewer_agent(state)
    
    assert result_state["review"] == '{"review": "good"}'

@patch('src.agents.estimator_agent.call_llm')
def test_estimator_agent(mock_call_llm):
    mock_call_llm.return_value = '{"estimation": "5 days"}'
    state = {"input": "test", "plan": '{"plan": "test"}', "review": '{"review": "test"}'}
    
    result_state = estimator_agent(state)
    
    assert result_state["estimation"] == '{"estimation": "5 days"}'

@patch('src.agents.synthesizer_agent.call_llm')
def test_synthesizer_agent(mock_call_llm):
    mock_call_llm.return_value = 'Markdown Report'
    state = {
        "input": "test", 
        "plan": '{"plan": "test"}', 
        "review": '{"review": "test"}',
        "estimation": '{"estimation": "test"}'
    }
    
    result_state = synthesizer_agent(state)
    
    assert result_state["report"] == 'Markdown Report'
