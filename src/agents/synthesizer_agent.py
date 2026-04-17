
from tools.llm import call_llm

def synthesizer_agent(state):
    prompt = f'''
You are an Executive Technical Consultant.
Your task is to take the following technical plan, security review, and estimation, and synthesize them into a SINGLE, PROFESSIONAL, MULTI-SECTION DOCUMENTATION.

Structure the document as follows:
1. Executive Summary
2. Architectural Design (Include a Mermaid diagram representing the flow)
3. Technical Stack & Components (Table format)
4. Risk Assessment & Improvements (Based on Reviewer feedback)
5. Delivery Roadmap & Estimation (Timeline and Team Size)

MERMAID SYNTAX RULES (CRITICAL):
- ALWAYS start with `graph TD` or `graph LR`.
- Labeled arrows MUST use: `A -->|Label| B`
- NEVER use `-->|Label|> B`. This is a syntax error.
- NEVER use `--->|Label|`.
- If a node label contains spaces, ALWAYS wrap it in quotes: `ID["My Label"]`.
- Keep IDs simple (one word or underscores).

Inputs:
Plan: {state.get("plan")}
Review: {state.get("review")}
Estimation: {state.get("estimation")}

Use Markdown formatting. Ensure diagrams use mermaid syntax (```mermaid). Use tables where appropriate.
'''
    state["report"] = call_llm(prompt)
    return state
