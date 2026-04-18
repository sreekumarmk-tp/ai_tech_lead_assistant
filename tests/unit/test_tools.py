import pytest
from unittest.mock import patch, MagicMock
from src.tools.llm import call_llm

@patch('src.tools.llm.client.chat.completions.create')
def test_call_llm_success(mock_create):
    mock_response = MagicMock()
    mock_response.choices[0].message.content = '{"success": true}'
    mock_create.return_value = mock_response

    result = call_llm("Hello")
    assert result == '{"success": true}'
    assert mock_create.call_count == 1

@patch('src.tools.llm.client.chat.completions.create')
def test_call_llm_fallback(mock_create):
    # Make it fail on the first call, succeed on the second
    mock_response = MagicMock()
    mock_response.choices[0].message.content = '{"success": "fallback"}'
    
    mock_create.side_effect = [Exception("API Error"), mock_response]

    result = call_llm("Hello")
    assert result == '{"success": "fallback"}'
    assert mock_create.call_count == 2

@patch('src.tools.llm.client.chat.completions.create')
def test_call_llm_all_fail(mock_create):
    # Make all calls fail
    mock_create.side_effect = Exception("API Error")

    result = call_llm("Hello")
    assert result == '{}'
    assert mock_create.call_count > 1 # Tried all models

from src.tools.github_tool import read_repo

def test_read_repo():
    assert "Simulated" in read_repo("test_url")
