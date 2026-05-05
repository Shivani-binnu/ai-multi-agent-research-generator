from app.utils.llm_client import call_llm

def report_generator_agent(data: str) -> str:
    prompt = f"""
    Create a structured report:
    - Introduction
    - Key Points
    - Examples
    - Conclusion

    Content:
    {data}
    """
    return call_llm(prompt)