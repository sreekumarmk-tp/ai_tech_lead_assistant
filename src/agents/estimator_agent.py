
from tools.llm import call_llm

def estimator_agent(state):
    prompt = f'''
Estimate project:

Return JSON:
{{
  "timeline": "",
  "team_size": "",
  "complexity": ""
}}

{state["plan"]}
'''
    state["estimation"] = call_llm(prompt)
    return state
