import os

def llm_generate(prompt):
    if os.getenv("USE_LLM") == "true":
        return "LLM GENERATED TEXT"
    return None
