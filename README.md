# LangChain CV Parser & Candidate Evaluator

A small Python project that takes a candidate's CV (PDF), converts it to clean Markdown using **Unstructured.io**, and then uses a **LangChain + Mistral AI** chain to score the candidate against a target Job Description (AI/ML Engineer).

The output is a structured report with a **PASS / FAILED** decision, a confidence score (1-10), matched skills, gaps, and a short summary.

## How it works

```
cvs/sample_cv.pdf
      │
      ▼
parse_cv_unstructured_tool   (Unstructured.io Transform API → Markdown)
      │
      ▼
agent_prompt  ──►  ChatMistralAI (open-mistral-7b)  ──►  StrOutputParser
      │
      ▼
Evaluation report (decision, score, skills, gaps, summary)
```

The evaluation chain is built with LCEL: `agent_prompt | llm | output_parser`.

## Project structure

```
LangChain-CV-parser-tem/
├── agent.py                      # Builds the Mistral chain and runs the evaluation (entry point)
├── tools.py                      # LangChain tool: parses a PDF CV into Markdown via Unstructured.io
├── prompts.py                    # Target job description + system/human prompt template
├── pdf_parser_ustructuredio.py   # Standalone script to test PDF parsing only
├── cvs/
│   └── sample_cv.pdf             # Sample CV used by agent.py
├── sample_cv.pdf                 # Sample CV used by pdf_parser_ustructuredio.py
└── .gitignore
```

## Requirements

- Python 3.10+
- A [Mistral AI](https://console.mistral.ai/) API key
- An [Unstructured.io](https://unstructured.io/) API key

## Setup

1. **Clone / unzip the project and move into it**

   ```bash
   cd LangChain-CV-parser-tem
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install langchain-core langchain-mistralai python-dotenv unstructured-transform-client
   ```

4. **Add your API keys** — create a `.env` file in the project root:

   ```env
   MISTRAL_API_KEY=your_mistral_api_key
   UNSTRUCTURED_API_KEY=your_unstructured_api_key
   ```

   `.env` is already listed in `.gitignore`, so your keys won't be committed.

## Usage

### Evaluate a CV

```bash
python agent.py
```

By default it evaluates `cvs/sample_cv.pdf`. To evaluate your own CV, drop the PDF into `cvs/` and change the path in the `__main__` block of `agent.py`, or call the function directly:

```python
from agent import evaluate_candidate

report = evaluate_candidate("cvs/my_candidate.pdf")
print(report)
```

### Test PDF parsing only

```bash
python pdf_parser_ustructuredio.py
```

This reads `sample_cv.pdf` from the project root and prints the extracted Markdown.

## Example output

```
Final Decision: PASS
Confidence Score: 7
Matching Core Skills:
- Python, LangChain
- ...
Missing or Gaps:
- ...
Evaluation Summary: ...
```

*(Actual output depends on the CV and the model response.)*

## Customization

| What to change | Where |
| --- | --- |
| Target job / requirements | `job_description` in `prompts.py` |
| PASS / FAILED threshold and output format | `SYSTEM_PROMPT_TEMPLATE` in `prompts.py` |
| Model or temperature | `build_recruitment_agent(model_name, temperature)` in `agent.py` (default: `open-mistral-7b`, `0.0`) |
| CV parsing behaviour | `parse_cv_unstructured_tool` in `tools.py` |

## Notes

- Scoring: 6-10 = **PASS** (qualified for technical interview), 1-5 = **FAILED**.
- Parsing errors (missing file, missing `UNSTRUCTURED_API_KEY`, API failure) are returned as an error string from the tool, which then gets passed to the LLM, so check the console output if the report looks wrong.
- LLM-based screening is a decision-support aid, not a replacement for human review.
