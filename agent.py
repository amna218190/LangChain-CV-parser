import os
from dotenv import load_dotenv

# Mistral & LangChain imports
from langchain_mistralai import ChatMistralAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import Runnable

from prompts import cv_comparison_prompt

load_dotenv()


def build_agent(
    model_name: str = "open-mistral-7b", temperature: float = 0.0
) -> Runnable:
    """Builds and returns the LangChain CV-parser agent using Mistral 7B."""
    llm = ChatMistralAI(
        model=model_name,
        temperature=temperature,
        api_key=os.getenv("MISTRAL_API_KEY"),
    )

    output_parser = StrOutputParser()

    agent = cv_comparison_prompt | llm | output_parser
    return agent



agent = build_agent()

