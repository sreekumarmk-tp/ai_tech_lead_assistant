import json
from src.schemas.output_schema import format_output
from unittest.mock import patch

def test_format_output_dict():
    raw = {"key": "value"}
    assert format_output(raw) == raw

def test_format_output_valid_json():
    raw = '{"key": "value"}'
    assert format_output(raw) == {"key": "value"}

def test_format_output_markdown_json():
    raw = '''```json
{
  "key": "value"
}
```'''
    assert format_output(raw) == {"key": "value"}

def test_format_output_regex_fallback():
    raw = 'Here is the output: {"key": "value"} Have a good day!'
    assert format_output(raw) == {"key": "value"}

def test_format_output_invalid():
    raw = "Invalid output"
    assert format_output(raw) == {"raw": "Invalid output"}

def test_format_output_empty():
    assert format_output("") == {}
    assert format_output(None) == {}

@patch('src.schemas.output_schema.json.loads')
def test_format_output_regex_fallback_exception(mock_loads):
    mock_loads.side_effect = Exception("JSON Decode Error")
    raw = 'Here is the output: {"key": "value"} Have a good day!'
    assert format_output(raw) == {"raw": raw}
