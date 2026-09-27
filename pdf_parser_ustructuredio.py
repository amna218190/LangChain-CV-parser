# One-time setup:
# pip install unstructured-transform-client
# Replace the placeholder key below.
import os
from dotenv import load_dotenv
from unstructured_transform_client import TransformClient
load_dotenv()


client = TransformClient(
    api_key=os.getenv("UNSTRUCTURED_API_KEY"),
    server_url="https://transform.unstructured.io",
)

with open("sample_cv.pdf", "rb") as f:
    result = client.parse.run(input=f)

print(result.markdown)