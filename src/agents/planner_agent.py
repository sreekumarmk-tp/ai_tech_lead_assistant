
from tools.llm import call_llm
from memory.memory_store import MemoryStore

memory = MemoryStore()

def planner_agent(state):
    context = memory.get_context()

    prompt = f'''
You are a Senior Tech Lead.

Context:
{context}

Create architecture in JSON:
{{
  "architecture": "...",
  "components": [],
  "tech_stack": []
}}

Requirement:
{state["input"]}
'''
    result = call_llm(prompt)
    memory.add(result)
    state["plan"] = result
    return state
