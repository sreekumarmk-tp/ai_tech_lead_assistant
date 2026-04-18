import pytest
from unittest.mock import patch, MagicMock
from src.main import run

@patch('src.main.app.invoke')
def test_main_run(mock_invoke):
    # Mock the return from the LangGraph
    mock_invoke.return_value = {
        "plan": '{"plan_key": "plan_value"}',
        "review": '{"review_key": "review_value"}',
        "estimation": '{"est_key": "est_value"}',
        "report": "Final Report Document"
    }

    result = run("I need an app")

    assert mock_invoke.assert_called_once_with({"input": "I need an app"}) is None
    assert result["plan"] == {"plan_key": "plan_value"}
    assert result["review"] == {"review_key": "review_value"}
    assert result["estimation"] == {"est_key": "est_value"}
    assert result["report"] == "Final Report Document"
