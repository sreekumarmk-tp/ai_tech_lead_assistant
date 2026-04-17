import json
import re

def format_output(raw):
    """
    Robustly parses JSON from a string, handling markdown code blocks 
    and extra text often returned by LLMs.
    """
    if not raw:
        return {}
    
    if isinstance(raw, dict):
        return raw

    # 1. Try direct parsing
    try:
        return json.loads(raw.strip())
    except:
        pass

    # 2. Try stripping markdown code blocks
    cleaned = re.sub(r'^```json\s*|\s*```$', '', raw.strip(), flags=re.MULTILINE)
    try:
        return json.loads(cleaned.strip())
    except:
        pass

    # 3. Last ditch effort: Find anything between { and }
    try:
        match = re.search(r'(\{.*\})', raw, re.DOTALL)
        if match:
            return json.loads(match.group(1).strip())
    except:
        pass

    return {"raw": raw}
