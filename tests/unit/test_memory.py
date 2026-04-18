import pytest
from src.memory.memory_store import MemoryStore

def test_memory_store():
    store = MemoryStore()
    assert store.get_context() == ""
    
    store.add("First entry")
    assert "First entry" in store.get_context()

    store.add("Second entry")
    assert "First entry" in store.get_context()
    assert "Second entry" in store.get_context()
