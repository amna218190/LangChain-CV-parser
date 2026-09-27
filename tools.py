"""tools.py.

Module providing parsing tools for the LangChain agent.
Wraps the Unstructured Transform Client API to extract Markdown text from PDF CVs.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_core.tools import tool
from unstructured_transform_client import TransformClient

load_dotenv()


@tool
def parse_cv_unstructured_tool(file_path: str) -> str:
    """Parses a candidate's CV from a local PDF file into clean Markdown text using Unstructured.io Transform Client.

    Args:
        file_path (str): The local path to the candidate's PDF resume (e.g.,
          'cvs/sample_cv.pdf').

    Returns:
        str: High-fidelity extracted Markdown text of the CV.

    Raises:
        FileNotFoundError: If the specified file path does not exist.
        ValueError: If UNSTRUCTURED_API_KEY is missing from environment.
    """
    path = Path(file_path)

    if not path.is_file():
        return f"Error: File not found at path '{file_path}'."

    api_key = os.getenv("UNSTRUCTURED_API_KEY")
    if not api_key:
        return "Error: UNSTRUCTURED_API_KEY not found in environment variables."

    try:
        # Initialize the Unstructured Transform Client
        client = TransformClient(
            api_key=api_key,
            server_url="https://transform.unstructured.io",
        )

        with open(path, "rb") as f:
            result = client.parse.run(input=f)

        extracted_markdown = getattr(result, "markdown", None)
        if extracted_markdown:
            return extracted_markdown

        # Fallback if markdown attribute is empty
        return str(result)

    except Exception as e:
        return f"Error parsing CV with Unstructured.io: {str(e)}"