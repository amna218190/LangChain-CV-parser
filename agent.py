

import os
from dotenv import load_dotenv

from langchain_mistralai import ChatMistralAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import Runnable

# Local imports
from tools import parse_cv_unstructured_tool
from prompts import agent_prompt

load_dotenv()


def build_recruitment_agent(
    model_name: str = "open-mistral-7b", temperature: float = 0.0
) -> Runnable:
    """Builds and returns the runnable recruitment evaluation chain."""
    llm = ChatMistralAI(
        model=model_name,
        temperature=temperature,
        api_key=os.getenv("MISTRAL_API_KEY"),
    )

    output_parser = StrOutputParser()

    # LCEL pipeline: agent_prompt -> mistral llm -> parser
    return agent_prompt | llm | output_parser


def evaluate_candidate(cv_path: str) -> str:
    """Uses the parsing tool to extract text from a CV PDF and evaluates it via the agent."""
    print(f"Executing parse tool on: {cv_path}...")
    extracted_text = parse_cv_unstructured_tool.invoke({"file_path": cv_path})

    print("Building recruitment agent with Mistral 7B...")
    agent = build_recruitment_agent()

    print("Running candidate evaluation against AI/ML Engineer JD...\n")
    return agent.invoke({"parsed_cv_text": extracted_text})


if __name__ == "__main__":
    cv_file = os.path.join("cvs", "sample_cv.pdf")

    report = evaluate_candidate(cv_file)

    print("=" * 50)
    print("FINAL EVALUATION REPORT:")
    print("=" * 50)
    print(report)