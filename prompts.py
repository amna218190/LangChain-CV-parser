"""prompts.py.

Defines the target Job Description and ChatPromptTemplate for evaluating
AI/ML Engineer candidates using Mistral AI.
"""

from langchain_core.prompts import ChatPromptTemplate

# 1. Hardcoded target Job Description for hiring an AI/ML Engineer
job_description = """
Position: AI / Machine Learning Engineer
Department: AI & Intelligent Systems
Location: Remote / Hybrid

Role Overview:
We are seeking an AI/ML Engineer to develop, deploy, and optimize production-ready LLM agents,
Retrieval-Augmented Generation (RAG) pipelines, and intelligent workflows.

Key Requirements & Technical Competencies:
- Strong programming expertise in Python and OOP.
- Hands-on experience with LLM frameworks (LangChain, LlamaIndex, or LangGraph).
- Proven experience with Vector Databases (ChromaDB, FAISS, Pinecone, or Qdrant) and RAG architecture.
- Core understanding of Machine Learning / Deep Learning concepts and prompt engineering.
- Experience with REST APIs (FastAPI/Flask) and containerization via Docker.
- Proficient with Git version control and modern deployment workflows.
- Education: Bachelor's degree in Computer Science, Artificial Intelligence, Software Engineering, or related field.
"""

# 2. Strict system evaluation prompt with scoring thresholds
SYSTEM_PROMPT_TEMPLATE = f"""You are a principal technical recruiter and AI engineering lead.
Evaluate the candidate's parsed CV against the following target Job Description:

--- TARGET JOB DESCRIPTION ---
{job_description}
--- END JOB DESCRIPTION ---

Evaluation Rules & Scoring Logic:
1. Compare candidate technical competencies, frameworks, tools, and project history with the JD.
2. Evaluate education, internships, and hands-on LLM/RAG application development.
3. Compute an objective Confidence Score between 1 and 10 based on candidate fit:
   - Score 6 to 10: "PASS" (Qualified for technical interview)
   - Score 1 to 5: "FAILED" (Does not meet required technical stack or experience)

Required Output Structure:
- Final Decision: [PASS or FAILED]
- Confidence Score: [Integer between 1 and 10]
- Matching Core Skills: [Bulleted list of matched technologies and concepts]
- Missing or Gaps: [Bulleted list of missing or insufficient requirements]
- Evaluation Summary: [Brief justification for the score and decision]
"""

# 3. Clean ChatPromptTemplate
agent_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT_TEMPLATE),
        (
            "human",
            "Parsed Markdown CV Content:\n{parsed_cv_text}\n\n"
            "Analyze the resume against the AI/ML Engineer job description. "
            "Provide the Confidence Score (1-10) and Final Decision (PASS/FAILED).",
        ),
    ]
)