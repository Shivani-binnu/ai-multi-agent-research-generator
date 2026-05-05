from app.utils.llm_client import call_llm

def fact_checker_agent(data: str) -> str:
    prompt = f"Validate and correct this content:\n{data}"
    return call_llm(prompt)