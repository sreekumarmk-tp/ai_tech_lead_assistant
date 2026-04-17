
from groq import Groq
from config.settings import GROQ_API_KEY, MODELS

client = Groq(api_key=GROQ_API_KEY)

def call_llm(prompt):
    for model in MODELS:
        try:
            chat_completion = client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model=model,
            )
            return chat_completion.choices[0].message.content
        except Exception as e:
            print(f"Error calling {model}: {e}")
            continue
    return "{}"
