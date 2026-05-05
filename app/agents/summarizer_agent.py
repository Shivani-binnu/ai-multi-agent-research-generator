from app.utils.llm_client import call_llm

def summarizer_agent(data: str) -> str:
    prompt = f"Summarize into key points:\n{data}"
    return call_llm(prompt)