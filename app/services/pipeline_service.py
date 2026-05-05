from app.agents.research_agent import research_agent
from app.agents.summarizer_agent import summarizer_agent
from app.agents.fact_checker_agent import fact_checker_agent
from app.agents.report_generator_agent import report_generator_agent

def generate_report_pipeline(topic: str) -> str:
    research = research_agent(topic)
    summary = summarizer_agent(research)
    verified = fact_checker_agent(summary)
    final_report = report_generator_agent(verified)

    return final_report