from app.utils.llm_client import call_llm

def research_agent(topic: str) -> str:
    prompt = f"Provide detailed information about {topic}"
    return call_llm(prompt)