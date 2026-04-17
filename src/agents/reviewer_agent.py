
from tools.llm import call_llm

def reviewer_agent(state):
    prompt = f'''
Review this architecture and return JSON:
{{
  "risks": [],
  "improvements": []
}}

{state["plan"]}
'''
    state["review"] = call_llm(prompt)
    return state
